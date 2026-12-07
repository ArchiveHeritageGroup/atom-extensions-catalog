import * as React from 'react';
import { TextField } from '@fluentui/react';
import * as strings from 'AtomArchivePushCommandSetStrings';
import { parseId } from '../services/format';

export interface IParentPickerProps {
  /** Library default from the projection. */
  defaultId: number | null;
  disabled?: boolean;
  /** undefined = library default / top level; null = the text is not a valid id. */
  onChange: (parentId: number | undefined | null) => void;
}

interface IParentPickerState {
  text: string;
}

/**
 * Parent description id. Strict positive whole number or blank; invalid text
 * is reported as null so the dialog blocks submit. The archive checks that the
 * parent exists, is in the chosen repository and that the user may add to it.
 *
 * ponytail: plain id entry; an autocomplete over the archive's descriptions
 * is the upgrade once a search endpoint is agreed for this client.
 */
export class ParentPicker extends React.Component<IParentPickerProps, IParentPickerState> {
  public state: IParentPickerState = { text: '' };

  public render(): React.ReactElement {
    const parsed = parseId(this.state.text);
    return (
      <TextField
        label={strings.Parent}
        description={strings.ParentHelp}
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
