---
title: "Training: Export, Sharing and Integration, Part 2 - Time-Limited Share Links"
subtitle: "Step-by-step guide to sharing one record with a link that expires, and managing and revoking links"
author: "Dr Johan Pieterse"
---

| Field | Value |
|---|---|
| Document title | Training: Export, Sharing and Integration, Part 2 - Time-Limited Share Links |
| Author | Dr Johan Pieterse |
| Owner | The Archive and Heritage Group (Pty) Ltd |
| Version | 1.1 |
| Status | Released |
| Date | 12 November 2026 |
| Prepared for | Archivists, reference staff and administrators |
| Classification | Public |
| Reference | AHG-TRN-EXP-02 |

: Document control

This guide goes with part 2 of the export, sharing and integration training videos. A share link shows one record to someone without an account, until a date you choose, and logs every visit. Allow about 10 minutes.

## Before you start

| What | Notes |
|---|---|
| Account | One that may create share links (the share_link.create permission; administrators always can). Only editors and administrators can share a draft record. |
| Plugin | Time-limited share links (ahgTimeLimitedShareLinkPlugin), enabled. |
| Version | Plugins v3.121.208 or later. Before v3.121.205 the link was created but never shown; before v3.121.206 the shared page showed only title, reference code and scope; before v3.121.208 Revoke ended on a blank page. |
| Limits | Links expire at most 90 days ahead unless the account may issue longer links. Classified records need the classified-sharing permission and the right clearance. |

: What you need before you start

## 1. Create a link

On the record, choose **Share this record**.

| Field | What to enter |
|---|---|
| Expires on | The last day the link works; the default is 14 days ahead. |
| Recipient email | Who it is for, kept with the link for the record. |
| Note for recipient | Optional. |
| Max visits | Optional; after that many views the link stops working. |

: Share link fields

Choose **Create share link**. The link appears below the form; **Copy link** copies it for an email or a message.

## 2. What the recipient sees

The recipient opens the link without signing in. The page shows who shared it and when it expires, then the record's reference code, level, dates, creator, extent and repository, its scope and content, and the reference image. Rights still apply: when a current right on the record disallows display, the image is left out and the page says why.

## 3. Manage and revoke links

**Manage > Share links** (`/admin/share-links`) lists the links with their record, recipient, expiry and visits; filter by status, issuer or text. A link's page shows its details, the public URL and its access log: every view, and every refused attempt (expired, revoked or over its visit limit). **Revoke** stops a link at once; anyone who opens it afterwards is told it is no longer available, and the attempt is logged.

## Recap

| Task | Where |
|---|---|
| Share a record | Record, Share this record |
| See who opened it | Manage, Share links, the link's access log |
| Stop a link | The link's page, Revoke |

: Recap

Next in this series: part 3, harvesting with OAI-PMH federation.
