import * as React from 'react';
import { TextField, Stack, Dropdown, IDropdownOption, Link, Text } from '@fluentui/react';
import * as strings from 'AtomArchivePushCommandSetStrings';
import { IProjectedItem } from '../services/AtomClient';
import { format } from '../services/format';

export interface IMetadataFormProps {
  items: IProjectedItem[];
  /** Field names the archive accepts (from the projection). */
  editableFields: string[];
  /** Edited values per list_item_id. */
  values: Record<number, Record<string, string>>;
  /** list_item_ids the user has opened for review. */
  reviewed: number[];
  disabled?: boolean;
  onChange: (values: Record<number, Record<string, string>>) => void;
  onReviewed: (listItemId: number) => void;
}

interface IMetadataFormState {
  current: number;
}

/**
 * Per-document review. Every selected document is reviewed on its own (the
 * dialog blocks submit until each has been opened); a value is copied to the
 * other documents only when the user asks for it. Values are keyed by the
 * document's list item id, never by position. Only the fields the archive
 * accepts are shown; values are plain text.
 */
export class MetadataForm extends React.Component<IMetadataFormProps, IMetadataFormState> {
  public state: IMetadataFormState = { current: 0 };

  public componentDidMount(): void {
    this.markReviewed(0);
  }

  public render(): React.ReactElement {
    const { items, editableFields, values, reviewed, disabled } = this.props;
    const item = items[this.state.current];
    if (!item) {
      return <Text>{strings.NoEditableFields}</Text>;
    }
    const fieldValues = values[item.list_item_id] || {};
    const options: IDropdownOption[] = items.map((it, i) => ({ key: i, text: it.name || it.sp_item_id }));
    const tag = item.disposition && item.disposition.compliance_tag;

    return (
      <Stack tokens={{ childrenGap: 6 }}>
        {items.length > 1 && (
          <Dropdown
            label={strings.ReviewItem}
            options={options}
            selectedKey={this.state.current}
            disabled={disabled}
            onChange={(_, option) => {
              const i = option ? Number(option.key) : 0;
              this.setState({ current: i });
              this.markReviewed(i);
            }}
          />
        )}
        <Text role="status">{format(strings.Reviewed, reviewed.length, items.length)}</Text>
        {editableFields.length === 0 && <Text>{strings.NoEditableFields}</Text>}
        {editableFields.map((field) => (
          <Stack key={field} tokens={{ childrenGap: 2 }}>
            <TextField
              label={field}
              value={fieldValues[field] || ''}
              disabled={disabled}
              multiline={(fieldValues[field] || '').length > 80}
              onChange={(_, value) => this.setValue([item.list_item_id], field, value || '')}
            />
            {items.length > 1 && !disabled && (
              <Link onClick={() => this.setValue(items.map((it) => it.list_item_id), field, fieldValues[field] || '')}>
                {strings.ApplyToAll}
              </Link>
            )}
          </Stack>
        ))}
        {tag && <Text variant="small">{format(strings.ComplianceTag, String(tag))}</Text>}
      </Stack>
    );
  }

  private markReviewed(index: number): void {
    const item = this.props.items[index];
    if (item) {
      this.props.onReviewed(item.list_item_id);
    }
  }

  private setValue(listItemIds: number[], field: string, value: string): void {
    const next: Record<number, Record<string, string>> = { ...this.props.values };
    listItemIds.forEach((id) => {
      next[id] = { ...(next[id] || {}), [field]: value };
    });
    this.props.onChange(next);
  }
}
