# ahgPlacePlugin - Technical Documentation

> Written 26 December 2026 for release 4.0.0. User guide: `places-user-guide.md`.


Places with a dated name history, an authority link chosen by the archivist,
coordinates or a shape, dated hierarchy, and RiC-O export
(atom-ahg-plugins#260, release 4.0.0).

| | |
|---|---|
| Machine name | `ahgPlacePlugin` |
| Version | 1.0.0 |
| Category | authority |
| Licence | AGPL-3.0-or-later |
| Author | The Archive and Heritage Group |

## Model

The place is the base AtoM term in the Places taxonomy. There is no second
place store; the RiC-O place is serialised from the same term, with the same
`@id` that ahgRicManagePlugin gives it in a record's export.

- Preferred name: the term's own name.
- Other names: base "use for" labels (`other_name`, type 156), so base place
  browse and search find every name with no change to base.
- `ahg_place_name`: type, language and dates of each name.
- `ahg_place_authority`: GeoNames and Wikidata links, latitude, longitude,
  optional WKT shape.
- `ahg_place_hierarchy`: the place within another place for a date range.

## Pages

| Route | Who | What |
|---|---|---|
| `/place/:slug/names` | editors, administrators | names, authority match, position, dated parents |
| `/place/:slug/rico` | everyone | the place as `rico:Place` (JSON-LD) |

Place pages (`/<slug>` from the theme, `/term/<slug>` from ahgTermTaxonomyPlugin)
get a "Names, authority and position" section, added to the finished page by
`lib/Listeners/TermPagePanel.php` so neither locked template changes. Record
pages show the name at the time of the record through the `place_names_record`
display panel.

Form fields are `name_language` and `parent_place`, not `language` and
`parent`: base AtoM reads those two request parameters itself.

## Lookups

Matching reuses ahgAuthorityResolutionPlugin's GeoNames and Wikidata adapters
(their settings and cache) and ahgAIPlugin's offline gazetteer table when
present. This plugin makes no web call of its own.

## Install

Apply `database/install.sql` with the framework installer and enable the
plugin. Check: `php ahgPlacePlugin/testing/place-check.php`.

User guide: `docs/places-user-guide.md` in atom-extensions-catalog.
