# atom-archive-push (SPFx command set)

SharePoint Framework command set that adds **Send to Archive** to SharePoint document libraries. Selected files are sent to an AtoM archive running ahgSharePointPlugin through `/api/v2/sharepoint/push`.

## Status

**Not release-ready (v0.2.0).** The source has been corrected statically (valid ids, package assets, toolchain declaration, token resource, item identification, status contract, dialog lifecycle) but it has **not been compiled, linted or packaged**, and it has not been tested against a tenant. Before any release:

1. Build on Node 18 (see `.nvmrc`; SPFx 1.18.2 supports Node 16 and 18, not 20 or later), commit the resulting `package-lock.json`, run `npm audit`, `npm run lint`, `gulp bundle --ship` and `gulp package-solution --ship`.
2. Deploy the `.sppkg` to a test tenant's app catalog and run the end-to-end test listed in ahgSharePointPlugin's README.
3. Only then switch on `sharepoint_push_enabled` in the archive.

Moving to a newer SPFx version (and Node) should happen in its own branch with its own compatibility test.

## Build

```bash
cd atom-extensions-catalog/spfx/atom-archive-push
nvm use            # Node 18.20.8
npm ci             # after a package-lock.json has been committed; npm install the first time
npm run lint
gulp bundle --ship
gulp package-solution --ship
# .sppkg lands in sharepoint/solution/atom-archive-push.sppkg
```

## Install (per tenant)

1. **Register an Entra ID app for the AtoM API** (one per tenant, recorded in the archive under Admin > SharePoint > Tenants):
   - Expose an API with Application ID URI `api://<client-id>` and a delegated scope named `user_impersonation` (or set `sharepoint_push_required_scope` in the archive to the name you chose).
   - Give the app the **delegated** Microsoft Graph permissions `Files.Read.All` and `Sites.Read.All`, with admin consent. The archive uses them for the on-behalf-of exchange; this package does not request Graph itself.
   - The app's **display name** must match `resource` in `config/package-solution.json` (`AtoM Archive API`), or change that value before packaging.
2. **Upload the `.sppkg`** to the tenant app catalog and approve the API access request for `AtoM Archive API / user_impersonation` in the SharePoint admin centre.
3. **Set the three properties** in `sharepoint/assets/elements.xml` and `ClientSideInstance.xml` (or in the tenant-wide extensions list) before packaging:
   - `atomBaseUrl` - the archive, https, with its path prefix if it has one (`https://archive.example.org` or `https://example.org/atom`).
   - `atomTenantId` - the `sharepoint_tenant.id` row for this tenant in the archive.
   - `atomApiResource` - the AtoM API Application ID URI, `api://<client-id>`. This is the token audience. It is never derived from `atomBaseUrl`.
4. **In the archive**: register the library as a drive with ingest switched on, map each SharePoint user to an active AtoM user, list `https://<tenant>.sharepoint.com` in `sharepoint_push_allowed_origins`, and (after the end-to-end test) switch on `sharepoint_push_enabled`.

## Push flow

1. The user selects files (folders cannot be sent) in a document library and clicks **Send to Archive**.
2. The dialog sends the site (`host,siteId,webId`), the library (list id) and each item's list item id to `POST /api/v2/sharepoint/push/projection`. The archive resolves the library to its registered drive and every item to its file, reading as the user (on-behalf-of), and returns prefilled metadata per item, keyed by list item id.
3. The user reviews each document (submit stays disabled until every document has been opened), can copy a value to all documents on request, and may enter a repository and parent id (strict whole numbers; a repository set on the library is fixed).
4. Submit sends `POST /api/v2/sharepoint/push` with an `Idempotency-Key`; the archive answers **202** with the job id. A retry after a lost response returns the same job.
5. The dialog polls `GET /api/v2/sharepoint/push/jobs/{id}` with back-off, keeps going through throttling or server errors, stops on a refusal, and after ten minutes offers **Check again** instead of polling forever. Closing the dialog cancels all requests.

Errors from the archive come back as `{"error": code, "message": text}`; the dialog shows only that message, never internal detail.

## File layout

```
config/                                     # package-solution, config, serve, write-manifests
sharepoint/assets/                          # elements.xml, ClientSideInstance.xml
src/extensions/atomArchivePush/
  AtomArchivePushCommandSet.manifest.json   # SPFx manifest (component id, inline icon)
  AtomArchivePushCommandSet.ts              # Entry point (BaseListViewCommandSet)
  components/
    PushDialog.tsx                          # Dialog: load, review, submit, poll
    RepositoryPicker.tsx                    # Repository id (fixed when the library sets one)
    ParentPicker.tsx                        # Parent description id
    MetadataForm.tsx                        # Per-document metadata review
  services/
    AtomClient.ts                           # AAD-authenticated API client
    format.ts                               # String formatting and id parsing
  loc/                                      # Localised strings
```

## Known gaps

- No list of permitted repositories or parent search yet; ids are typed and checked by the archive.
- Field types are all plain text; typed controls (dates, taxonomy) need field definitions from the archive.

## Plan reference

Full architecture: `atom-extensions-catalog/docs/technical/ahgSharePointPlugin_Implementation_Plan.md` sections 6.5 and 17 (Phase 2.B).

## Licence

GPL-3.0-or-later. See the repository [LICENSE](../../LICENSE) and [LICENSING.md](../../LICENSING.md).
