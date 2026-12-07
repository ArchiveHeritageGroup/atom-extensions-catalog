import * as React from 'react';
import { TextField, Text } from '@fluentui/react';
import * as strings from 'AtomArchivePushCommandSetStrings';
import { format, parseId } from '../services/format';

export interface IRepositoryPickerProps {
  /** Library default from the projection. */
  defaultId: number | null;
  /** The library binds the repository; the archive refuses any other. */
  fixed: boolean;
  disabled?: boolean;
  /** undefined = use the library default; null = the text is not a valid id. */
  onChange: (repositoryId: number | undefined | null) => void;
}

interface IRepositoryPickerState {
  text: string;
}

/**
 * Repository for the new descriptions. When the library binds a repository it
 * is shown read-only. Otherwise a strict positive id may be entered; invalid
 * text clears the choice (reported as null) so it cannot be submitted.
 *
 * ponytail: no list of permitted repositories yet (the archive has no endpoint
 * for "repositories this user may write to"); the server checks the choice.
 */
export class RepositoryPicker extends React.Component<IRepositoryPickerProps, IRepositoryPickerState> {
  public state: IRepositoryPickerState = { text: '' };

  public render(): React.ReactElement {
    if (this.props.fixed && this.props.defaultId !== null) {
      return <Text block>{format(strings.RepositoryFixed, this.props.defaultId)}</Text>;
    }
    const parsed = parseId(this.state.text);
    return (
      <TextField
        label={strings.Repository}
        description={strings.RepositoryHelp}
        placeholder={this.props.defaultId !== null ? String(this.props.defaultId) : ''}
        inputMode="numeric"
        value={this.state.text}
        disabled={this.props.disabled}
        errorMessage={parsed === null ? strings.InvalidId : undefined}
        onChange={(_, value) => {
          const text = value || '';
          this.setState({ text });
          this.props.onChange(parseId(text));
        }}
      />
    );
  }
}
