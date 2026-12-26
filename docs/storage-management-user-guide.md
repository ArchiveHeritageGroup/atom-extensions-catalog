# Storage Management User Guide

## A Guide for Archivists

---

## What is it?

The AHG Storage Manage plugin (`ahgStorageManagePlugin`) provides a fast, high-performance way to browse, search and manage **physical storage locations** (physical objects) in AtoM with the AHG Extensions, built on the Laravel Query Builder. It also adds an optional **Strongroom** feature for tracking storage spaces, their capacity, and which physical objects are assigned to them.

It works alongside the standard AtoM physical-storage screens, replacing the browse, autocomplete, box-list and holdings-report-export behaviour with a faster implementation.

## Key features

- **Physical storage browse** with inline text search across name, location and type.
- **Sorting** by name or location, ascending or descending (`nameUp`, `nameDown`, `locationUp`, `locationDown`).
- **Autocomplete** for picking physical objects by name; from release 4.0.0 each suggestion shows the full label (type, name and location).
- **Box list** view showing the descriptions linked to a physical object.
- **Holdings report export** - a background job producing a CSV report.
- **Strongroom space allocation** - create strongrooms, record their capacity (linear meters, shelves, boxes or cubic meters), assign physical objects, and see used vs. remaining capacity.
- **Storage locations** - a hierarchy of places (building, floor, room, aisle, bay, rack, shelf, container, storage unit), so a shelf sits inside a room inside a building rather than in a single free-text field.
- **Movement log** - an append-only record of every move: what moved, where from, where to, when, by whom and why.
- **Bulk relocation** - move many objects to a new location in one action, recorded as one batch.

## How to use it

**Browse physical storage** - go to `/physicalobject/browse`. Type in the search box to filter by name, location or type, and use the sort controls to reorder. A global search (`?query=...`) is automatically applied as a sub-search.

**View boxes / linked descriptions** - `/physicalobject/boxList` lists the information objects (descriptions) attached to a physical object.

**Add / edit a physical object** - use the standard physical-object edit form. You can set the **name**, **location** and **type**. If strongrooms are installed, the edit form also lets you assign the object to a strongroom (with a size used) or unassign it.

**Delete a physical object** - the delete screen shows any linked descriptions before you confirm.

**Export a holdings report** - go to `/physicalobject/holdingsReportExport`. Choose what to include (empty locations, descriptions, accessions). Submitting starts a background job; a notice links you to the **Jobs management** page where you can download the result once complete.

### Strongrooms

- **Browse strongrooms:** `/strongroom/browse` - lists rooms with occupant count and used capacity; search with `?q=`.
- **View a strongroom:** `/strongroom/<slug>` - shows used units, remaining capacity and the list of occupant physical objects.
- **Add a strongroom:** `/strongroom/add` - enter name (required), location description, capacity value, capacity unit and notes.
- **Edit:** `/strongroom/<slug>/edit` - the slug stays fixed even if you rename the room.
- **Assign an object:** `/strongroom/<slug>/assign` - enter the physical object's slug and the size it uses. If this exceeds capacity, the save still succeeds but you get an over-capacity warning.
- **Unassign:** posted from the occupant list on the strongroom page.

The strongroom list shows 25 rooms to a page.

## Container picker shows the full label (from release 4.0.0)

When you link a description to a container (on a description, choose **Link physical storage**, then type in the box under **Add container links (duplicate links will be ignored)**), the suggestions list now shows each container's full label: its type, its name and its location, in the form "Type: Name - Location". For example:

> Box: Box 12 - Strongroom 2, shelf 4

Before, the list showed the name alone, so two boxes called "Box 12" in different strongrooms looked the same. A container with no type or no location simply leaves that part out.

The box label report (**Reports > Box label** on a description) is still produced by base AtoM's own report job, so it does not yet show the physical object type and location columns that AtoM 2.11 adds there.

## Storage locations

**Browse** - Manage > Storage Locations, or `/storageLocation/browse`. The sidebar shows the hierarchy; the list can be filtered by text or by type.

**Add a location** - Add new. A location needs a **name** and a **type**. Choosing a **parent** puts it inside another location: pick the room to create a shelf in it. Leave the parent empty for a top-level location such as a building.

**Add many locations at once** - see *Load locations from a CSV file* below.

**Move a location** - edit it and change its parent. Everything underneath moves with it, and the move is written to the movement log. Clearing the parent moves it back to the top level.

**Delete a location** - only possible when it is empty. A location is refused if it has child locations, still holds objects, or appears in the movement log. The history outlives the shelf, deliberately: deleting a location must not erase the record of what passed through it.

On a large site the hierarchy in the sidebar shows the top of the tree. A link such as "46 more" opens the full list, page by page.

## Load locations from a CSV file

Administrators can load a whole building in one go.

1. Go to **Manage > Storage Locations** and click **Import CSV**.
2. Click **Download a sample CSV file** to see the layout, and fill in your own.
3. Choose your file. Leave **Only check the file, save nothing** ticked and click **Continue**.
4. If a row is wrong, you see its row number and what to correct. Nothing is saved while the file has a fault.
5. When the file is correct, choose it again, untick the box and click **Continue**.

| Column | What to enter |
| --- | --- |
| `name` | Required. The name of the location. |
| `locationType` | Required. Building, floor, room, aisle, bay, rack, shelf, container or storage unit, or a type your archive added in the Dropdown Manager. |
| `legacyId` | Your own number for the row, used once in the file. |
| `parentId` | The `legacyId` of the location this one is in. Leave it empty for a building or other top level location. |
| `parentName` | Instead of `parentId`: the name of the location this one is in, from the file or already in the system. The name must occur only once. |
| `capacityValue`, `capacityUnit` | How much it holds, for example 40 and boxes. Units: linear meters, shelves, boxes, cubic meters, items. |
| `description`, `notes` | Free text. |

: Columns of the storage location file

- Save the file as **CSV UTF-8**. Commas and semicolons both work.
- The rows can be in any order.
- A location that is already there, with the same name and type in the same place, is left as it is. So you can add rows to your file and load it again.
- The page takes up to 3,000 rows. For a larger file, ask your system administrator to run this on the server. Without `--apply` it only checks the file:

```bash
php atom-framework/bin/atom storage:import-locations locations.csv
php atom-framework/bin/atom storage:import-locations locations.csv --apply
```

**Export CSV**, on the same page, downloads every location in the same columns, for a backup or to move them to another system. Staff who can browse storage locations can use it. The same file can be loaded in Heratio, except for the units shelves and cubic meters, which Heratio does not have.

## Moving things, and the record of it

Open a location to see **Objects in this location**. Administrators get a checkbox beside each one, a destination list, and a box for the reason.

**To move objects:** tick them, choose the destination, type why, and press Move. Choosing **Out of storage** records that they left storage altogether, which is what you want for material sent for conservation or returned to a depositor.

Everything selected moves as one batch, so a relocation cannot half happen. Objects already in the destination are skipped rather than recorded as moves that did not take place.

**Recent movements** below the list shows the last twenty moves in or out of this location: when, what, from, to, who did it and why.

The log is append-only. A move entered wrongly is corrected by making another move, never by editing history - a record that can be quietly rewritten proves nothing about where the holdings have been. Each entry also keeps a snapshot of the names involved, so it still reads sensibly after a location is renamed or a staff account is deleted.

## Administration / settings

- **Permissions:** Strongroom *browse* and *show* are public; *create, edit, delete, assign* and *unassign* require the **administrator** credential.
- **Storage locations:** browse, view, CSV export and the JSON endpoints are for signed-in staff (translator, contributor, editor or administrator); *create, edit, delete*, *move objects* and *CSV import* require the **administrator** credential.
- **Capacity units** are fixed to: Linear meters, Shelves, Boxes, Cubic meters and, for storage locations, Items.
- A strongroom **cannot be deleted while it still has occupants** - move or unassign them first.

## Tips & FAQ

- **Why can't I delete a strongroom?** It still has assigned physical objects; unassign them first.
- **The export looks empty.** Make sure you ticked at least one option (empty/descriptions/accessions) - otherwise the export is rejected with a prompt.
- **Capacity warnings** never block a save; they just alert you that the room is over capacity.
- **Why can't I delete a storage location?** It has children, still holds objects, or appears in the movement log. Move the contents out first; a location that has history cannot be deleted at all.
- **Can I correct a move I recorded wrongly?** Record the correct move. The log never changes what it already says.
- **Slugs** are how you reference objects when assigning - copy the slug from the physical object's page.

## Gallery features (December 2026)

Manage > Scan to find or move, or the button on Gallery Browse and Storage browse (editors and administrators): type or scan an object number, an item barcode or a container barcode, then press Enter. Each matching record shows its current container, where that container is stored, its shelf, row and position, and when its location was last confirmed. Confirm location records a dated check in the audit trail. Move to puts the item in another container: choose it from the list or scan its barcode, adjust shelf, row and position if needed, and select Move. The change shows on the record's edit form and in the audit trail.

Labels: the barcode source on the label page and in label templates can be the item barcode recorded with the physical location.

On the scan page, Move to accepts a scanned container barcode, and messages show quotes as typed. In physical storage add and edit, the Type list indents child types with spaces.
