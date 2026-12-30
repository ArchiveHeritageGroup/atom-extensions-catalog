---
title: "AtoM 2.11 changes that meet the AHG overrides"
author: "Dr Johan Pieterse"
date: "30 December 2026"
---

# AtoM 2.11 changes that meet the AHG overrides

This review lists every change on upstream AtoM's development line (`qa/2.x`) since 2.10.2 that touches a file, class or command the AHG plugins or framework replace, copy or port, and rules on each one. It is the table asked for in catalogue issue #317. No base AtoM file was changed to produce it.

| Field | Value |
| --- | --- |
| Document | AtoM 2.11 changes that meet the AHG overrides |
| Author | Dr Johan Pieterse |
| Version | 1.0 |
| Status | Final |
| Date | 30 December 2026 |
| Upstream compared | artefactual/atom `qa/2.x` at 25f8972a3 (26 October 2026) against tag v2.10.2 |
| AHG lines compared | plugins main (v3.121.367) and atom-plugins-4; framework main (v2.19.90) and atom-framework-3 |
| Related | #317, #316 (2.11 readiness) |

: Document control

## How the list was built

Upstream `qa/2.x` holds 113 commits that are not in the v2.10.2 tag. Matching patches by content removed the ones that had already been cherry-picked into 2.10.2 (the culture header filter, salt entropy, physical object API and the finding aid permission fixes, among others), which left 67. Dependency bumps, test files, continuous integration and Docker changes were set aside, leaving 58 commits that change application code.

Each file those commits touch was checked against three kinds of AHG code:

- a plugin module file with the same module and file name, which replaces base's copy;
- a framework or plugin file that uses or copies the base class, or a `bin/atom` command that ports a base task;
- the theme's layout templates and stylesheets.

Where a match was found, the AHG copy was read against the upstream diff.

## Rulings

- **No clash** - the change lands in base code that AHG does not replace, so it arrives with the 2.11 base; or AHG already has the same behaviour or the change is already ported.
- **Needs a fix** - AHG replaces the file, so the upstream change will not reach AHG installs, and the AHG copy lacks it.
- **Unknown** - not settled by reading the code.

The framework classes under `src/Compatibility/` (`Qubit`, `QubitOai`, `QubitFlatfileExport`, `QubitGrantedRight`, `QubitAclPermission` and others) are stubs for standalone mode. Each is declared only when the base class is not loaded, so under Symfony the base class always wins and they never clash.

## Security and hardening

| Upstream change | Where it meets AHG code | Ruling | Note |
| --- | --- | --- | --- |
| Shared redirect target validator and its use (f2d5d07f6, 43b89538b) | user login (ahgCorePlugin); physical object edit and delete (ahgStorageManagePlugin, ahgThemeB5Plugin, ahgDisplayPlugin); clipboard export and physical object edit templates (ahgThemeB5Plugin) | Needs a fix | Login already keeps redirects on the site (its own local path check). Some plugin form actions still redirect to the posted `next` value without the same check. The templates carry no redirect target and do not clash. |
| Restrict file types for imports (#2327) | object import and CSV validation (ahgCorePlugin) | No clash | Ported in v3.113.3. The SKOS import action is base's and gets the change with 2.11. |
| Limit XML clipboard exports (6c4693447, migration 0198) | clipboard export and clipboard settings (ahgCorePlugin) | No clash | Ported in v3.113.3; the limit is read with a default of 1,000. The AHG Settings clipboard section has no field for it, see the features table. |
| Digital object type and `sf_format` check in description browse (#2385) | description browse (ahgCorePlugin) | No clash | Covered: ahgCorePlugin refuses any format an action has no template for. The vendor part arrives with 2.11. |
| XML import parser configuration (2b4e62ff6) | EAD and OAI import | No clash | The external entity fix was made on the plugin side in v3.121.317. The base change arrives with 2.11. |
| `tempnam()` for temporary files (d7e996b98) and clean-up after import (#2334) | ingest and data migration | No clash | The AHG side was fixed in v3.121.243; the base jobs arrive with 2.11. |
| CSV export fails cleanly when the file cannot be written (#2290) | framework `QubitFlatfileExport` | No clash | The framework copy is a standalone stub; under Symfony the base class runs. |
| Contact information permission checks (#2095) | actor, repository and donor edit | No clash | Base ACL change; AHG edit screens save contact details inside the parent record's edit. |
| Worker context leak in CSV exports (073d364bb) | export jobs | No clash | No AHG job subclasses these exports or creates its own Symfony context. |
| JavaScript challenge endpoint (#2312, ca895bc47) | none | No clash | Base filter; PSIS uses its own nginx challenge. |
| Static page nonce injection (61f9f2c99) | static pages (ahgThemeB5Plugin, ahgStaticPagePlugin) | No clash | Not ported, by decision: a nonce on stored content would let any page editor run script. |
| Normalised reading of stored serialized data (e28e2e995) | inventory, OAI and theme settings actions (ahgCorePlugin, ahgThemeB5Plugin) | No clash | The AHG copies already unserialize with `allowed_classes => false` and fall back to an empty list. |

: Security and hardening changes

## Fixes on screens and commands AHG replaces

| Upstream change | Where it meets AHG code | Ruling | Note |
| --- | --- | --- | --- |
| Accession option in clipboard export only for editors (#2255) | clipboard export (ahgCorePlugin) | Needs a fix | Minor. The export itself already refuses accessions to anyone but editors and administrators, but the option is still offered in the form. |
| Repository links on Description updates (#2299) | Description updates template (ahgThemeB5Plugin) | Needs a fix | Minor. Lower-level records show no repository because the template does not look up the repository on their ancestors. |
| Digital object load summary counts (#2345) | `bin/atom digitalobject:load` (framework) | Needs a fix | Cosmetic. The framework port repeats the upstream miscount of remaining objects. |
| Repository logo and banner size and resizing (8b0999440, 2c247f44d) | repository theme edit (ahgThemeB5Plugin, ahgUiOverridesPlugin) | Needs a fix | Minor. The AHG actions still cap uploads at 256K where 2.11 allows 500K. The resizing itself is in the base validator class, which the AHG actions use, so it arrives with 2.11. The class keeps the constants AHG reads. |
| Imagick extension support (#2194) | digital object derivative settings (ahgSettingsPlugin) | Needs a fix | Needed at the 2.11 upgrade. The AHG settings page still tests for the pdfinfo tool, while 2.11 needs the Imagick extension instead. Part of #316. |
| Analysis settings path for search (#2359) | PSIS's `arOpenSearchPlugin` | Needs a fix | PSIS only: its search plugin repeats the old path, so the diacritics and markdown filters are not applied. The plugin sits in the locked `plugins/` folder, so this is decided with the PSIS move to stock 2.10.2. Client sites run arElasticSearchPlugin and get the fix with 2.11. |
| OIDC plugin switched on by an environment variable (15308df2d) | framework `ProjectConfiguration` template | Needs a fix | Minor. The template only knows the marker file. Sites that keep the stock configuration get the change with 2.11. |
| Authority record search with digital objects (#2261) | actor browse (ahgActorManagePlugin) | No clash | AHG's browse offers only "Yes" and filters on a true value. |
| Accession browse pager (#2441) | accession browse (ahgAccessionManagePlugin) | No clash | AHG's own browse sets its page size itself. |
| Description updates repository filter (#2348) | Description updates | No clash | The action is base's; the AHG template uses its result. |
| Deleting language and script notes (#2392) | ISAD edit (ahgCorePlugin services) | No clash | The AHG save removes the notes and writes back only those with content, so an empty field clears the note. |
| Publication status `updated_at` (#2259) | none | No clash | Base action and job. |
| CLI DIP upload loads settings first (#2444) | `bin/atom import:dip-objects` (framework) | No clash | The framework boot already loads the settings for every command. |
| Unlink creator task context (#2414) | `bin/atom tools:unlink-creator` (framework) | No clash | The framework command is its own port and has run since v2.19.85. |
| CLI import and export progress display (#2286), CSV import message (#2303), zero month dates (#2402), accession export error (#2341) | framework import and export commands | No clash | Base libraries and tasks. The framework commands call the base classes or print their own output. |
| EAD export and DACS finding aid fixes (#2322, #2269, #2302) | none | No clash | No AHG plugin reuses the base EAD templates. |
| Slug speed, UTF-8 truncation and permitted characters (1267184c7, b4890b141, a206c90f5, 8622b3914) | none | No clash | Base `QubitSlug`. AHG ingest makes slugs its own way, so the two styles can differ after 2.11. |
| Watermarks with Imagick (c0017216a), SVG in the Imagick adapter (697300907), faster install fixtures (294f68ef9) | none | No clash | Base code. The framework install command calls the base installer. |

: Fixes on screens and commands AHG replaces

## Features on screens AHG replaces

| Upstream change | Where it meets AHG code | Ruling | Note |
| --- | --- | --- | --- |
| Highlight search result matches (80bc34c7e, migration 0200) | description browse, result templates and global settings (ahgCorePlugin, ahgThemeB5Plugin, ahgSettingsPlugin) | Needs a fix | Feature. After 2.11 the setting would exist but do nothing on the AHG result screens. A port belongs on atom-plugins-4. |
| Image carousel label setting (#2337, migration 0199) | description carousel (ahgDisplayPlugin) | Needs a fix | Needed at the 2.11 upgrade. The AHG carousel keeps the fixed heading "Image carousel" and would ignore the new label setting. |
| Clipboard XML limit field in AHG Settings | AHG Settings clipboard section (ahgSettingsPlugin) | Needs a fix | Minor. The limit can be set on the base clipboard settings page (ahgCorePlugin), but not in the AHG Settings section. |
| Accession browse facets (#2207) | ahgAccessionManagePlugin | No clash | Released in v3.121.111; the export that honours facets ships in 4.0.0. |
| Genre in search autocomplete (#2292) | search box (ahgCorePlugin, ahgThemeB5Plugin) | No clash | Ported to atom-plugins-4 (4.0.0). |
| Physical object label in autocomplete (#2279) and on box labels (#2274) | ahgStorageManagePlugin | No clash | #2279 is built on atom-plugins-4. #2274 lives in base's own report job, which AHG does not replace, so it arrives with 2.11. |
| Print preview (#1837) | layouts, pager and print styles (ahgThemeB5Plugin) | No clash | Merged into the theme on atom-plugins-4 (4.0.0). |
| Faster nested set build (#2273) | `bin/atom propel:build-nested-set` | No clash | Ported to atom-framework-3 (3.0.0). |
| Repository browse table without bullets (#2371) | ahgRepositoryManagePlugin, ahgThemeB5Plugin | No clash | Released in v3.121.112. |
| Static page CSP note (#2330) | ahgStaticPagePlugin | No clash | Released in v3.121.113. |
| CLI command to set the theme (#2319) | `bin/atom tools:atom-plugins` | No clash | The base task gains the command; the framework command still manages the plugin list. Porting it is optional. |
| Sass `@use` for non-Bootstrap dependencies (#2429) | theme stylesheets | No clash | Not needed on 2.10; revisit with the 2.11 theme build. |

: Features on screens AHG replaces

## Summary

The 42 rows above cover every one of the 58 functional commits that meets AHG code; the remaining commits touch only base code that AHG does not replace. 11 rows need a fix and 31 do not clash. No row is unknown.

- **Before 2.11:** the posted redirect targets in the plugin form actions, the editor-only accession option and the Description updates repository links. All three are defect or hardening work, so they can go to main.
- **At the 2.11 upgrade (#316):** the Imagick check on the derivative settings page, the carousel label, the repository logo size, and the OIDC environment switch in the framework template.
- **PSIS only:** the search analysis path, decided with the move to stock 2.10.2.
- **Features for atom-plugins-4:** search highlighting and the clipboard limit field in AHG Settings.
- **Cosmetic:** the digital object load counts in `bin/atom`.
