---
title: Places
category: Authority and vocabulary
---

# Places

## User Guide (from release 4.0.0)

Author: Dr Johan Pieterse

Places change their names. Port Elizabeth became Gqeberha in 2021, Pietersburg became Polokwane, and many places carried an Indigenous name long before a colonial one was written down. A record from 1905 should still show the name its creator used, while search should find it under either name.

The Places feature gives each place in the Places taxonomy a dated name history, a link to GeoNames or Wikidata that you choose, a position on the map, and the districts it fell within over time. It does not create a second list of places: the place is still the term you already use as a place access point, and everything described here is attached to that term.

## Switching it on (from release 4.0.0)

The feature comes in its own plugin, `ahgPlacePlugin`. An administrator enables it in the plugin manager. Matching against GeoNames and Wikidata uses the lookup settings of Authority Resolution (see "Finding a GeoNames or Wikidata match" below), so those services are only called once an administrator has switched them on there.

## Where to find it (from release 4.0.0)

Open any place, for example from **Browse > Places** or from a place access point on a record. Below the term's own fields there is a section called **Names, authority and position**. It shows the place's names, its authority links, its position and the places it was within over time, with a link to the place in RiC-O.

Editors and administrators also see the link **Edit names, authority and position**. It opens the page **Place names, authority and position** at `/place/<place>/names`, where all the work below is done.

## Who may use it

| Task | Who |
| --- | --- |
| See the names, links and position of a place | Everyone who can see the place |
| See the name at the time on a record page | Everyone who can see the record |
| Add, change or remove names, links, position and dated parents | Editors and administrators |
| Read a place in RiC-O | Everyone |

: Who may use the Places feature

## Recording the names of a place (from release 4.0.0)

The names table lists every name of the place. The one marked **Preferred** is the place's own name, the one shown in lists and on records. Names that were added as "Use for" labels on the term edit page appear here too, as variants without dates, so you can complete them.

To add a name:

1. Under **Add a name**, type the **Name**.
2. Choose its **Type**: Official, Former, Local, Colonial, Indigenous or Variant.
3. Type the **Language** of the name as a short code, for example `en`, `af`, `xh` or `zu`. This is the language of the name itself, not the language you are working in.
4. Type the dates it was in use under **From** and **To**. A date can be a year (`1820`), a year and month (`1820-05`) or a full date (`1820-05-01`). Leave **To** empty for a name still in use, and leave both empty when you do not know.
5. Press **Add name**.

To change a name, edit it in its row and press **Save** in that row. Changing the text of the preferred name renames the place everywhere it is used.

To make another name the preferred one, press **Make preferred** in its row. The two names change places: the place takes the chosen name, and its old name stays on as one of the other names. Each keeps its own type, language and dates, so set the dates of both before or after the change.

To remove a name, press **Remove** in its row. The preferred name cannot be removed; make another name preferred first.

Every name of a place, with or without dates, is found when you search within the Places taxonomy (**Browse > Places**, then search with **All labels** or **"Use for" labels**).

## Finding a GeoNames or Wikidata match (from release 4.0.0)

1. Under **Find a match**, the search box holds the place's preferred name. Change it if the place is better known in GeoNames by another name, then press **Search**.
2. The matches are listed with their source (GeoNames, Wikidata, or the gazetteer loaded for the place-name review list), a short description and, where the source gives one, a position. Each match links to its page at the source, so you can check it before you decide.
3. Press **Accept** beside the right match. For a GeoNames match, the GeoNames link and the position are filled in. For a Wikidata match, the Wikidata link is filled in and the position is left as it was.

Nothing is stored until you press **Accept**. If the page says a source is not switched on, an administrator can enable it under **Manage > Authority Resolution**, **Lookup settings** (GeoNames also needs the site's GeoNames user name there). Results are kept for a while, so searching the same name again does not call the service again.

## Entering the link and position by hand (from release 4.0.0)

Under **Enter or correct by hand** you can type or correct:

- **GeoNames link**, such as `https://www.geonames.org/964420/`
- **Wikidata link**, such as `https://www.wikidata.org/wiki/Q125946`
- **Latitude** and **Longitude** in decimal degrees (south and west are negative). Give both or neither.
- **Shape (WKT, optional)**, for an area rather than a point, for example `POLYGON((25.5 -33.9, 25.7 -33.9, 25.7 -34.0, 25.5 -33.9))`

Press **Save**. A position is optional: leave it empty for a historic place that no longer exists or whose location is not known.

## Places within other places over time (from release 4.0.0)

The line **Now within** shows the place's current parent in the Places taxonomy. Change that on the term edit page, as before.

To record that the place belonged to another place for a period, for example a town in one magisterial district until 1994 and in a municipality after:

1. Under **Within other places over time**, type the other place's name in **Place (name or URL name)**. If more than one place has that name, type the last part of its web address instead.
2. Type **From** and **To** dates in the same form as for names, and a **Note** if useful.
3. Press **Add**.

Press **Remove** beside a row to take it away.

## On a record page (from release 4.0.0)

When a record has a place access point with a name history, the record page shows a **Place names** section. For each such place it gives the **Name at the time of this record**, worked out from the record's dates (its creation dates first), and the **Current name**. When the name was the same then as now, it says so. Other names of the place are listed under **Also known as**.

Only names with dates are used to decide the name at the time. A record without dates shows the current name only.

## RiC-O (from release 4.0.0)

The link **RiC-O (JSON-LD)** on the place, or `/place/<place>/rico`, gives the place as a RiC-O `rico:Place`: each name as a `rico:PlaceName` with its dates, language and type, the GeoNames and Wikidata links, the position as a `rico:PhysicalLocation`, and the places it was within, with their dates.

## Known limits

- Searching descriptions (the main search box) finds a record by the preferred name of its place, not yet by the place's other names. Searching within the Places taxonomy finds the place by any of its names.
- Names are kept in the place's main language. A name's **Language** says which language the name is in; it does not hide the name from users working in another language.
- Matching uses GeoNames and Wikidata only when an administrator has switched them on, and the gazetteer only when one has been loaded on the place-name review list.
