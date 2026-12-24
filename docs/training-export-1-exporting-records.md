---
title: "Training: Export, Sharing and Integration, Part 1 - Exporting Records"
subtitle: "Step-by-step guide to CSV, EAD, Dublin Core and EAC-CPF exports and the fourteen metadata standards"
author: "Dr Johan Pieterse"
---

| Field | Value |
|---|---|
| Document title | Training: Export, Sharing and Integration, Part 1 - Exporting Records |
| Author | Dr Johan Pieterse |
| Owner | The Archive and Heritage Group (Pty) Ltd |
| Version | 1.0 |
| Status | Released |
| Date | 11 November 2026 |
| Prepared for | Archivists, librarians and system administrators |
| Classification | Public |
| Reference | AHG-TRN-EXP-01 |

: Document control

This guide goes with part 1 of the export, sharing and integration training videos. Descriptions, authority records, repositories and accessions can be exported for spreadsheets, for other archives, and in the metadata standards other sectors and systems expect. Allow about 15 minutes.

## Before you start

| What | Notes |
|---|---|
| Account | An editor or administrator. |
| Plugins | Export (ahgExportPlugin) and Metadata Export (ahgMetadataExportPlugin), enabled. |
| Version | Plugins v3.121.203 or later. Before v3.121.200 no metadata export worked, and the authority export included user accounts; before v3.121.203 EAD3 of a description with records below it, EAC-CPF and Schema.org failed. |
| Drafts | The CSV exports include draft records. Treat the files as internal. Metadata Export leaves drafts out unless an editor includes them. |

: What you need before you start

## 1. The export dashboard

Open **Manage > Export** (`/export`). It has four areas:

| Area | Formats |
|---|---|
| Archival descriptions | CSV (many records), EAD 2002 and Dublin Core (one record) |
| Authority records | EAC-CPF, CSV |
| Repositories | CSV |
| Accessions | CSV, in the layout the ingest wizard reads back |

: Export areas

## 2. Many records to CSV

Choose **CSV** under Archival Descriptions. Narrow the export to one repository or to levels of description, set a limit, and choose **Export**. The file has one row per description: identifier, slug, title, level, repository, parent, scope and content, extent, and the other ISAD(G) text fields. It does not yet carry dates or creators.

## 3. One record to EAD 2002 or Dublin Core

Choose **EAD 2002** or **Dublin Core**, type the record's identifier (for example `HRD/1`) or its slug in **Record**, and choose **Export**. The record opens as XML; EAD includes the records below it. The same exports are on the record itself.

## 4. Authority records to EAC-CPF

Under **Authority Records**, choose **EAC-CPF** or **CSV**, optionally an entity type (person, family, corporate body) and a limit. Only authority records are included, not user accounts, repositories or donors.

## 5. Fourteen metadata standards

**Metadata Export** (`/metadataExport`) groups the standards by sector:

| Sector | Standards |
|---|---|
| Archives | EAD3, Records in Contexts (RiC-O, JSON-LD), METS, EAC-CPF |
| Libraries | MODS 3.7, MARC21 (MARCXML and binary .mrc), BIBFRAME |
| Museums | LIDO |
| Galleries | VRA Core |
| Audiovisual | PBCore, EBUCore |
| Preservation | PREMIS |
| Web | Schema.org (JSON-LD) |

: Metadata standards

Under **Quick Export**, choose the standard, type the record's slug, and choose whether to include the records below it and its digital objects. EAC-CPF takes an authority record's slug. Every export is listed under **Recent Exports**. For many records, use the command line: `php symfony metadata:export --format=ead3 --slug=<slug> --output=<folder>`.

## Recap

| Task | Where |
|---|---|
| Many descriptions | Export, Archival Descriptions, CSV |
| One record | Export, EAD 2002 or Dublin Core, by identifier or slug |
| Authority records | Export, Authority Records, EAC-CPF |
| Other standards | Metadata Export, Quick Export |

: Recap

Next in this series: part 2, sharing a record with a time-limited link.
