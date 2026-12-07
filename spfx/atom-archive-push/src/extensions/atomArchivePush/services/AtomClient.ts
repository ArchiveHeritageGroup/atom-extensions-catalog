import { ListViewCommandSetContext } from '@microsoft/sp-listview-extensibility';
import { AadHttpClient, HttpClientResponse } from '@microsoft/sp-http';

/** Where the selected documents live. site_id is Graph's "host,siteId,webId". */
export interface ISpLocation {
  site_id: string;
  list_id: string;
}

export interface IProjectedItem {
  list_item_id: number;
  sp_item_id: string;
  etag?: string | null;
  name?: string | null;
  mimeType?: string | null;
  size?: number | null;
  metadata: Record<string, string>;
  disposition: { compliance_tag?: string | null; [key: string]: unknown };
}

export interface IProjection {
  drive: { name?: string | null; site?: string | null };
  destination: { repository_id: number | null; repository_fixed: boolean; parent_id: number | null };
  editable_fields: string[];
  limits: { max_items: number; max_item_bytes: number; max_batch_bytes: number };
  items: IProjectedItem[];
}

export interface IPushPayload {
  repository_id?: number;
  parent_id?: number;
  items: Array<{ list_item_id: number; etag?: string | null; metadata: Record<string, string> }>;
}

export interface IPushResult {
  ingest_job_id: number;
  ingest_session_id: number;
  replayed: boolean;
  status_url: string;
}

export type JobState = 'pending' | 'running' | 'completed' | 'failed';

export interface IIngestJobStatus {
  id: number;
  status: string;
  state: JobState;
  progress: number | null;
  error: string | null;
  primary_object_id: number | null;
}

/**
 * A refusal from the archive. `message` is the server's user-facing text
 * (never an internal exception); `code` is the stable error code.
 */
export class AtomApiError extends Error {
  public constructor(public readonly status: number, public readonly code: string, message: string) {
    super(message);
  }

  /** Worth retrying later: throttled, server or network trouble. */
  public get transient(): boolean {
    return this.status === 0 || this.status === 429 || this.status >= 500;
  }
}

/**
 * AtomClient - AAD-authenticated client for the archive push API.
 *
 * Two separate settings, never derived from each other:
 *   - apiResource: the Entra ID resource the token is minted for, the AtoM API
 *     app's Application ID URI (api://<client-id>). It must match the
 *     webApiPermissionRequests entry approved in the SharePoint admin centre.
 *   - baseUrl: where the archive answers (https, may include a path prefix
 *     such as /atom). Paths are appended to it, so the prefix is kept.
 */
export class AtomClient {
  private readonly baseUrl: string;
  private clientPromise: Promise<AadHttpClient> | undefined;

  public constructor(
    private readonly context: ListViewCommandSetContext,
    baseUrl: string,
    private readonly apiResource: string,
    private readonly tenantId: number,
  ) {
    this.baseUrl = AtomClient.normaliseBaseUrl(baseUrl);
    if (!/^(api:\/\/\S+|https:\/\/\S+|[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})$/i.test(apiResource)) {
      throw new Error('atomApiResource must be the AtoM API Application ID URI, for example api://<client-id>.');
    }
    if (!(tenantId > 0 && Math.floor(tenantId) === tenantId)) {
      throw new Error('atomTenantId must be a positive whole number.');
    }
  }

  /** https only, no credentials, query or fragment; keeps any path prefix, drops trailing slashes. */
  public static normaliseBaseUrl(raw: string): string {
    let url: URL;
    try {
      url = new URL(raw);
    } catch (e) {
      throw new Error('atomBaseUrl is not a valid URL.');
    }
    if (url.protocol !== 'https:' || url.username || url.password || url.search || url.hash) {
      throw new Error('atomBaseUrl must be a plain https URL, for example https://archive.example.org or https://example.org/atom.');
    }
    return url.origin + url.pathname.replace(/\/+$/, '');
  }

  public static newIdempotencyKey(): string {
    const b = new Uint8Array(16);
    crypto.getRandomValues(b);
    b[6] = (b[6] & 0x0f) | 0x40;
    b[8] = (b[8] & 0x3f) | 0x80;
    let h = '';
    for (let i = 0; i < b.length; i++) {
      h += (b[i] + 0x100).toString(16).slice(1);
    }
    return `${h.slice(0, 8)}-${h.slice(8, 12)}-${h.slice(12, 16)}-${h.slice(16, 20)}-${h.slice(20)}`;
  }

  public async projection(location: ISpLocation, listItemIds: number[], signal?: AbortSignal): Promise<IProjection> {
    const resp = await this.post('/api/v2/sharepoint/push/projection', {
      tenant_id: this.tenantId,
      site_id: location.site_id,
      list_id: location.list_id,
      items: listItemIds.map((id) => ({ list_item_id: id })),
    }, undefined, signal);
    return this.json<IProjection>(resp, [200]);
  }

  /** Queues the push (202). The idempotency key makes a retry return the same job. */
  public async push(location: ISpLocation, payload: IPushPayload, idempotencyKey: string, signal?: AbortSignal): Promise<IPushResult> {
    const resp = await this.post('/api/v2/sharepoint/push', {
      tenant_id: this.tenantId,
      site_id: location.site_id,
      list_id: location.list_id,
      repository_id: payload.repository_id,
      parent_id: payload.parent_id,
      items: payload.items,
    }, idempotencyKey, signal);
    return this.json<IPushResult>(resp, [202]);
  }

  public async jobStatus(jobId: number, signal?: AbortSignal): Promise<IIngestJobStatus> {
    const c = await this.client();
    const resp = await this.send(() => c.get(
      this.url(`/api/v2/sharepoint/push/jobs/${encodeURIComponent(String(jobId))}?tenant_id=${this.tenantId}`),
      AadHttpClient.configurations.v1,
      { signal },
    ));
    return this.json<IIngestJobStatus>(resp, [200]);
  }

  // ---- private helpers ----

  private url(path: string): string {
    return this.baseUrl + (path.charAt(0) === '/' ? path : '/' + path);
  }

  private client(): Promise<AadHttpClient> {
    if (!this.clientPromise) {
      this.clientPromise = this.context.aadHttpClientFactory.getClient(this.apiResource);
    }
    return this.clientPromise;
  }

  private async post(path: string, body: unknown, idempotencyKey?: string, signal?: AbortSignal): Promise<HttpClientResponse> {
    const c = await this.client();
    const headers = new Headers({ 'Content-Type': 'application/json', Accept: 'application/json' });
    if (idempotencyKey) {
      headers.append('Idempotency-Key', idempotencyKey);
    }
    return this.send(() => c.post(this.url(path), AadHttpClient.configurations.v1, {
      headers,
      body: JSON.stringify(body),
      signal,
    }));
  }

  /** Network failures become AtomApiError(0) so callers can tell them from refusals. */
  private async send(call: () => Promise<HttpClientResponse>): Promise<HttpClientResponse> {
    try {
      return await call();
    } catch (e) {
      if ((e as Error).name === 'AbortError') {
        throw e;
      }
      throw new AtomApiError(0, 'network_error', 'The archive could not be reached.');
    }
  }

  private async json<T>(resp: HttpClientResponse, okStatuses: number[]): Promise<T> {
    let body: { error?: string; message?: string } | undefined;
    try {
      body = await resp.json();
    } catch (e) {
      body = undefined;
    }
    if (okStatuses.indexOf(resp.status) === -1 || body === undefined) {
      const code = body && typeof body.error === 'string' ? body.error : 'http_' + resp.status;
      const message = body && typeof body.message === 'string' ? body.message : `The archive answered with status ${resp.status}.`;
      throw new AtomApiError(resp.status, code, message);
    }
    return body as unknown as T;
  }
}
