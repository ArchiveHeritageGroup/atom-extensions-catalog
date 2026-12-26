# Mandates

## A Guide for Archivists

Author: Dr Johan Pieterse

## What is it?

A mandate is the source of authority behind an organisation or an activity: an Act, a regulation, a policy or a delegation. In ISAAR(CPF) it is a free-text field on the authority record ("Mandates/sources of authority"), and in ISDF it is the "Legislation" field on a function. Free text cannot be followed: you cannot ask which bodies an Act set up, or which functions a policy governs.

The Mandates plugin (`ahgMandatePlugin`) makes each mandate a record of its own. One mandate can authorise several agents and govern several functions, and every link carries dates. The free text stays where it is; you can turn each mention in it into a link.

Mandates are exported in Records in Context as `rico:Mandate`, which `rico:authorizes` its agents.

## Where to find it

- **Manage > Mandates**, or `/mandate` - the list of mandates.
- On an authority record page, the **Mandates (linked)** panel.
- On a function page, the **Mandates** section.

## What a mandate records

| Field | Meaning |
| --- | --- |
| Title | The name of the mandate, for example "National Archives Act". Required. |
| Type | Legislation, regulation, policy or delegation. |
| Identifier or citation | For example "Act 43 of 1996". |
| Jurisdiction | Where the mandate applies. |
| In force from / to | The dates the mandate was in force. |
| Link to the public text | A web address where the text can be read. |
| Description | Any further notes. |

: Mandate fields

## How to use it

### Add a mandate

1. Go to **Manage > Mandates** and click **Add new**.
2. Enter the title and choose the type. Fill in the other fields you know. Dates may be written as `YYYY`, `YYYY-MM` or `YYYY-MM-DD`; the link must start with `http://` or `https://`.
3. Click **Save**.

### Link a mandate to an agent or a function

1. Open the mandate and click **Link to an agent or function**, or click **Link a mandate** on the authority record or function page.
2. If you did not start from the agent or function, type its slug or its exact authorised form of name.
3. Choose the mandate. To create a new one in the same step, leave the list on "Create a new mandate" and fill in the title, type, identifier and jurisdiction.
4. Enter the **From** and **To** dates of the link and, if useful, a note.
5. Click **Save link**.

The mandate page lists every agent it authorises and every function it governs, each with its dates. Each agent's page lists the mandate in its **Mandates (linked)** panel.

### Turn a mention in the ISAAR text into a link

1. Sign in as an editor and open the authority record.
2. In the **Mandates (linked)** panel, each part of the "Mandates/sources of authority" text is shown on its own line (the text is split at line breaks and semicolons).
3. Click **Make this a link** next to a mention. The link form opens with the mention filled in as the title of a new mandate; choose an existing mandate instead if it is already recorded.
4. Add dates and click **Save link**.

The ISAAR text itself is not changed. The link remembers the mention it came from, and that mention is no longer offered.

### Remove a link or delete a mandate

- On the mandate page, click **Remove link** next to an agent or function. The agent or function is not changed.
- An administrator can delete a mandate with **Delete**. Its links go with it; the ISAAR text on authority records is not touched.

### Import a list of mandates

1. Go to **Manage > Mandates** and click **Import**.
2. Either choose a **starter list** offered by an installed country module, or upload a CSV file.
3. Click **Import list** or **Upload and import**. The page reports how many mandates were added and how many were already present.

The CSV's first row names the columns: `title,type,identifier,jurisdiction,in_force_from,in_force_to,text_url,description`. Only `title` is required. A row whose title, identifier and jurisdiction are already recorded is skipped, so the same list can be imported again without creating duplicates.

The plugin itself ships no legislation, so that it suits any country. A country module can offer its own starter list; it appears on the import page when that module is enabled.

### RiC-O export

Click **RiC-O export** on the mandate page (`/mandate/<id>/ric`). The export contains the mandate as a `rico:Mandate` with its type, `rico:authorizes` for each agent with a dated mandate relation, and `rico:regulatesOrRegulated` for each function's activity.

## Who may use it

| Task | Who |
| --- | --- |
| View mandates, their links and the RiC-O export | Everyone |
| Add, edit, link, unlink, import | Editors and administrators |
| Delete a mandate | Administrators |

: Mandate permissions

## Known limits

- The agent or function field needs a slug or an exact name; there is no type-ahead yet. If two records share a name, use the slug.
- Splitting the ISAAR text into mentions works on line breaks and semicolons. A mention that runs across both needs to be linked by hand from the mandate page.
- The function's own ISDF "Legislation" text is not split into mentions; link mandates to functions from the function page.
