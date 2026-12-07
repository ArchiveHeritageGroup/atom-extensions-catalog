import { Log } from '@microsoft/sp-core-library';
import {
  BaseListViewCommandSet,
  Command,
  IListViewCommandSetExecuteEventParameters,
  RowAccessor,
} from '@microsoft/sp-listview-extensibility';
import { Dialog } from '@microsoft/sp-dialog';
import * as React from 'react';
import * as ReactDOM from 'react-dom';
import * as strings from 'AtomArchivePushCommandSetStrings';
import { PushDialog } from './components/PushDialog';
import { AtomClient, ISpLocation } from './services/AtomClient';

/**
 * Set per install in ClientSideComponentProperties (sharepoint/assets/*.xml)
 * or with the tenant-wide extensions list. See README.
 */
export interface IAtomArchivePushCommandSetProperties {
  /** Archive URL, https, may include a path prefix (https://example.org/atom). */
  atomBaseUrl?: string;
  /** sharepoint_tenant.id of this tenant in the archive (a positive integer). */
  atomTenantId?: string;
  /** AtoM API Application ID URI the token is requested for (api://<client-id>). */
  atomApiResource?: string;
}

const LOG_SOURCE = 'AtomArchivePushCommandSet';

/** Folders cannot be archived; FSObjType is "1" for a folder, "0" for a file. */
function isFile(row: RowAccessor): boolean {
  return String(row.getValueByName('FSObjType')) === '0';
}

export default class AtomArchivePushCommandSet
  extends BaseListViewCommandSet<IAtomArchivePushCommandSetProperties> {

  public onInit(): Promise<void> {
    Log.info(LOG_SOURCE, 'Initialized AtomArchivePushCommandSet');
    this.updateCommand();
    this.context.listView.listViewStateChangedEvent.add(this, this.onListViewStateChanged);
    return Promise.resolve();
  }

  public onExecute(event: IListViewCommandSetExecuteEventParameters): void {
    if (event.itemId !== 'ATOM_PUSH') {
      return;
    }

    const selected = (this.context.listView.selectedRows || []).filter(isFile);
    if (selected.length === 0) {
      Dialog.alert(strings.NothingSelected).catch(() => undefined);
      return;
    }

    let client: AtomClient;
    try {
      client = new AtomClient(
        this.context,
        this.properties.atomBaseUrl || '',
        this.properties.atomApiResource || '',
        /^[1-9]\d{0,9}$/.test(this.properties.atomTenantId || '') ? Number(this.properties.atomTenantId) : 0,
      );
    } catch (e) {
      Dialog.alert(`${strings.NotConfigured} ${(e as Error).message}`).catch(() => undefined);
      return;
    }

    const pc = this.context.pageContext;
    if (!pc.list) {
      Dialog.alert(strings.NotALibrary).catch(() => undefined);
      return;
    }
    // Graph's composite site id: hostname,site collection id,web id.
    const location: ISpLocation = {
      site_id: `${new URL(pc.web.absoluteUrl).hostname},${pc.site.id.toString()},${pc.web.id.toString()}`,
      list_id: pc.list.id.toString(),
    };
    const items = selected
      .map((row) => ({ listItemId: Number(row.getValueByName('ID')), name: String(row.getValueByName('FileLeafRef') || '') }))
      .filter((i) => i.listItemId > 0 && Math.floor(i.listItemId) === i.listItemId);

    const opener = document.activeElement as HTMLElement | null;
    const host = document.createElement('div');
    document.body.appendChild(host);
    const onClose = (): void => {
      ReactDOM.unmountComponentAtNode(host);
      host.remove();
      if (opener && typeof opener.focus === 'function') {
        opener.focus();
      }
    };

    ReactDOM.render(React.createElement(PushDialog, { client, location, items, onClose }), host);
  }

  private onListViewStateChanged = (): void => {
    this.updateCommand();
    this.raiseOnChange();
  };

  /** Visible only when the selection is one or more files and nothing else. */
  private updateCommand(): void {
    const cmd: Command = this.tryGetCommand('ATOM_PUSH');
    if (cmd) {
      const rows = this.context.listView.selectedRows || [];
      cmd.visible = rows.length > 0 && rows.every(isFile);
    }
  }
}
