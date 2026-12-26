# ahgMandatePlugin - Technical Documentation

> Written 26 December 2026 for release 4.0.0. User guide: `mandates-user-guide.md`.


Mandates (legislation, regulation, policy, delegation) as linked entities, in
place of free text only (#261). A mandate authorises agents (ISAAR authority
records) and governs functions (ISDF), each link with dates.

- Browse and view: `/mandate`, `/mandate/:id` (public).
- Add and edit: `/mandate/add`, `/mandate/:id/edit` (editors, administrators).
- Link: `/mandate/link` (editors), also reached from the authority record page,
  the function page and the mandate page.
- Import: `/mandate/import` - a starter list shipped by an installed module, or
  an uploaded CSV.
- RiC-O: `/mandate/:id/ric` - `rico:Mandate`, `rico:hasOrHadMandateType`,
  `rico:authorizes` each agent (with a dated `rico:MandateRelation`) and
  `rico:regulatesOrRegulated` each function's activity.

The ISAAR "Mandates/sources of authority" text is never changed. On the
authority record page, editors see each mention in it with a button that turns
it into a link; the link keeps the mention it came from.

## Starter lists for country modules

The core is jurisdiction-neutral and ships no legislation. A country module
offers its own list by adding `data/mandates/<name>.csv` to its plugin
directory. The import page lists those files from enabled plugins. Columns:

```
title,type,identifier,jurisdiction,in_force_from,in_force_to,text_url,description
```

Only `title` is required; rows already present (same title, identifier and
jurisdiction) are skipped, so a list can be imported again safely.

## Tables

`mandate`, `mandate_link` (see `database/install.sql`).

## Check

`php ahgMandatePlugin/testing/mandate-check.php`
