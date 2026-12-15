# Site Records

## Recording archaeological, heritage and rock art sites

## What is it?

A site record holds what a fieldworker writes down at a site: its number, when it was visited, where it is, what is there and what state it is in. Each site record hangs off an authority record, so the site keeps one identity in the catalogue and the holdings described against it stay linked to it.

Where a site is matters more than anything else in the record. A precise position is what makes looting and vandalism possible, so the plugin restricts it rather than hiding it from everyone. Staff who need the position see it. Everyone else sees, at most, a deliberately coarse area, and by default nothing at all beyond a note that the location is restricted.

## Who can do what

Nothing about site records is public.

| Action | Who |
| --- | --- |
| Browse and view site records | Contributors, editors and administrators |
| Add and edit site records | Editors and administrators |
| Delete a site record | Administrators only |
| See a sensitive site's exact position | Editors, administrators, and people approved by name |

: Site record permissions

A researcher account is signed in, but it is not staff, and it does not see exact positions unless an administrator has approved that person (see *Approving someone* below). That is deliberate. Contributors can open a site record, but they see its position the way the public would.

## Adding a site record

Open the authority record for the site and choose **Add site record** in the *Site record* panel. Only one thing is needed to save: the record has to belong to an authority record, which it does when you start from there.

The form has five parts.

**Identification.** Site number, date visited and the photograph numbers taken on the visit.

**Locality.** Latitude and longitude in decimal degrees, the coordinate datum, altitude in metres, the map sheet, and *Locality as originally recorded*. That last field keeps the source's wording verbatim (map sheet strings, site codes, the original notation), so nothing is lost when a position is converted.

**Setting.** Region, aspect and the site's dimensions (height, width, depth in metres).

**Attributes.** Ticked lists for tradition, site type, damage, surface contents, excavation potential, mineral and rock contents, deposit depth and deposit contents. Each list has a note field for anything the ticks do not capture.

**Field recorders.** Everyone who recorded the site, each with a role. Then a free-text site description, a contact name and email, and notes.

## The sensitivity tick

Under the locality fields is *Locality is sensitive - generalise it for readers without clearance*. It is ticked on every new record, and a record that has never had it set is treated as sensitive. Protection is the starting point; exposing a position is a decision someone has to make.

Clear the tick only for a site whose position is already public knowledge, such as a declared monument or a site whose excavation report has been published. An unticked site shows its exact position to anyone who can see the record.

## What other people see

For a sensitive site, readers without clearance see one of two things, depending on how the instance is configured:

- **No location** (the default): a note that the location of the site is restricted to protect it. The page still shows that the site has coordinates, so nobody mistakes a restricted record for an incomplete one.
- **An approximate area** of about 10, 25 or 50 km, with a note that the position is deliberately imprecise.

The coarse area is produced by rounding, not by shifting the point, so looking at the same site many times cannot be averaged back to where it really is. The raw text fields (the map sheet and the locality as originally recorded) are never shown to a reader without clearance, whichever option is set.

The same rule applies everywhere a position can appear: the site record page, the panel on the authority record, the site record browse list, maps, reports and exports. In lists, a restricted position carries a *restricted* badge and a coarsened one an *approximate* badge.

## Showing codes instead of site names

Some institutions may not publish site names at all. An administrator can hide them: go to **AHG Plugins (the cubes icon in the top bar) > More > Site name settings**, tick **Show site codes instead of site names** and save. It is off by default, and unticking it shows the names again. While it is ticked, only editors, administrators and people you approve by name see site names. Everyone else, including registered researchers and contributors, sees the site code, which is the *identifier* on the site's authority record.

- The code replaces the name on every page: descriptions, authority records, places, filters, search results, suggestions and feeds.
- Exports are closed to these readers, including the clipboard export, because an export file would hold the names. They see a message that says so.
- The web address of a site and of its place changes as well, for example to `/site-abc-xyz1`. The old address, which contained the name, answers "Page not found" for anyone who may not see names.
- A site without a code, or a name that several sites share, is shown as **Site name withheld**. The settings page lists the sites without a code. Give the authority record an identifier to show a code instead.
- Names that may stay public, such as a town that happens to have a site record, go in the box **Names that stay visible to everyone** on the same page, one on each line.
- Searching for a protected name finds nothing for these readers, unless you allow it (see below). Ordinary words such as *eland* or *shelter* still work. Someone who guesses an ordinary word that is also part of a site name can still find that site's records, but sees only the code.
- A contributor who opens a form that contains a site name is told that only editors and administrators can edit it. Otherwise saving would replace the name with the code.
- Nothing already in the database changes. Switch the setting off and everything is as it was.

**Letting people search by a name they already know.** Tick **Let people search by a site name they already know**. Someone who types the name then finds the records, which still show only the code. The name must be typed in whole words, and the search box does not suggest names. Anyone can then find out which code belongs to a name they type, so decide this with care.

**Hiding locations.** Tick **Show only the places listed here**. Districts, towns, farms and every place you add later are then hidden, in lists, filters, records and text. In the text of a description they become **Location withheld**. Searching for a hidden place finds nothing.

- The list **Places that stay visible** starts with the two top levels of your places, which are usually countries and provinces. Check it before you tick the box: remove what is too precise, and add what may be shown. One place on each line.
- The history of an institution or a collector may still mention a place, for example where someone was born.
- A place name that is also the name of a person or an ordinary word is hidden in lists, filters and fields, but stays in running text.

**Hiding the directions.** If your authority records keep directions or map references in the field *Internal structures/genealogy*, tick **Hide the directions to a site**. The field then shows "Withheld", it is left out of the XML download, and the authority search no longer looks inside it: for these readers it searches names and codes only. This covers that one field. Directions typed into another field, such as *History*, stay visible, so move them.

**Approving someone.** Under **People approved to see site names and locations**, enter the email address of the person's account, one on each line, and save. They see names, locations, directions and exact positions, and can export. They cannot edit anything because of this. Remove the line to end the access. If no account has that address, the page says so after saving.

**Adding a new site.** Do it in this order, in the browser:

1. Add an authority record. Enter the site name, choose the entity type **Site**, and enter the site code under *Identifiers for corporate bodies*. Save. The name is hidden from that moment.
2. Then add the place with exactly the same name, and link your records to it.

A place whose name is not on any site's authority record is an ordinary place, and everyone sees its name, unless you show only listed places. That is why the authority record comes first.

Files are not covered: a PDF, a finding aid, a spreadsheet or an image that has a site name inside it or in its file name still shows it. The same goes for a description that spells a name differently from the authority record. Add such spellings as *other names* on the authority record, and they are hidden too.

Search engines keep old pages for a while. After switching this on, ask them to remove the old addresses, and make the site map again if the site has one.

## Browsing site records

**Site records** (`/site-record`) lists every site record you are allowed to see, with the badges above. Open one to see the full record, or go to its authority record to see the holdings linked to the site.

## Administration

The public setting (`site_locality_public`: none, 10, 25 or 50) is set by an administrator. It defaults to none and should stay there until the institution has decided what, if anything, the public may know about where its sites are.

Bulk loading of a site catalogue, coordinates, map sheets and holding periods is done from the command line by an administrator; see the plugin's README.

## Tips and FAQ

**Two sites have the same name. Which is which?** Many site names repeat: a farm name can be shared by dozens of separate sites. Go by the site number and map sheet, which together identify a site, never by the name alone.

**I can see a site but not where it is.** You are probably signed in without editor rights, or as a contributor. Ask an administrator if your work needs exact positions.

**Can I put coordinates in the description instead?** Please do not. Only the locality fields are protected. Anything typed into the description, notes or a holding's scope and content is shown to everyone who can see that text.
