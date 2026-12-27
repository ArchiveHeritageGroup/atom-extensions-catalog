# ISDF Function Management

## A Guide for Archivists

## What is it?

The ISDF Function Manage plugin (`ahgFunctionManagePlugin`) provides fast browse, view, create, edit, and delete screens for **functions** described to **ISDF - the International Standard for Describing Functions**. Functions record the activities, processes, and responsibilities of the organisations (and people) that create records, providing important context alongside archival descriptions and authority records.

The plugin replaces the legacy function screens with a Laravel Query Builder implementation for better performance, and adds no new database tables - it reads and writes the standard AtoM function tables.

## Key features

- **Browse functions** (`/function/browse`) with:
  - Sorting by **Name**, **Date modified**, or **Identifier**.
  - Inline search (the global search box redirects into the function browse as a sub-query).
  - Paged results honouring the site-wide hits-per-page setting.
  - An **Add** button shown only to users who may create records.
- **View** a single function record (`/function/<slug>`).
- **Create / edit** a function (`/function/add`, `/function/<slug>/edit`) using an ISDF-structured form.
- **Delete** a function (`/function/<slug>/delete`).
- ISDF form areas include:
  - **Identity area** - Type, authorized form of name, parallel form(s) of name, other form(s) of name, classification.
  - **Context area** - Dates, description, history, legislation.
  - **Control area** - Description identifier, institution identifier, rules and/or conventions used, status, level of detail, dates of creation/revision/deletion, sources, source standard, maintenance notes.
  - **Relationships area** (from v3.121.357) - related functions, related authority records and related resources, as in base AtoM's ISDF form.

## How to use it

1. **Browse functions.** Go to `/function/browse`. Use the sort control to order by name, date modified, or identifier, and page through results.
2. **Search.** Type in the search box to filter functions by name.
3. **View a function.** Click a result to open the function's view page (`/function/<slug>`), which shows its ISDF details.
4. **Create a function.** Click **Add** (or go to `/function/add`). Complete the Identity, Context, and Control areas, then **Create**. Type and authorized form of name are the key identity fields.
5. **Edit a function.** From the view page choose **Edit**, or go to `/function/<slug>/edit`. Make changes and **Save**.
6. **Manage relationships.** Open an existing function's edit page (`/function/<slug>/edit`). Below the main form, the **Relationships area** lists its related functions, related authority records and related resources, each with its own **Save** and **Delete**, and an **Add** form for each type:
   - **Target** - the other function, authority record or description, entered by its slug or its exact name or title.
   - **Category of relationship** - for related functions only (hierarchical, temporal or associative, from the ISDF list).
   - **Description**, **Date** (free text, such as "c. 1990"), **Start** and **End** (YYYY, YYYY-MM or YYYY-MM-DD). When Date is filled in, it is shown instead of the start and end dates.

   Each relationship saves on its own button. The area appears once the function has been created, and only to editors and administrators. The relationships also show on the function's view page and on the related authority record or description.
7. **Delete a function.** Open the function and choose **Delete** (`/function/<slug>/delete`), then confirm.

Creating, editing, and deleting are restricted to authenticated **Administrator** and **Editor** users; the **Add** button is hidden for everyone else.

## Agents, records, file plan and mandates (4.0)

A function is one entity. The same ISDF function record serves as the function in your file plan, as the ISDF description and as the activity type in a Records in Context (RiC-O) export, so you describe it once.

The function page (`/function/<slug>`) now shows:

- **Related authority records** - the agents that perform the function, with the dates of each link and the nature of the relationship.
- **Records** - descriptions related to the function, and records declared under any file plan class linked to it. Visitors see only the records they are allowed to open.
- **File plan and retention** - each file plan class linked to the function, shown as its path in the file plan, with the retention rule (retention period, disposal action, disposal class and matching retention schedule). The retention rule is shown to signed-in users only. This needs the Records Management plugin.
- **Mandates** - the mandates (Acts, regulations, policies, delegations) that govern the function. This needs the Mandates plugin; see the Mandates guide.

### Link an agent to a function

1. Sign in as an editor or administrator and open the function page.
2. In the **Relationships area**, fill in **Link an agent**: the authority record's slug or its exact authorised form of name.
3. Optionally enter **From** and **To** dates (`YYYY`, `YYYY-MM` or `YYYY-MM-DD`) and the **Nature of relationship**.
4. Click **Link agent**. The agent appears in the list with its dates, and the function appears on the agent's authority record page under **Functions performed**.

To remove a link, click **Remove link to ...** under the form. The agent and the function themselves are not changed.

Links made here and links made in AtoM's own ISDF form are the same links, so either place shows them.

### Link a mandate to a function

With the Mandates plugin enabled, editors see **Link a mandate** in the function's **Mandates** section. It opens the mandate link form with the function already chosen.

### RiC-O export

Click **RiC-O export** at the foot of the function page (`/function/<slug>/ric`). The export describes the function as a `rico:ActivityType` and the activity of that type as a `rico:Activity`, performed by its agents (with dated performance relations), documented by its records and regulated by its mandates. Records you may not see are left out.

### Known limits

- The agent field needs a slug or an exact name; there is no type-ahead yet. If two authority records share a name, use the slug.
- A record declared under a file plan class shows the function of that class. If the class has no function of its own, it takes the function of the nearest class above it that has one.

## Tips & FAQ

- **What's a "function" for?** Functions describe the activities and mandates behind record creation. Linking descriptions and authority records to functions captures *why* records exist, which strengthens provenance and context.
- **Parallel vs. other forms of name.** Use parallel forms for the same name in another language, and other forms for variants/abbreviations - enter one per line where the form invites it.
- **Sort default.** The default sort follows your site's browser-sort setting (typically most-recently-updated first).
- **No dedicated settings.** This plugin has no admin settings of its own; browse behaviour follows the site-wide AtoM settings.
