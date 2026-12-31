# NARSSA Disposal and Transfer - User Guide

**Plugin:** `ahgNARSSAPlugin`
**Platform:** AHG Extensions for AtoM
**Author:** The Archive and Heritage Group (Pty) Ltd
**Last updated:** December 2026

## What this guide covers

How an administrator disposes of records under the authority of the National Archives and Records Service of South Africa (NARSSA). It starts with the retention schedule and ends with the stub that stays behind. It also covers transfer packages.

Open **Manage > NARSSA disposal**. Only administrators can use these screens. You need two administrators, because nobody may dispose of items on a manifest they submitted or recorded the reply for.

## The process at a glance

<div style="overflow-x:auto;margin:1rem 0"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 602" role="img" aria-label="NARSSA disposal process from retention to stub" style="max-width:100%;height:auto;font-family:Arial,Helvetica,sans-serif"><rect x="5" y="5" width="430" height="52" rx="6" fill="#10373E" stroke="#10373E"/><text x="20" y="26" font-size="14" font-weight="bold" fill="#ffffff">1. Assign retention</text><text x="20" y="45" font-size="12" fill="#ffffff">A schedule and start date are given to the record</text><line x1="220" y1="57" x2="220" y2="73" stroke="#10373E" stroke-width="2"/><path d="M214 71 L226 71 L220 79 Z" fill="#10373E"/><rect x="5" y="79" width="430" height="52" rx="6" fill="#10373E" stroke="#10373E"/><text x="20" y="100" font-size="14" font-weight="bold" fill="#ffffff">2. Due for disposal</text><text x="20" y="119" font-size="12" fill="#ffffff">The system lists records past retention, without holds</text><line x1="220" y1="131" x2="220" y2="147" stroke="#10373E" stroke-width="2"/><path d="M214 145 L226 145 L220 153 Z" fill="#10373E"/><rect x="5" y="153" width="430" height="52" rx="6" fill="#10373E" stroke="#10373E"/><text x="20" y="174" font-size="14" font-weight="bold" fill="#ffffff">3. Create manifest</text><text x="20" y="193" font-size="12" fill="#ffffff">Select records. The manifest gets a number</text><line x1="220" y1="205" x2="220" y2="221" stroke="#10373E" stroke-width="2"/><path d="M214 219 L226 219 L220 227 Z" fill="#10373E"/><rect x="5" y="227" width="430" height="52" rx="6" fill="#10373E" stroke="#10373E"/><text x="20" y="248" font-size="14" font-weight="bold" fill="#ffffff">4. Submit</text><text x="20" y="267" font-size="12" fill="#ffffff">The list is locked. Send the PDF or CSV to NARSSA</text><line x1="220" y1="279" x2="220" y2="295" stroke="#10373E" stroke-width="2"/><path d="M214 293 L226 293 L220 301 Z" fill="#10373E"/><rect x="5" y="301" width="430" height="52" rx="6" fill="#F2EDE6" stroke="#10373E"/><text x="20" y="322" font-size="14" font-weight="bold" fill="#10373E">5. NARSSA replies</text><text x="20" y="341" font-size="12" fill="#10373E">Approved, refused or retained, item by item</text><line x1="220" y1="353" x2="220" y2="369" stroke="#10373E" stroke-width="2"/><path d="M214 367 L226 367 L220 375 Z" fill="#10373E"/><rect x="5" y="375" width="430" height="52" rx="6" fill="#10373E" stroke="#10373E"/><text x="20" y="396" font-size="14" font-weight="bold" fill="#ffffff">6. Record the reply</text><text x="20" y="415" font-size="12" fill="#ffffff">Authority number, date, letter and each decision</text><line x1="220" y1="427" x2="220" y2="443" stroke="#10373E" stroke-width="2"/><path d="M214 441 L226 441 L220 449 Z" fill="#10373E"/><rect x="5" y="449" width="430" height="52" rx="6" fill="#10373E" stroke="#10373E"/><text x="20" y="470" font-size="14" font-weight="bold" fill="#ffffff">7. Dispose</text><text x="20" y="489" font-size="12" fill="#ffffff">A second administrator confirms. Holds are checked again</text><line x1="220" y1="501" x2="220" y2="517" stroke="#10373E" stroke-width="2"/><path d="M214 515 L226 515 L220 523 Z" fill="#10373E"/><rect x="5" y="523" width="430" height="52" rx="6" fill="#10373E" stroke="#10373E"/><text x="20" y="544" font-size="14" font-weight="bold" fill="#ffffff">8. Stub</text><text x="20" y="563" font-size="12" fill="#ffffff">Files and description removed. The stub stays</text><line x1="435" y1="105" x2="470" y2="105" stroke="#653332" stroke-width="2" stroke-dasharray="4 3"/><rect x="470" y="79" width="225" height="52" rx="6" fill="#ffffff" stroke="#653332"/><text x="482" y="100" font-size="12" font-weight="bold" fill="#653332">Left out</text><text x="482" y="118" font-size="11" fill="#653332">Legal hold, permanent, open manifest</text><line x1="435" y1="401" x2="470" y2="401" stroke="#653332" stroke-width="2" stroke-dasharray="4 3"/><rect x="470" y="375" width="225" height="52" rx="6" fill="#ffffff" stroke="#653332"/><text x="482" y="396" font-size="12" font-weight="bold" fill="#653332">Refused: back to due list</text><text x="482" y="414" font-size="11" fill="#653332">Retained: never listed again</text><line x1="435" y1="475" x2="470" y2="475" stroke="#653332" stroke-width="2" stroke-dasharray="4 3"/><rect x="470" y="449" width="225" height="52" rx="6" fill="#ffffff" stroke="#653332"/><text x="482" y="470" font-size="12" font-weight="bold" fill="#653332">Failed item</text><text x="482" y="488" font-size="11" fill="#653332">Reason shown. Run step 7 again</text></svg></div>

| Step | Who | Screen | Manifest status |
| --- | --- | --- | --- |
| 1. Assign retention | Administrator | Assign retention | - |
| 2. Check what is due | Administrator | Due for disposal | - |
| 3. Create the manifest | Administrator A | Due for disposal | Draft |
| 4. Lock, download and send | Administrator A | Manifest | Submitted |
| 5. Decide | NARSSA | Outside the system | Submitted |
| 6. Record the reply | Administrator A | Manifest | Replied |
| 7. Dispose | Administrator B | Manifest | Closed when every approved item is done |
| 8. Look up the stub | Administrators | Disposed records | Closed |

## Step 1: Assign retention

1. Open **Assign retention**.
2. Paste the record's web address, or type its slug.
3. Choose the retention schedule and the date on which retention starts.
4. Tick **Also everything below this record** to cover all lower levels. This replaces any schedule those levels already have.
5. Choose **Assign**. The due date is the start date plus the active and dormant years of the schedule.

## Step 2: See what is due

Open **Due for disposal**. A record is listed when its due date has passed. These are left out:

- a record under a legal hold, or with a hold anywhere above or below it. Holds placed in Integrity and legal holds on donor agreements both count
- a record whose schedule is permanent
- a record on an open manifest, or one that was already disposed of
- a record NARSSA told you to retain

## Step 3: Create the manifest

1. Tick the records.
2. Give the manifest a title and choose **Destroy** or **Transfer**. The type must match the schedule, and schedules marked "review" can go on either.
3. Tick **Include everything below the selected records** if lower levels must go too. A record can only be disposed of once everything below it has been.
4. Choose **Create manifest**. It gets a number, for example DM-2026-0001.

While the manifest is a draft you can remove items or cancel it.

## Step 4: Submit to NARSSA

1. Check the list, then choose **Lock list and mark as submitted**. The list can no longer change, and a checksum of it is stored.
2. Download the PDF or CSV.
3. Send it to NARSSA yourself. The system does not send it.

## Step 5: NARSSA decides

NARSSA can approve every item, some items or none. It returns the list with a disposal authority number.

## Step 6: Record NARSSA's reply

1. Open the manifest.
2. Choose a decision for every item: **Approved**, **Refused** or **Retain permanently**. Give a reason for every item that was not approved.
3. Type the disposal authority number and its date.
4. Attach NARSSA's letter as a PDF, if you have it. It is kept in private storage.
5. Choose **Save reply**.

Refused items go back to the due list. Retained items are not listed again. If nothing was approved, the manifest closes.

## Step 7: Dispose of the approved items

A different administrator does this step.

1. Open the manifest and go to **Dispose of approved items**.
2. Choose the method, and name a witness if there was one. For a transfer, confirm that NARSSA has received and checked it.
3. Choose who sees the stub: **Staff only** or **Public**.
4. Type the manifest number and choose **Dispose of approved items**.

Legal holds are checked again for each item. An item that fails shows its reason and the others continue. Solve the cause and run the step again.

**This cannot be undone.** Copies stay in your backups until those expire, so your backup policy must allow for that. The audit trail is also kept, and older entries in it can repeat parts of the description.

### What is removed

- the files, their thumbnails and other copies, unless another record in this AtoM uses the same file
- extracted text, transcripts, annotations and earlier versions of the description
- the description, notes, dates, names, subjects, storage links and sector details
- the old entry in the search index

## Step 8: The stub

The record stays in its place in the hierarchy with only this information: reference, title, dates, disposal authority number and date, manifest number, method and date of disposal.

- **Staff only** (the default): the stub is a draft, so only staff and groups with "View draft" see it.
- **Public:** anyone can see it. The title becomes "Disposed record" and the web address changes, unless you tick **Public stubs keep the original title**. The reference number always shows. An embargo or security classification on the record still hides the stub until it is lifted.

Set the usual choice under **Settings** on the Manifests screen. **Disposed records** lists every stub.

## Shared storage

Some sites keep their files in a folder that another application also uses. Disposal must not delete files that system still needs, so it refuses them.

Under **Settings** on the Manifests screen, list each shared folder in **Shared storage paths**, one per line (for example the folder that your `uploads/r` points to). The list is empty until you fill it in.

- When you dispose of a manifest, any item with a file in one of those folders is refused. Nothing is deleted for it, the item shows the reason with the names of the files, and the refusal is written to the audit trail. The other items carry on.
- Before you start, the **Dispose of approved items** section lists the items that will be refused.
- **Files disposal would delete (CSV)** lists every file on the manifest, with its real location, checksum, size and whether it is on shared storage. Give it to whoever looks after the other application so they can deal with their side.
- To keep a refused record and close the manifest, enter a reason and choose **Withhold this item**. The record stays as it is.

If your files are outside this AtoM and the list is empty, disposal stays blocked until you either list the shared folders or confirm that no other system uses the files. Do not confirm this if another application reads the same folder.

### Handing off to the owner of the shared storage

Refusing is the default. If the person who looks after the shared storage is happy to check files and say yes or no, an administrator can switch to hand-off instead. Under **Settings** on the Manifests screen:

1. Set **Files on shared storage** to **Hand off to the shared-storage owner to confirm**.
2. Choose that person in **Shared-storage owner**. They need a user account on this site, but they do not have to be an administrator. Hand-off cannot be saved without an owner.
3. Choose **Save**.

When you dispose of a manifest, items with files on shared storage are no longer refused. Each one shows **awaiting_owner**, nothing is deleted for it, and the manifest stays open. The other items carry on as usual.

The site does not send the owner a message, so give them the address of their page: it is shown under the **Shared-storage owner** setting and on the manifest, and ends in `/narssa/handoff`. When the owner signs in and opens it, they see each waiting item with every file disposal would delete: its real location, its SHA-256 checksum read from the disk at that moment, and its size. For each item they choose one of two things.

- **Confirm: these files may be deleted.** The site keeps who confirmed, when, and the checksums they saw. If a file changed while the page was open, the confirmation is refused and the owner should look again.
- **Decline: keep the record**, with a reason. The item is withheld with that reason and the record stays as it is, exactly as if an administrator had withheld it.

Only the person named as owner can confirm or decline. Other administrators cannot do it for them.

After a confirmation, an administrator runs **Dispose of approved items** again (the usual rule still applies: not the person who submitted the manifest or recorded the reply). Just before anything is deleted, the site reads every file again. If a checksum differs, or a file has been added or has gone missing, the item is refused with "files changed after confirmation" and nothing is deleted for it. Running disposal again sends a fresh request to the owner.

You can still withhold an item that is waiting for the owner; the request is then closed. Every request, confirmation, decline and changed-files refusal is written to the audit trail, and the disposal certificate shows, for each handed-off record, who confirmed it and when.

## Transfer packages

On a submitted transfer manifest, choose **Build transfer package**. It holds the descriptions, files, checksums and a list, and the message gives its location on the server. A server administrator can also build one for chosen records:

```bash
php symfony narssa:transfer-package --io-ids=553,635 --user-id=1 --title="Transfer title"
```

The package stops with an error if a file is missing. Earlier versions left the files out, so build packages made before this release again before sending them.

## Destruction certificates

Once at least one item on a manifest has been disposed of, the manifest shows **Disposal certificate (PDF)**. It names the disposal authority number and date, the method, the witness, the fingerprints (SHA-256) of the submitted list and of NARSSA's letter, and each record destroyed or transferred with who disposed of it and when. Withheld and refused items are not on it. Print it, sign it with the witness, and file it with NARSSA's letter.

The Integrity screen also issues a destruction certificate for a single record that has been disposed of.

## If something goes wrong

| Message | What to do |
| --- | --- |
| A different administrator must dispose of the items | Ask another administrator to do step 7 |
| Files on shared storage, and no shared-storage owner is chosen | Choose the owner under Settings, then run step 7 again |
| Files changed after confirmation | Check with the owner why the files changed, then run step 7 again so they can confirm the current files |
| The files have changed since this page was opened (owner page) | Reload the page, check the files again, then confirm |
| The record is under a legal hold | Release the hold if that is right, then run step 7 again |
| Lower-level records have not been disposed of | Put them on a manifest first |
| A file could not be removed | Ask the server administrator to check the file's permissions, then run step 7 again |
| The item list has changed since it was submitted | Stop, and ask for support |
| The retention tables are missing | Ask the server administrator to run the retention migration |
