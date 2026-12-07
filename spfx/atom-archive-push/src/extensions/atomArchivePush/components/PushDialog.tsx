import * as React from 'react';
import {
  Dialog,
  DialogType,
  DialogFooter,
  PrimaryButton,
  DefaultButton,
  Spinner,
  MessageBar,
  MessageBarType,
  ProgressIndicator,
  Stack,
} from '@fluentui/react';
import * as strings from 'AtomArchivePushCommandSetStrings';
import { AtomApiError, AtomClient, IProjection, ISpLocation, JobState } from '../services/AtomClient';
import { format } from '../services/format';
import { RepositoryPicker } from './RepositoryPicker';
import { ParentPicker } from './ParentPicker';
import { MetadataForm } from './MetadataForm';

export interface IPushDialogProps {
  client: AtomClient;
  location: ISpLocation;
  items: Array<{ listItemId: number; name: string }>;
  onClose: () => void;
}

type Phase = 'loading' | 'form' | 'submitting' | 'polling' | 'finished' | 'timeout' | 'unavailable';

interface IPushDialogState {
  phase: Phase;
  error?: string;
  projection?: IProjection;
  values: Record<number, Record<string, string>>;
  reviewed: number[];
  /** undefined = library default; null = invalid entry (blocks submit). */
  repositoryId?: number | null;
  parentId?: number | null;
  jobId?: number;
  jobState?: JobState;
  progress?: number | null;
}

const POLL_FIRST_MS = 2000;
const POLL_MAX_MS = 15000;
const POLL_DEADLINE_MS = 10 * 60 * 1000;

/**
 * Loading -> form (per-document review) -> submitting -> polling -> finished.
 *
 * Requests are cancelled when the dialog closes. Polling backs off, survives
 * throttling and server errors, stops on a refusal, and ends in "timeout"
 * (with Check again) rather than spinning forever. The idempotency key is
 * made once per dialog, so retrying after a lost response returns the same
 * job instead of archiving twice.
 */
export class PushDialog extends React.Component<IPushDialogProps, IPushDialogState> {
  public state: IPushDialogState = { phase: 'loading', values: {}, reviewed: [] };

  private readonly abort: AbortController = new AbortController();
  private readonly idempotencyKey: string = AtomClient.newIdempotencyKey();

  public async componentDidMount(): Promise<void> {
    try {
      const projection = await this.props.client.projection(
        this.props.location,
        this.props.items.map((i) => i.listItemId),
        this.abort.signal,
      );
      const values: Record<number, Record<string, string>> = {};
      projection.items.forEach((it) => {
        values[it.list_item_id] = { ...it.metadata };
      });
      this.safeSetState({ phase: 'form', projection, values });
    } catch (e) {
      this.fail(e, 'unavailable');
    }
  }

  public componentWillUnmount(): void {
    this.abort.abort();
  }

  public render(): React.ReactElement {
    const { phase, error, projection, jobId, jobState, progress } = this.state;
    const busy = phase === 'loading' || phase === 'submitting';
    const showForm = projection !== undefined && (phase === 'form' || phase === 'submitting');

    return (
      <Dialog
        hidden={false}
        onDismiss={this.close}
        dialogContentProps={{
          type: DialogType.normal,
          title: strings.Title,
          subText: format(strings.SelectedCount, this.props.items.length),
        }}
        modalProps={{ isBlocking: busy }}
        minWidth={480}
      >
        <div aria-live="polite">
          {error && <MessageBar messageBarType={MessageBarType.error} role="alert">{error}</MessageBar>}
          {phase === 'loading' && <Spinner label={strings.Loading} />}
          {phase === 'submitting' && <Spinner label={strings.Submitting} />}
        </div>

        {showForm && projection && (
          <Stack tokens={{ childrenGap: 12 }}>
            <RepositoryPicker
              defaultId={projection.destination.repository_id}
              fixed={projection.destination.repository_fixed}
              disabled={busy}
              onChange={(repositoryId) => this.setState({ repositoryId })}
            />
            <ParentPicker
              defaultId={projection.destination.parent_id}
              disabled={busy}
              onChange={(parentId) => this.setState({ parentId })}
            />
            <MetadataForm
              items={projection.items}
              editableFields={projection.editable_fields}
              values={this.state.values}
              reviewed={this.state.reviewed}
              disabled={busy}
              onChange={(values) => this.setState({ values })}
              onReviewed={(id) => this.setState((s) => (s.reviewed.indexOf(id) === -1 ? { reviewed: s.reviewed.concat([id]) } : null))}
            />
          </Stack>
        )}

        {jobId !== undefined && (
          <Stack tokens={{ childrenGap: 8 }} aria-live="polite">
            {phase === 'polling' && (
              <ProgressIndicator
                label={format(jobState === 'running' ? strings.JobRunning : strings.JobQueued, jobId)}
                percentComplete={typeof progress === 'number' ? progress / 100 : undefined}
              />
            )}
            {jobState === 'completed' && (
              <MessageBar messageBarType={MessageBarType.success}>{format(strings.JobCompleted, jobId)}</MessageBar>
            )}
            {jobState === 'failed' && (
              <MessageBar messageBarType={MessageBarType.error}>{format(strings.JobFailed, jobId)}</MessageBar>
            )}
            {phase === 'timeout' && (
              <MessageBar messageBarType={MessageBarType.warning}>{format(strings.JobTimeout, jobId)}</MessageBar>
            )}
          </Stack>
        )}

        <DialogFooter>
          {showForm && (
            <PrimaryButton onClick={this.submit} disabled={!this.canSubmit()} title={this.allReviewed() ? undefined : strings.ReviewAllFirst}>
              {error ? strings.Retry : strings.PushButton}
            </PrimaryButton>
          )}
          {phase === 'timeout' && <PrimaryButton onClick={() => this.poll()}>{strings.CheckAgain}</PrimaryButton>}
          <DefaultButton onClick={this.close}>{jobId !== undefined ? strings.Close : strings.Cancel}</DefaultButton>
        </DialogFooter>
      </Dialog>
    );
  }

  private allReviewed(): boolean {
    const p = this.state.projection;
    return p !== undefined && p.items.length > 0 && p.items.every((it) => this.state.reviewed.indexOf(it.list_item_id) !== -1);
  }

  private canSubmit(): boolean {
    return this.state.phase === 'form'
      && this.allReviewed()
      && this.state.repositoryId !== null
      && this.state.parentId !== null;
  }

  private submit = async (): Promise<void> => {
    const p = this.state.projection;
    if (!p || !this.canSubmit()) {
      return; // also guards a double click: phase leaves 'form' at once
    }
    this.setState({ phase: 'submitting', error: undefined });
    try {
      const result = await this.props.client.push(this.props.location, {
        repository_id: this.state.repositoryId === null ? undefined : this.state.repositoryId,
        parent_id: this.state.parentId === null ? undefined : this.state.parentId,
        items: p.items.map((it) => ({
          list_item_id: it.list_item_id,
          etag: it.etag,
          metadata: this.state.values[it.list_item_id] || {},
        })),
      }, this.idempotencyKey, this.abort.signal);
      this.safeSetState({ jobId: result.ingest_job_id, jobState: 'pending' });
      await this.poll();
    } catch (e) {
      this.fail(e, 'form');
    }
  };

  private poll = async (): Promise<void> => {
    const jobId = this.state.jobId;
    if (jobId === undefined) {
      return;
    }
    this.safeSetState({ phase: 'polling', error: undefined });
    const deadline = Date.now() + POLL_DEADLINE_MS;
    let delay = POLL_FIRST_MS;
    while (!this.abort.signal.aborted && Date.now() < deadline) {
      try {
        const s = await this.props.client.jobStatus(jobId, this.abort.signal);
        this.safeSetState({ jobState: s.state, progress: s.progress });
        if (s.state === 'completed' || s.state === 'failed') {
          this.safeSetState({ phase: 'finished' });
          return;
        }
      } catch (e) {
        if (!(e instanceof AtomApiError) || !e.transient) {
          this.fail(e, 'finished');
          return;
        }
        // Throttled or temporarily unavailable: keep polling, more slowly.
      }
      await this.sleep(delay);
      delay = Math.min(POLL_MAX_MS, Math.round(delay * 1.5));
    }
    this.safeSetState({ phase: 'timeout' });
  };

  private sleep(ms: number): Promise<void> {
    return new Promise((resolve) => {
      const t = setTimeout(resolve, ms);
      this.abort.signal.addEventListener('abort', () => {
        clearTimeout(t);
        resolve();
      });
    });
  }

  private fail(e: unknown, phase: Phase): void {
    if (this.abort.signal.aborted || (e as Error).name === 'AbortError') {
      return;
    }
    // Server refusals carry a user-facing message; anything else stays generic.
    const message = e instanceof AtomApiError ? e.message : strings.NotConfigured;
    this.safeSetState({ phase, error: message });
  }

  private safeSetState(s: Partial<IPushDialogState>): void {
    if (!this.abort.signal.aborted) {
      this.setState(s as IPushDialogState);
    }
  }

  private close = (): void => {
    this.abort.abort();
    this.props.onClose();
  };
}
