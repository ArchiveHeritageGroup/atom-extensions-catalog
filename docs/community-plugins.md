# Community Plugins

## User Guide

Plugins written by other people in the AtoM community that we have tested next to the AHG Extensions for AtoM.

---

## What this page is

The AHG Extensions for AtoM run on an unchanged AtoM 2.10 base, so other plugins written for AtoM 2.10 can run next to them. This page lists community plugins we have installed and tested alongside the AHG plugins, with the results and anything to know before installing.

These plugins stay their authors' work. Install them from the author's repository, report problems to the author, and check the author's own install guide for the latest requirements. We do not change them or ship them in the AHG repositories.

| Plugin | Author | Licence | What it does |
|--------|--------|---------|--------------|
| metaIsadSyncPlugin | Tatiana Canelhas (META Documentos Digitais) | AGPL-3.0-or-later | Fills in ISAD(G) fields from an Archivematica AIP after a DIP upload |

: Tested community plugins

---

## metaIsadSyncPlugin

Repository, install guide and user manual: <https://github.com/tatycs/atom-plugins>

### What it does

When Archivematica uploads a DIP to AtoM, AtoM reads only the Dublin Core metadata. metaIsadSyncPlugin reads the AIP METS from the Archivematica Storage Service and fills in the ISAD(G) fields that were recorded in the transfer's `metadata.csv` as `isad.*` columns. It can run again after a metadata-only reingest, so Archivematica stays the source of the metadata.

- Conflict rules decide what happens when a value differs, is empty in AtoM, or was emptied in Archivematica.
- Terms, authority records and roles are never created on their own. Unknown values go to a review page (Manage > Pending terms (ISAD)), where they can be added, mapped to an existing term or ignored.
- A sync runs from the Sync button on a description, from the command line or from cron. Each report is kept in Manage > Jobs.

### Tested with the AHG Extensions

Tested on 29 December 2026 on a new AtoM 2.10.2 site with AHG plugins v3.121.362 and framework v2.19.90, all AHG plugins enabled, and metaIsadSyncPlugin at commit 3d6bc4e.

| Check | Result |
|-------|--------|
| Enable with `php symfony tools:atom-plugins add metaIsadSyncPlugin` | Loads next to the AHG plugins |
| `meta-isad:install` | 5 tables and 2 menu entries created |
| The plugin's test suites (METS reader, tables, engine, vocabularies, permissions, fields) | All pass |
| Dry run of a sync | Saves nothing |
| Sync of a reingested METS | Applies the current values, ignores superseded and deleted ones, sends unknown terms to Pending terms |
| Second sync of the same METS | Changes nothing |
| Settings, Pending terms and Sync when signed out | Sign-in page; no job started |
| AHG description, browse, heritage and settings pages, signed out and as administrator | No errors |

: metaIsadSyncPlugin test results with the AHG Extensions

The sync was tested through a stand-in Storage Service that served the plugin's own reingest sample. A sync of a real large AIP into thousands of descriptions has not been tested, by us or by the author.

### Installing it next to the AHG plugins

Follow the author's install guide. Points specific to an AHG site:

1. Copy `plugins/metaIsadSyncPlugin` from the author's repository into the AtoM `plugins` folder, owned by the web server user.
2. Enable it with `php symfony tools:atom-plugins add metaIsadSyncPlugin`, then clear the cache.
3. Run `php plugins/metaIsadSyncPlugin/bin/meta-isad meta-isad:install` and clear the cache again.
4. Restart the job worker and php-fpm.
5. Check that AtoM's Storage Service settings (endpoint, user, API key) are filled in. The plugin reads them; it has no settings of its own for the connection.

### Things to know

- **Sync button.** The plugin adds its button just before the page footer and then moves it into the Tasks list. With AHG plugins up to v3.121.362 the theme draws its footer only once the site has published an accessibility statement page; until then the button does not appear, although the command line and cron work. From plugins v3.121.363 the footer is always on the page.
- **Large AIPs.** The plugin loads the whole AIP METS into memory. Plan for free memory of about 8 times the METS size; PHP's `memory_limit` does not cap it. The author's install guide gives the details and a practical limit.
- **Only the source language** of a description is synced; translations are left as they are.

---

## Suggesting a plugin for this page

If you maintain an AtoM 2.10 plugin and would like it tested next to the AHG Extensions, open an issue in this repository with a link to the plugin and its install guide.
