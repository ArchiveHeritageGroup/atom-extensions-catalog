---
title: "Training: Export, Sharing and Integration, Part 6 - Reliable Email: Bounces and the Suppression List"
subtitle: "Step-by-step guide to blocking addresses that bounce or complain, by hand and from your mail provider"
author: "Dr Johan Pieterse"
---

| Field | Value |
|---|---|
| Document title | Training: Export, Sharing and Integration, Part 6 - Reliable Email: Bounces and the Suppression List |
| Author | Dr Johan Pieterse |
| Owner | The Archive and Heritage Group (Pty) Ltd |
| Version | 1.0 |
| Status | Released |
| Date | 26 December 2026 |
| Prepared for | Administrators who look after the email the catalogue sends |
| Classification | Public |
| Reference | AHG-TRN-EXP-06 |

: Document control

This guide goes with part 6 of the export, sharing and integration training videos. When an address bounces, or someone marks your mail as spam, sending to it again harms your standing with mail providers, and more of your mail starts landing in spam folders. The suppression list holds the addresses the catalogue must not email. Allow about 10 minutes.

## Before you start

| What | Notes |
|---|---|
| Account | An administrator. The suppression list is for administrators only. |
| Plugin | Email Delivery (ahgEmailDeliveryPlugin), enabled. |
| Email | Set up and switched on in AHG Settings > Email. |
| Version | Plugins v3.121.347 or later. Before v3.121.345 the list was kept but no email was checked against it; before v3.121.347 a soft bounce could unblock an address that had been blocked by hand, by complaint or by a hard bounce, and confirmation messages showed twice. |

: What you need before you start

## 1. Open the suppression list

The list has no menu entry yet. Open it at `/admin/email/suppressions`. Four counts at the top show how many addresses are blocked and why: the total, bounces, spam complaints and those blocked by hand.

## 2. Block an address by hand

Use **Add manual suppression** on the right, for example when someone asks you to stop emailing them.

| Field | What to enter |
|---|---|
| Email address | The address to block. Capitals do not matter. |
| Reason | Bounce, Spam complaint, Manual or Unsubscribe. |
| Note | Why you blocked it, for your own records. The note is stored but not shown in the list. |

: Manual suppression fields

Choose **Suppress**. The address appears in the list with its reason, type, count, source (manual) and the date of the last event.

## 3. What the block does

Every email the catalogue sends through its shared email service is checked against the list first: notices, reminders, alerts and the rest. Nothing goes to a blocked address. The refusal is written to the server's error log and, for notices that report their failures, to the error log in AHG Settings. A message to several addresses still goes to the ones that are not blocked.

A few older screens still send email on their own and are not checked yet: the registry, SAHRA permits, artwork requests, and the request-to-publish and feedback forms.

## 4. Bounces and complaints from your mail provider

Your mail provider can report bounces and spam complaints to the catalogue by itself, at `/email/bounce`. Your system administrator sets this up once:

- A shared secret, `app_email_webhook_secret`, in the site's `config.php`. Until it is set, the address refuses every report.
- Your provider sends the secret in an `X-Webhook-Secret` header.
- Amazon SES (through SNS), Mailgun and SendGrid reports are understood, as is a plain message giving the address and the type. With SNS, the subscription has to be confirmed once by hand.

| Report | Effect |
|---|---|
| Hard bounce (no such address) | Blocked at once. |
| Spam complaint | Blocked at once. |
| Soft bounce (mailbox full, server busy) | Counted. Blocked once it reaches three. |

: How provider reports are handled

A soft bounce never weakens an existing block: an address blocked by hand, by a complaint or by a hard bounce stays blocked.

## 5. Find and remove an address

Type part of an address in the search box, or pick a reason, and choose **Filter**. The list shows up to 500 entries, newest event first.

If an address works again, choose the bin button on its row and confirm. Email to it is sent as normal from then on.

## Known limits

- No menu entry: the list is reached by its address.
- The note is not shown in the list.
- The few older screens named in section 3 are not checked against the list.
- Automatic reports need the shared secret set by your system administrator.

## Recap

1. Blocked addresses get no email from the shared email service.
2. Block an address by hand with a reason and a note.
3. Hard bounces and complaints from your provider are blocked at once; soft bounces after three.
4. Remove an address when it works again.
