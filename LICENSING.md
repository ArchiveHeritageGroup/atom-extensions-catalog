# Licensing

This file records what is known about the licences that cover this repository and the software it describes, and what is still open. It is not legal advice.

## What is known

| Part | Licence | Source of the statement |
| --- | --- | --- |
| This catalogue repository (scripts, `catalog.json`, landing generator, site configuration) | GPL-3.0, as declared in `README.md`; full text in `LICENSE` | `README.md` licence section and badge |
| AHG plugins (`atom-ahg-plugins`) | AGPL-3.0-or-later | that repository's `README.md` and `LICENSE` (full AGPL-3.0 text); every plugin's `extension.json`; every entry in `catalog.json` |
| AHG framework (`atom-framework`) | AGPL-3.0-or-later | that repository's `README.md` licence section and `LICENSE` (full AGPL-3.0 text) |
| Product site (`landing/`) | states AGPL-3.0-or-later for the plugins | `landing/build.py` (`LICENCE` constant and page footer) |

The catalogue and the plugins can carry different licences: the catalogue describes the plugins, it does not contain their code.

## Decisions (Dr Johan Pieterse, 7 Dec 2026)

1. **Catalogue code:** GPL-3.0-or-later (SPDX line in the README).
2. **Documentation** (`docs/`, guides, `.docx` files, `llms.txt`): CC BY 4.0, see `LICENSE-docs`.
3. **Screenshots, images and videos** made by The Archive and Heritage Group: CC BY 4.0, as the documentation. Third-party material keeps its own licence and is credited where it appears.
4. **SharePoint client (`spfx/`):** GPL-3.0-or-later (`package.json` and its README).
5. **Landing footer:** software AGPL-3.0-or-later, documentation CC BY 4.0, each named separately.
6. **Third-party licences:** `THIRD-PARTY-LICENSES.md` (docs toolchain read from installed metadata; SPFx packages to be confirmed at build time).
