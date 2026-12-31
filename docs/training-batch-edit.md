---
title: "Training: Batch Edit"
subtitle: "Step-by-step guide to changing many descriptions at once from the clipboard, with a preview before anything is saved"
author: "Dr Johan Pieterse"
---

| Field | Value |
|---|---|
| Document title | Training: Batch Edit |
| Author | Dr Johan Pieterse |
| Owner | The Archive and Heritage Group (Pty) Ltd |
| Version | 1.1 |
| Status | Released |
| Date | 31 December 2026 (4.0.0: grid editing and rollback added) |
| Prepared for | AtoM users of the AHG extensions |
| Classification | Public |
| Reference | AHG-TRN-DESC-01 |

: Document control

This guide goes with the training video of the same name ([watch on YouTube](https://youtu.be/EDY8W2qkO3E)). Batch edit applies one set of changes to every description on the clipboard: level of description, repository, publication status, access and reproduction conditions, languages, access points and creators, a date, and title renaming. A preview shows every change before anything is saved.

You will put four draft letters on the clipboard, set their level, publish them, add a place, rename their titles, and fix one deliberate mistake. Allow about 15 minutes.

## Before you start

| What | Notes |
|---|---|
| An editor or administrator account | Batch edit is open to editors and administrators. |
| Up to 500 descriptions at a time | Larger selections are refused; split them. |
| The practice file | `mission-station-letters-practice.csv` in `docs/training-files/` of the AHG extensions catalogue: a fonds with four draft letters whose titles say "Ltr". Import it with Data Ingest, choosing "Use hierarchy from CSV" (see the hierarchical CSV training). |

: What you need before you start

## 1. Put the descriptions on the clipboard

1. Open the **Browse** menu and choose **Archival descriptions**. The newest are listed first; open **Mission Station Letters (training)**.
2. Click **Browse as list**. The fonds and its four letters are listed.
3. Click the paperclip button on each letter. The count on the **Clipboard** menu (paperclip icon in the top bar) goes up with each one.

![The Clipboard menu shows four descriptions.](images/training-batch-edit/01-clipboard-count.png)

4. Open the **Clipboard** menu and choose **Go to clipboard**. Check that exactly the descriptions you want are listed, and nothing else; batch edit changes everything on the clipboard.

![The clipboard with the four letters.](images/training-batch-edit/02-clipboard.png)

## 2. Fill in the batch form

Click **Batch edit**. One form applies to every description on the clipboard. The rule at the top of the form:

> Fill in only what should change. Empty fields are left alone. Access points, dates and creators are added; existing ones are never removed. Nothing is saved until you have seen the preview.

1. **Level of description**: Item. **Publication status**: Published.

![Level of description and publication status set.](images/training-batch-edit/03-fields.png)

2. **Add access points and creators**, Place access points: type the place exactly as it appears in the places taxonomy, one per line. The deliberate mistake: type `Capetown` as one word.
3. **Rename titles**: Find `Ltr`, Replace with `Letter`.

![Rename titles: Ltr replaced with Letter.](images/training-batch-edit/04-rename.png)

Find and replace is plain text, never a pattern. It matches case unless you tick **Ignore case**. **Add prefix** and **Add suffix** put text before or after every title.

## 3. Preview and fix

Click **Preview**. Nothing is saved yet. Batch edit stops with "No single place term named "Capetown"": no place has that exact name, and batch edit never creates a new term by accident.

![The preview stops on the misspelt place.](images/training-batch-edit/05-error.png)

Correct the place to `Cape Town`, two words, as it is in the taxonomy, and click **Preview** again.

The preview lists every description and every field that will change, with what it has now (Before) and what it will have (After). Descriptions that already have the new values are skipped. Read it before you apply.

![The preview: before and after, description by description.](images/training-batch-edit/06-preview.png)

Use **Back** to change the form; your entries are kept.

## 4. Apply

Click **Apply to 4 description(s)**. Each description is saved exactly as the edit form would save it, so the search index and the audit trail stay in step. The result lists each description as Updated, Skipped or Error, with the fields changed.

![Batch edit - done: four descriptions updated.](images/training-batch-edit/07-result.png)

## 5. Check the result

Open one of the letters. It has its full title, the level Item, the place Cape Town, and it is published.

![A letter after the batch edit.](images/training-batch-edit/08-record.png)

## What each field does

| Field | Effect |
|---|---|
| Level of description, Repository, Publication status | Set to the value chosen |
| Conditions governing access, reproduction | Replace the current text |
| Language(s) of material | Added to, or used instead of, the current languages |
| Subject, place, genre access points; creators | Added; names must match exactly one existing term or authority record |
| Add a date | Adds a date of the chosen type; a year or year and month is completed to the first or last day |
| Rename titles | Plain-text find and replace, with optional prefix and suffix |

: Batch edit fields

## Edit in a grid (4.0.0)

Batch edit gives every description the same value. When each description needs its own value, use the grid instead: a table with one row per clipboard description and one column per field.

1. Open the batch edit form from the clipboard and click **Edit in a grid**.
2. Under **Columns**, tick what to show - Title, Identifier, Level of description, Dates (date, start and end of the first creation date), Subject, Place and Genre access points - and click **Show columns**.
3. Click a cell, or move to it with the arrow keys. **Home** and **End** go to the start and end of the row; **Ctrl+Home** and **Ctrl+End** to the first and last cell.
4. Press **Enter** or **F2** to edit the cell. **Enter** keeps the edit and **Escape** cancels it. **Tab** keeps the edit and leaves the table. A double click also opens a cell.
5. Edited cells are shaded. A title cannot be left empty, and start and end dates take YYYY, YYYY-MM or YYYY-MM-DD; a cell that breaks a rule shows why and stays open.
6. Access point cells hold names separated by semicolons, exactly as in the taxonomy. Removing a name removes that access point; nothing new is created.
7. With more than 25 descriptions the grid has pages. Your edits are kept when you change page or columns.
8. Click **Preview**. Every cell is checked again on the server; a cell in error sends you back to its page with the reason. The preview lists before and after for every change, as for batch edit, then **Apply** saves.

Rows marked **Read only** are descriptions you may not edit; they are shown but cannot be changed. Each record is saved through the same path as batch edit, so the audit trail, search index and rollback behave the same.

## Roll back a batch or grid save (4.0.0)

A batch edit, batch rename or grid save can be undone as one step.

1. After applying, click **Roll back this save** on the result page, or open **Batch history and rollback** from the batch edit form and click **Review rollback** next to the save.
2. The rollback page shows, for every description, what it holds now and what it will get back. Nothing is changed yet.
3. Click **Roll back**. The descriptions get their earlier values back, added access points, dates and creators are removed, and removed access points are put back. The rollback is recorded in the audit trail and the search index is updated.

A rollback restores every description or none. If any description has been edited since the save, or you may not edit it, the whole rollback is refused and the page lists those descriptions and the reason. Fix or accept them by hand; the rest stay as the save left them.

Only the user who ran the save, or an administrator, can roll it back. Administrators see everyone's saves in the batch history; others see their own. Saves made before 4.0.0 did not record enough to be rolled back and are not listed.

## Recap

1. Put the descriptions on the clipboard, and check it.
2. Batch edit: fill in only what should change.
3. Access points and creators: exact names from the taxonomy or authority records.
4. Preview, and fix what it reports.
5. Apply, then check a record.
6. To give each description its own value, use the grid; to undo a save, roll it back from the batch history.

## Cleaning up

To remove the practice records, open the fonds and choose **Delete**. AtoM deletes the letters under it as well. Clear the clipboard from the Clipboard menu.
