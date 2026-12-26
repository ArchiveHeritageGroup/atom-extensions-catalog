---
title: Contextual lenses
category: Search and discovery
---

# Contextual lenses

## User Guide (from release 4.0.0)

A search finds records by their words. A lens finds what is connected. You start from a body, a person, a place or a fonds, choose which relations to follow, in which direction and how far, and the lens keeps what it finds as one result. You can open that result as a graph or as a table. "Who did this council answer to, what did it control, and which records did it create?" is a lens. So is "everything inside this fonds, as it is arranged".

A lens changes nothing in the catalogue. It never adds a relation, edits a description or creates a record set.

Lenses follow the Contextual Lens of the OpenRiC CDKR framework (https://openric.org/cdkr/), and a lens definition can be exchanged with RelaRiC.

## Switching it on (from release 4.0.0)

Contextual lenses come in their own plugin, `ahgRicLensPlugin`, which ships as a **Preview** feature in release 4.0.0. A new installation leaves it off. An administrator switches it on for a site in plugin management, like any other plugin (see the AHG Settings guide, Plugin Management).

## Where to find it (from release 4.0.0)

Choose **Manage > Contextual lenses**, or go to `/ricLens`. The menu entry is shown to contributors, editors and administrators. The page lists the lenses you may open under **Lenses you may open**, with who each one is shared with, its revision, and whether it is yours. Visitors who are not signed in can open `/ricLens` too, and see only lenses offered to the public.

Only **editors and administrators** make, revise, share and delete lenses. Everyone else, contributors included, can open and run any lens that has been shared with them.

## Making a lens (from release 4.0.0)

Under **Make a lens**, choose a purpose. Three of them fill in the form for you:

- **An institution's governance.** Who a body answered to and controlled, what it succeeded, and the records it created or accumulated. Start from a corporate body. Two steps out.
- **The relations of a person or family.** Family, friends, associates and colleagues, and the records they created, accumulated or are the subject of. One step out.
- **An arrangement.** What a fonds, series or file holds, down to three levels, as it is arranged. Start from a unit of description.

The fourth, **Research question**, starts empty and leaves the starting points, relations, direction and depth to you. To start from one particular record, open `/ricLens/new?seed=` followed by its slug.

Give the lens a **Title** and, if you like, a **Purpose or research question**. Then work down the form.

1. **Where it starts.** One starting point per line: the address of a description, authority record, repository or place on this catalogue, or simply its slug. At most 100. **Find a starting point by name** searches for you and adds the address. You can only start from something you may read.
2. **Which relations it follows.** Each relation reads from its subject to its object: the file *was created by* the council. Under **Which way**, follow relations as each relation reads, the other way, or either way. Under **How many steps from the start**, choose from 0 (the starting points only) up to 3.
3. **Which relations count.** Choose the **Assertion kinds** and **Review statuses** that count. Everything on this catalogue is documented (a person described it, or an import brought it) and accepted. AtoM keeps no relations that only a model asserted, and none that are disputed, so a lens that counts only those follows nothing.
4. **What it selects.** Tick nothing to keep everything the lens reaches. Tick **People**, say, and only people are selected; whatever lies on the way to them is kept as *context*, and marked so. The types you can tick are units of description, record sets, records, record parts, agents, people, families, groups, corporate bodies, events, activities, places, subjects and documentary form types.
5. **Limits (optional).** Set lower limits than the catalogue's if you want them. The ceiling is 1,000 entities, 5,000 relations and 30 seconds. A visitor who is not signed in always gets at most 300 entities, 1,000 relations and 10 seconds.

Instead of the form you can open **Or paste a lens definition (JSON), for example one exported from RelaRiC** and paste a definition there (schema version 1). When that box is filled in, it is used instead of the form. Anything in it this catalogue does not know, such as an unknown field or relation, or a condition on time and place, is refused with a message that names it. Nothing is quietly ignored.

**Save and run** saves the lens and shows its result. **Save** saves it without running.

## Which relations a lens can follow (from release 4.0.0)

Each relation is a RiC-O 1.1 property, read from AtoM's own data:

| Relation | Comes from |
| --- | --- |
| is or was included in | the arrangement (a description's parent) |
| is or was held by | the repository of a description |
| was created by, was accumulated by | creation and accumulation events |
| results or resulted in, is or was performed by | every event, as an activity |
| has or had the subject | name, subject and place access points of a description |
| has the documentary form type | genre access points |
| is associated with the record resource | related material descriptions |
| has or had the subordinate, is or was the controller of, has the successor | hierarchical and temporal relations between authority records |
| has the child, has the descendant, has the sibling, has or had the spouse, has a family association with | family relations |
| knows, is associated with the agent, has or had a work relation with | associative relations |
| any of the above | typed RiC relations made with RiC cataloguing |

: Relations a lens can follow

AtoM data that has no RiC-O property is left out of every lens rather than guessed at. That covers the bare "hierarchical" and "temporal" relation categories, "is the owner of", function relations, donors, rights, accessions and physical storage.

## Who sees what (from release 4.0.0)

Every run uses the reader's own rights, through the same checks the record pages use: publication status, security classification, embargoes, donor restrictions, ICIP and ODRL restrictions, and AtoM's own permissions. A draft, embargoed, classified or otherwise restricted description is never followed, counted or named, and neither is anything that can only be reached through it. A limit is never used up by something you may not see.

An authority record in a lens is always a real authority record. Donors, rights holders and user accounts are kept in AtoM's actor tables too, but a lens never follows or shows them, whoever runs it.

Sharing a lens shares its title and its rules, never a record. Two people can run the same lens and rightly get different results, and no page tells either of them that something was left out. Starting points you may not read are left off the lens's page.

## Sharing, revising and deleting (from release 4.0.0)

A new lens is seen only by you. On its page, an editor or administrator finds **Sharing**, where **Who may open it** offers **Only you**, **Everyone signed in** or **The public**. Choose one and press **Change**.

Once a lens is shared, any editor or administrator can revise it, share it differently or delete it, so it does not depend on one person's account. The buttons **Revise** and **Download the definition** appear only for people who may revise the lens. The definition names its starting points, which is why it is not offered to everyone who can run the lens.

Saving a change makes a new revision. Earlier revisions are kept and can be downloaded from the list under **Revisions**, and earlier runs still name the revision they ran. If someone else revised the lens while you had it open, your change is refused and you are asked to open it again, so nobody's work is overwritten.

**Delete the lens, its revisions, runs and results** removes exactly that. Nothing in the catalogue is touched.

## Reading the result (from release 4.0.0)

The same result shows as a **Graph**, a **Table of entities** and a **Table of relations**. Switching between them does not run the lens again.

- **Complete within what you may read** means nothing you may read was cut off. It does not mean the archive holds nothing more.
- **Partial** means a limit was reached, and the page says which one: the number of entities, the number of relations or the time allowed. Take fewer steps, follow fewer relations, or start from something narrower.
- In the graph, the starting points sit in the middle and each further step is a ring further out. Squares are units of description, circles agents, diamonds places and hexagons activities. Filled shapes are selected; pale shapes with a dashed edge are context. Each shape links to its page. The graph draws the 150 entities nearest the start, while the tables list them all.
- The tables work with a keyboard and a screen reader. The relations table has a **Rests on** column that names the AtoM relation, event or access point each relation was read from.

## Running it again (from release 4.0.0)

Each run is kept under **Runs you may open**. Your own runs are yours, and nobody else can open them. When a visitor runs a public lens, the run belongs to the public: it is shown again for five minutes rather than run afresh, and only the last 20 are kept.

A kept result holds identifiers, not titles. Each time it is opened, everything in it is checked again against your rights and against the catalogue as it is now. If anything in it was withdrawn, embargoed, unpublished or changed since, the page says the catalogue has changed and shows none of it. Use **Run the lens again**.

**About this result** gives the result's identifier and a SHA-256 checksum, and **Download the manifest (JSON)** saves the manifest. The checksum shows the kept manifest is intact. It does not show what the catalogue held when the lens ran, and a lens cannot be replayed against the catalogue as it was.

## For administrators (from release 4.0.0)

The plugin is `ahgRicLensPlugin`. It adds four tables of its own (`ric_lens`, `ric_lens_revision`, `ric_lens_execution`, `ric_lens_result`) from `database/install.sql`, and writes to no other table. It needs atom-framework 2.19 or later. The offline check `php ahgRicLensPlugin/testing/lens-check.php` runs without a database or Symfony.
