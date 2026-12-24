---
title: "Training: Export, Sharing and Integration, Part 3 - Harvesting with OAI-PMH"
subtitle: "Step-by-step guide to adding a peer catalogue, harvesting a set of its descriptions, and checking what arrived"
author: "Dr Johan Pieterse"
---

| Field | Value |
|---|---|
| Document title | Training: Export, Sharing and Integration, Part 3 - Harvesting with OAI-PMH |
| Author | Dr Johan Pieterse |
| Owner | The Archive and Heritage Group (Pty) Ltd |
| Version | 1.0 |
| Status | Released |
| Date | 12 November 2026 |
| Prepared for | Administrators and archivists who bring in descriptions from other catalogues |
| Classification | Public |
| Reference | AHG-TRN-EXP-03 |

: Document control

This guide goes with part 3 of the export, sharing and integration training videos. OAI-PMH is the open standard archives use to share metadata. A harvest reads descriptions from another catalogue, a peer, and creates them here as drafts, keeping the identifier each one has in its source. Allow about 15 minutes.

## Before you start

| What | Notes |
|---|---|
| Account | An administrator. Every federation page is for administrators only. |
| Plugin | OAI-PMH federation (ahgFederationPlugin), enabled. |
| Version | Plugins v3.121.212 or later. Before v3.121.210 a harvest started from the web stopped after 90 seconds without importing anything; before v3.121.211 the Dublin Core type did not set the level of description; before v3.121.212 the Harvest Log's record links opened the wrong page. |
| The other catalogue | Its OAI-PMH address, for example `https://heratio.org/oai`. The video uses the Heratio demonstration catalogue as a practice peer. |

: What you need before you start

## 1. The federation dashboard

Open **Federation** from the administration menu (`/admin/federation`). The dashboard counts your peers and harvested records, lists the peers with their last harvest, and shows every recent harvest, the failed ones too.

## 2. Add and test a peer

**Federation Peers** (`/admin/federation/peers`) lists each catalogue you harvest from: its address, default format, last harvest and the number of records that came from it. **Add Peer** opens the form.

| Field | What to enter |
|---|---|
| Name | A name you will recognise, for example "Heratio (practice)". |
| OAI-PMH Base URL | The address without any `?verb=` part. |
| Description, Contact Email | Optional, for your own reference. |
| Default Metadata Format | Dublin Core (oai_dc) unless the peer offers a richer format you need. |
| Default Set | Optional: the set to harvest when none is chosen. |
| Harvest Interval (hours) | How often a scheduled harvest runs. |
| API Key | Only if the peer requires one. |
| Active | Inactive peers are left out of scheduled harvests. |

: Peer fields

**Test**, next to the address, asks the other catalogue to identify itself and shows its name and the formats it offers. Test before you save, and again whenever a harvest fails.

## 3. Run a harvest

On the peers list, choose **Harvest** for the peer.

| Option | What it does |
|---|---|
| Metadata Format | The format to request, for example oai_dc. |
| Set | One set (a collection in the other catalogue) or All records. The available sets are listed on the right. |
| From / Until | Only records changed in that period. |
| Full harvest | Takes everything in the set. Without it, only records changed since the last harvest are fetched, so a set harvested earlier today may return nothing. |

: Harvest options

Choose **Start Harvest**. The progress panel counts the records read, created, updated, skipped and in error, and the summary gives the time taken. The harvest runs while the page is open, so harvest a large catalogue set by set, or by date range.

## 4. Check what arrived

**Harvest Log** (`/admin/federation/log`) has one line per record and per harvest: the date, the peer, the record created here (a link to it), its identifier in the source catalogue, whether it was created, updated or deleted, and the format. Filter by peer or action. This is how you trace a record back to where it came from.

Each harvested record is a **draft**, so nothing is public until you have checked it and published it. From Dublin Core the harvest fills in:

| Dublin Core | Becomes |
|---|---|
| title | Title |
| description | Scope and content |
| identifier | Reference code (the first one that is not a web address) |
| type | Level of description, when it names a level that exists here (Collection, Item, File, Fonds) |
| format | Extent and medium |
| creator, date | A creation event with its creator and date |
| subject, coverage | Subject and place access points |
| language, rights | Language of material, conditions of access |

: What a Dublin Core harvest fills in

A creator, subject or place that does not exist here yet is created as a new authority record or term, so review those as well.

## 5. Harvest again

Harvesting a set a second time never makes duplicates. Records are matched on their source identifier and updated in place, and the Harvest Log records the update.

## Known limits

| Limit | What to do |
|---|---|
| Dublin Core carries no hierarchy | Items arrive as separate top-level records, not under their collection. Move them under the right parent after the harvest. |
| No "harvested from" panel on the record page | Use the Harvest Log to see a record's source. |
| The harvest runs in the web page | Keep each harvest to a set or a date range. |

: Known limits

## Recap

| Task | Where |
|---|---|
| Add and test a peer | Federation, Peers, Add Peer, Test |
| Harvest | Peers, Harvest: format, set, Full harvest, Start Harvest |
| Trace a record to its source | Federation, Harvest Log |
| Make records public | Check each draft, then publish it |

: Recap

Next in this series: part 4, keeping aggregators in step with ResourceSync.
