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

## Open questions for the owner

1. **Catalogue code: GPL-3.0-only or GPL-3.0-or-later?** The README says "GPL-3.0" without either qualifier. Please confirm, and add an SPDX line (`GPL-3.0-only` or `GPL-3.0-or-later`) to the README.
2. **Documentation content (`docs/`, guides, `.docx` files, `llms.txt`)** has no stated licence. It may be meant to follow the code licence or to use a documentation licence (for example a Creative Commons licence). Nothing has been decided here.
3. **Screenshots, images and videos** under `docs/` and linked walkthroughs: no licence or attribution record exists. Third-party material, if any, needs its own attribution.
4. **SharePoint client (`spfx/`)**: its `package.json` and README state no licence.
5. **Landing footer wording**: the footer says the extensions are open source under AGPL-3.0-or-later and links both source code and documentation, which can be read as putting the documentation under AGPL. Once question 2 is settled the footer should say which licence covers which part.
6. **Third-party dependencies**: no licence inventory (SBOM) exists for the Python docs toolchain (`requirements.txt`) or the SPFx packages.

Until these are answered, do not add new licence claims anywhere in the repository; point to this file instead.
