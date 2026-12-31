# Reparative description review

Older descriptions can contain harmful or outdated language: colonial and
apartheid-era classifications, outdated names for peoples, and terms about
disability or slavery that describe people by what was done to them. This
feature helps staff find that language, decide what to do about it, keep the
original wording as evidence, and record every decision. It is provided by the
Reparative Description Review plugin (ahgReparativeDescriptionPlugin, version
0.1.0).

Nothing changes a description automatically. The scan only lists matches. A
description changes only when a reviewer applies a revision and gives a reason.

## The term list

Administrators manage the list at **Reparative description review > Term list
and settings** (`/admin/reparative/terms`). Each term has a language, a
category, a severity (low, medium or high), an explanation, suggested
alternatives and the source of the guidance.

A term matches whole words in any letter case. A phrase matches with any
spacing. End a term with `*` to match word endings: `handicap*` finds
"handicapped".

The plugin ships a small starter list, each entry with its source. It is a
starting point, not an authoritative list. Review it with the communities
concerned and with subject experts, add your own terms, and switch off any that
do not suit your collections. Changes take effect at the next scan.

## Running the scan

The scan runs on the server:

```
php symfony reparative:scan                 # every description
php symfony reparative:scan --root-id=1234  # one record and everything below it
```

It reads the text fields of each description (title, scope and content,
archival history and the other ISAD(G) text fields) in each language that has
terms. It uses no AI. Schedule it weekly with cron: decisions already taken are
kept, and a match that is no longer in the text leaves the queue.

The scan skips a term when the text is quoting or naming it rather than using
it:

- inside quotation marks, for example a quoted historical title or inscription;
- followed by `[sic]`;
- after "formerly known as", "formerly called", "then called" or "originally
  titled" in the same sentence.

## The review queue

Editors and administrators open **Reparative description review**
(`/admin/reparative`). The queue shows matches on records you may edit and read;
drafts, security classification, donor restrictions and embargoes apply as
elsewhere. Filter by status, severity and category. High severity comes first.

Choose **Review** to see the field with the matches marked, the guidance for the
term, and the decisions taken on the record so far. You can:

- **Save revision**: write the field as it should read. The revision is kept in
  the review; the description does not change yet.
- **Apply revision to the description**: a separate step. Give a reason. The
  description is saved with the revised text, through the normal record save,
  so search results follow.
- **Save note**: add a context note, for example to explain why a quoted title
  keeps its original wording. Tick **Show on the public description page** to
  display it under the record's heading.
- **Keep as is**: the wording stays. A reason is required.
- **Not a match (dismiss)**: the scan was wrong here. A reason is required.
- **Defer**: come back to it later. **Reopen** puts a decided match back in the
  queue.

## The original is kept

The first time a reviewer saves a revision or note on a field, the field's text
at that moment is stored as the original. It is never overwritten, and the review
page always shows it as "Original text" beside the current text and the
revision.

## The decision log

Every decision is recorded with who made it, when, the decision, the reason, and
the text before and after. Changes to the term list and to the AI setting are
recorded too. The log for a description is at the foot of its review page.

## AI suggestions (optional, off by default)

An administrator can switch on **Allow AI suggestions** on the settings page.
Then a reviewer can choose **Ask for an AI suggestion** on a match. The field is
sent only through the AHG AI gateway, never for a record excluded from AI use,
and the answer is stored in the decision log as a suggestion. It is never
applied by itself: a reviewer may copy it into a revision. With the setting off,
no AI service is called.

## For administrators

Install the tables from the plugin's `database/install.sql`, enable the plugin,
then run the scan. An offline check of the scanner and the starter list:

```
php ahgReparativeDescriptionPlugin/tests/scanner-check.php
```
