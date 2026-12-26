# Accession Management

## A Guide for Archivists and Administrators

---

## What is it?

The AHG Accession Manage plugin provides first-class accession management for AtoM with the AHG Extensions. On top of the standard AtoM accession record it adds an **intake queue with a status workflow**, **configurable intake checklists**, a **chain-of-custody timeline**, **file attachments**, a **formal appraisal workflow** with weighted scoring, **heritage asset valuation history** (aligned with GRAP 103 / IPSAS 45), **physical container and item tracking** with barcode support, and **PREMIS-aligned rights management** with inheritance to child information objects. Access to all screens requires you to be logged in; most editing actions additionally require the `editor` credential or administrator rights.

## Key features

- **Accession browse** with sort by date modified, accession number, title, or acquisition date, plus keyword search and relevance ranking.
- **Dashboard** summarising accession statistics, intake queue stats, and a valuation report.
- **Intake queue** with the status workflow: draft → submitted → under_review → accepted / rejected / returned. Filter by status, priority, assignee, or search term; assign records to staff.
- **Intake checklists** (with reusable templates), **timeline** audit trail, and **attachments** (deed of gift, photos, correspondence).
- **Appraisal** records with type, monetary value, significance, recommendation, and weighted criteria scoring from templates.
- **Valuation history** per accession plus a portfolio-wide valuation report.
- **Containers** (box, folder, envelope, crate, tube, flat file, digital media, other) with condition status, barcode, and contained items that can be linked to information objects.
- **Rights** with PREMIS-style basis, restriction type, grant acts, and optional inheritance to child records.

## How to use it

Single-record screens use the numeric accession ID; browse/admin screens use fixed paths.

- **Browse accessions:** `/accession/browse`
- **View / edit / delete a record:** `/accession/:slug`, `/accession/:slug/edit`, `/accession/:slug/delete`
- **Add an accession:** `/accession/add`
- **Dashboard:** `/admin/accessions/dashboard`
- **Intake queue:** `/admin/accessions/queue`
- **Intake detail:** `/admin/accessions/:id/intake`
- **Workflow actions (POST):** `/admin/accessions/:id/submit`, `/review`, `/accept`, `/reject`, `/return`
- **Checklist / timeline / attachments:** `/admin/accessions/:id/checklist`, `/timeline`, `/attachments`
- **Appraisal:** `/admin/accessions/:id/appraisal` (save at `/appraisal/save`)
- **Valuation:** `/admin/accessions/:id/valuation` (add at `/valuation/add`)
- **Containers / rights:** `/admin/accessions/:id/containers`, `/admin/accessions/:id/rights`
- **Offers and material not kept (4.0.0):** `/admin/accessions/offers`, report at `/admin/accessions/offers/report`

From a record you can also **create a linked information object** and view the **related donor**'s primary contact. From release 4.0.0 the new description is then offered the accession's provenance for review (see below).

## Export CSV from the browse page (from release 4.0.0)

The accession browse page (`/accession/browse`) has an **Export CSV** button for editors and administrators. It exports every accession the browse is showing, across all pages, not just the page on screen:

- the words in the search box,
- the repository, if the browse is limited to one,
- any facets you have selected (acquisition type, resource type, processing status, processing priority, donor or creator).

With nothing searched or selected, it exports all accessions, as base AtoM does. An accession that is hidden from you, for example another tenant's on a multi-tenant site, is never included.

To export:

1. Browse to `/accession/browse` and search or narrow the list until it shows the accessions you want.
2. Press **Export CSV**.
3. A message says the export package is being built, with a link to the job management page. The file is built by a background job, and the job management page shows its progress and a download link when it is done.

If no accessions match, nothing is exported and the page says so. If more than 60,000 accessions match, the export is refused with a request to narrow the search or filters; split the export into smaller selections, for example by repository or processing status.

The file is the same CSV that base AtoM's accession export produces.

## Carry the accession's provenance into the description (from release 4.0.0)

An accession already says where the material came from and who held it before. When a description is created from an accession, or linked to one, the description is offered two proposals built from the accession:

| Description field (ISAD(G)) | Proposed from the accession (CAAIS) |
|---|---|
| 3.2.3 Archival history | 2.2 Custodial history |
| 3.2.4 Immediate source of acquisition or transfer | 2.1 Source of material (the donors) and 1.5 Acquisition method, with the accession date and number |

: Where the proposals come from

Nothing is written into the description until you decide. You accept, edit or decline each proposal on its own, and every decision is kept with your name and the time.

Who can do it: editors and administrators who may edit the description. Other users do not see the panel or the review page.

### Review the proposals

1. Open the description. A **Provenance from accessions** panel shows each field with its state: **Proposal - not yet reviewed**, **Reviewed**, or **Accession changed - may be out of date**. The panel only appears when a linked accession has something to propose.
2. Press **Review provenance proposals**. The review page is at `/admin/accessions/provenance/<description slug>`. It lists the linked accessions and, for each field, what the description holds now and the proposal in an edit box.
3. For each field, choose one:
    - **Accept** to write the proposal as it stands. If you change the text in the box first, your version is written and the decision is recorded as edited.
    - **Decline** to leave the field empty. The decline is recorded.
4. The **Decisions** table at the foot of the page lists every decision on this description: when, which field, the decision, who made it and the text written.

AtoM itself copies the accession's custodial history into Archival history when it creates a description from an accession. The review page says so when the field still holds that copy word for word. It counts as unreviewed until you decide, and declining empties the field. A field holding text you wrote yourself is never emptied by a decline.

### When the accession changes later

If someone edits the accession after you reviewed a field, so that the proposal would now read differently, the description is marked **Accession changed - may be out of date**. The description text is not touched. Open the review page, compare the new proposal with what the description holds, and decide again if needed.

### Several accessions

A description linked to more than one accession is offered all of them: one paragraph of custodial history per accession, each starting with its accession number, and one line per accession for the source of acquisition.

### Known limits

- Donors marked confidential in the accession's CAAIS source section are left out of the proposal. The review page says how many were left out.
- The proposal wording ("Gift from ..., 2026-03-01. Accession 2026.001.") is in English, whatever language the description is in. Edit it before accepting if needed.
- Linking an existing description to an accession is done with AtoM's own screens; this feature then offers the proposals on the description page.

## Offers and material not kept (from release 4.0.0)

Not everything that is offered to the archive is taken in. A donor rings, writes or arrives with material, and the archive accepts it, accepts part of it, declines it, refers it to another repository, or the donor withdraws it. Each of those decisions is a record in its own right, and this screen keeps it, whether or not an accession ever follows.

The same record keeps **appraisal-out decisions**: material inside an accession you did accept that, after appraisal, was not kept.

**Where to find it:** **Manage > Accession offers**, or `/admin/accessions/offers`. Contributors, editors and administrators can view offers and the report. Only editors and administrators can record or change them.

### Record an offer

1. Go to **Manage > Accession offers** and press **Record an offer**.
2. Under **Donor or offeror**, start typing. Existing donors are suggested; choose one to link the offer to that donor. Anyone else can be typed in by name.
3. Give the **Offer date**, describe **What was offered**, and add the **Extent** and the **Dates of the material** if you know them.
4. Leave the **Outcome** as **Pending** while the offer is being considered, and press **Save**. The offer gets a reference such as OFF-12.

### Record the decision

1. Open the offer and press **Edit**.
2. Choose the **Outcome**: Accepted, Accepted in part, Declined, Referred to another repository, or Withdrawn by the donor.
3. Fill in the **Decision-maker** (a person or a body such as the acquisitions committee; your user name is filled in to start with) and the **Decision date** (today if left empty).
4. For **Declined** and **Referred**, choose a **Reason**. The record is not saved without one. If the reason is **Other**, explain it in the **Reason note**. For a referral, also name the repository under **Referred to**.
5. Optionally record the **Appraisal criteria template** you used and a note of the **Appraisal criteria used**.
6. Press **Save**.

### Turn an accepted offer into an accession

When an offer is **Accepted** or **Accepted in part**, its page shows **Create accession from this offer**. Press it and an accession is created with the description, extent, source of acquisition and appraisal note copied from the offer, and with the donor linked if the offer was linked to one. You are taken to the new accession's edit form to give it an accession number and finish the details.

The offer and the accession stay linked: the offer page shows **Became accession** with a link, and the accession's timeline has an entry "Created from offer". From the accession's intake page (**Quick links > Offer and material not kept**) you can get back to the offer.

### Record material not kept from an accession

1. Open the accession's intake page (`/admin/accessions/:id/intake`) and choose **Quick links > Offer and material not kept**.
2. Press **Record material not kept from this accession**.
3. Describe the material, its extent and dates, and choose what happened to it: **Declined** (not kept), **Referred to another repository**, or **Withdrawn by the donor**.
4. The same rules apply as for offers: a decision-maker always, and a reason for declined and referred material.

These records get a reference such as AOUT-7.

### Find offers

The list at **Manage > Accession offers** can be searched by **Donor or offeror** (part of a name is enough), by a **Date from** and **Date to** range, by **Outcome** and by **Type** (offers, or material not kept). The date range finds a record if either its offer date or its decision date falls inside it. Each row shows the reason and who decided.

### The outcome report

Press **Outcome report** on the list, or go to `/admin/accessions/offers/report`. Choose a period and, if you want, offers only or material not kept only. The report counts records by outcome and reason; each count links to the matching records. Records are dated by their decision date, or by the offer date while still pending. Press **CSV** to download the same figures.

### Retention

If your site has retention schedules from its disposal authority loaded (the same schedules used for disposal of other records), the offer form shows a **Retention schedule** choice. Choose the schedule your disposal authority sets for acquisition decisions; the offer page then shows the **Disposal due** date, worked out from the decision date and the schedule's periods. To see which offers fall due, open **Manage > Accession offers**, enter a date under **Disposal due by** and choose **Search**; the list shows each record's disposal due date.

### RiC-O

Each offer page has a **RiC-O (JSON-LD)** link. It describes the appraisal as a RiC-O activity with its outcome, reason, decision-maker and date, and the accession it led to if there is one. It is there even when nothing was acquired.

### Known limits

- Offers that fall due are found with the **Disposal due by** filter on the offers list. They do not appear in the NARSSA disposal manifests, which cover archival descriptions only.
- An offer can only become a new accession. Linking an offer to an accession that already exists is not offered.
- Reasons are a fixed list.

## Administration / settings

- **Configuration:** `/admin/accessions/config` — saves intake settings and lists checklist and appraisal templates (editor only).
- **Numbering:** `/admin/accessions/numbering` — per-repository numbering sequences with a default mask (e.g. `{YEAR}-{SEQ:5}`).
- **Appraisal templates:** `/admin/accessions/appraisal-templates` — create/delete weighted-criteria templates.
- **Valuation report:** `/admin/accessions/valuation-report` — portfolio totals plus the 50 most recent valuations.
- **CLI tasks:** `accession:intake` and `accession:report`.

## Tips & FAQ

- **CSV export** of accessions runs as a background job; track progress and download from the Jobs page. From release 4.0.0 the export on the browse page holds only what the browse is showing (see above).
- **An accession won't submit?** Check its current status and that the intake checklist is complete.
- **Barcode lookup** is available for containers via the barcode API endpoint.
- **Rights inheritance** copies a rights record to child information objects only when you trigger the inherit action.
