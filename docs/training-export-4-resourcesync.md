---
title: "Training: Export, Sharing and Integration, Part 4 - Keeping Aggregators in Step with ResourceSync"
subtitle: "Step-by-step guide to the ResourceSync lists your catalogue publishes, and what aggregators read from them"
author: "Dr Johan Pieterse"
---

| Field | Value |
|---|---|
| Document title | Training: Export, Sharing and Integration, Part 4 - Keeping Aggregators in Step with ResourceSync |
| Author | Dr Johan Pieterse |
| Owner | The Archive and Heritage Group (Pty) Ltd |
| Version | 1.1 |
| Status | Released |
| Date | 26 December 2026 |
| Prepared for | Administrators who share their catalogue with portals, aggregators and search services |
| Classification | Public |
| Reference | AHG-TRN-EXP-04 |

: Document control

This guide goes with part 4 of the export, sharing and integration training videos. ResourceSync (ANSI/NISO Z39.99-2017) is an open standard that tells portals and search services which records you publish and which have changed, so they copy only what is new instead of crawling your whole site. Your catalogue publishes the lists; the aggregator reads them. Allow about 10 minutes.

## Before you start

| What | Notes |
|---|---|
| Account | None to read the lists: they are public. Changing the page size needs your system administrator. |
| Plugin | ResourceSync (ahgResourceSyncPlugin), enabled. |
| Version | Plugins v3.121.348 or later. Before v3.121.344 the discovery file `/.well-known/resourcesync` answered "not found", so aggregators could not find the other lists; before v3.121.346 the change list was not in date order; before v3.121.348 a withdrawn record only reached the change list if your system administrator recorded it. |
| What to give the aggregator | Your site's address. It finds everything else from `/.well-known/resourcesync`. |

: What you need before you start

## 1. The discovery file

Every ResourceSync aggregator starts at the same fixed address on your site:

`https://<your site>/.well-known/resourcesync`

It holds one entry, the address of your capability list. You do not need to tell the aggregator anything else.

## 2. The capability list

`/resourcesync/capabilitylist.xml` names the two lists your site keeps:

| List | Address | What it holds |
|---|---|---|
| Resource list | `/resourcesync/resourcelist.xml` | Every published description, with the date it last changed. |
| Change list | `/resourcesync/changelist.xml` | Only the descriptions created, updated or withdrawn in the last 30 days. |

: The two lists

## 3. The resource list

Each entry gives the public address of a description (its ordinary page on your site) and the date and time it last changed, in UTC. The list comes in pages. A `next` link at the top of each page leads to the following one (`?page=2` and so on), so an aggregator can walk the whole catalogue.

Only published descriptions appear. Drafts are never listed, and neither is the top of the hierarchy that AtoM keeps for itself. The rule is the same one OAI-PMH harvesting uses, so both give the same set of records.

## 4. The change list

The change list covers a window of 30 days; its `from` and `until` dates are shown at the top. Each entry says what happened:

| Change | Meaning |
|---|---|
| created | The description was published and has not been edited since. |
| updated | The description changed within the window. |
| deleted | The description was withdrawn from the public lists (see section 5). |

: Change types

An aggregator that visited last week reads only these entries, not the whole resource list.

## 5. Withdrawn records

Deleting or unpublishing a description removes it from the resource list straight away. The next time an aggregator reads the lists, the description appears in the change list as deleted, under the same address it was listed with, so the aggregator removes its copy too. The same happens when a description is hidden from the public for another reason, such as an embargo. You do not need to do anything else.

If you publish the description again, the deleted entry goes away and the description is listed again.

Descriptions withdrawn before your site had v3.121.348 are not covered. Your system administrator can still record those on the server.

## 6. Page size and window

Both are set by your system administrator, not on a settings screen:

| Setting | Default | Effect |
|---|---|---|
| Page size | 1000, or the OAI repository's resumption token limit when one is set | Entries per page of the resource list and change list. |
| Change list window | 30 days | How far back the change list reaches. |

: ResourceSync settings

## Known limits

- A withdrawal reaches the change list when an aggregator next reads the lists, and carries that time, not the moment of the change.
- If a description's address (slug) changes, the old address is not reported as deleted.
- "Created" is shown only for a description that has not been edited since it was published; anything edited since shows as "updated".
- Your catalogue is the source only. It publishes lists for others to read; it does not read other sites' ResourceSync lists. To bring in records from another catalogue, use OAI-PMH harvesting (part 3).

## Recap

1. Aggregators start at `/.well-known/resourcesync`.
2. The resource list holds every published description, in pages.
3. The change list shows what was created, updated or withdrawn in the last 30 days.
4. Drafts are never listed.
5. Withdrawals are reported automatically: unpublish or delete, and aggregators are told.
