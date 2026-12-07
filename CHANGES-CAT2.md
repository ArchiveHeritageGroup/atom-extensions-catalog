# Catalogue build and documentation fixes (audit category 2)

Branch `audit-cat2-build`. Built against atom-ahg-plugins v3.121.266 (121 manifests, including the generated runtime).

| ID | Change | Evidence |
|---|---|---|
| B01 | `landing/build.py` counts and plugin set come from the manifests on disk. The plugins README "Totals" line is reported as a note, never used. Pages show feature plugins (119) and foundations (2) separately. | Scratch build passes with README saying 122 and 121 manifests; test "one manifest fewer" builds and shows 120. |
| B02 | `catalog.json` regenerated from the manifests (identities, versions, categories, status, evidence id). The build refuses when it drifts and lists each difference; `--write-catalog` regenerates it after the site passes its checks. ahgChatbotPlugin and ahgSubtreeExportPlugin added, stale versions and 37 category strings corrected, unused categories dropped. | Before the regeneration the build listed every difference; test "catalog drift" refused. |
| B03 | New `landing/components.json`: the runtime as a `generated` component (its record stands in when the gitignored manifest is absent); ahgTiffPdfMergePlugin as `retired` into ahgPreservationPlugin, with its old page kept as a redirect. A generated manifest that disagrees with its record is refused. | Tests: clean clone without the runtime builds; tiff-pdf-merge.html redirects to preservation.html. |
| B04 | Install evidence moved out of README prose into `components.json` `evidence` (run id, date, plugins release, result, log kept). `tested` or `tested_at` needs a passing run naming the plugin; pages cite the run and say it has not been repeated on later releases. Plugins without a run show "No recorded clean-database install". AtoM version wording made consistent (2.10; 2.9 stated as a target, not as verified). | Tests: tested without evidence, unjustified tested_at, evidence plugin without its date. |
| B05 | Validator rejects: unparseable manifests, duplicate JSON keys, machine_name not matching its folder, unsafe or reserved slugs, non-x.y.z versions, unknown status or category, packaged status not matching the downloads page, missing plugin dependencies, non-Composer non-plugin dependencies, dependency cycles, bad evidence records, malformed flagship rows. | 18 negative cases, each refused with the site untouched. |
| B06 | `check_site` uses an HTML parser: href, src, srcset and refresh targets; root, relative and same-site absolute URLs; anchors; duplicate ids; active schemes; sitemap entries. Pandoc ids are prefixed per section, removing the duplicate ids in condition.html. | Direct checker test finds all six planted faults and passes the good links. |
| B07 | Build holds a non-blocking lock, writes into a private stage beside the output, and swaps it in with one renameat2 exchange (two-rename fallback that restores on failure). Previous site kept as `public.previous`. Output must sit inside landing/ or the temp directory. | Tests: concurrent build refused, unsafe output refused, refusals leave the site byte-identical. |
| B08 | One walk per plugin for the service scan; sitemap lastmod is the plugins commit date; JSON-LD keys sorted; screenshot WebP cached by digest. Dash rewriting is kept (house style). | Two builds of the same input are byte-identical (test and scratch diff). |
| B09 | External check reports real HTTP status (HEAD, then GET on 403/405/501) and treats network errors as failures. | `--check-external` scratch run passed; a missing tag returns 404, a bad host "network error". |
| S07 | Markdown converted with raw HTML disabled; active-scheme links stripped; JSON-LD escapes `<`, `>`, `&`; screenshot paths restricted to PNG/JPEG inside docs/images, no symlinks, 8 MB cap; every write checked to stay in the stage. | Build and tests pass. |
| R05 | `landing/README.md` rewritten: data sources, checks, publishing, rollback, and that `bin/build` does not run the landing build. | Doc change. |
| R06 | README install: route table (plugins onto existing AtoM vs empty server), the `complete` mode marked empty-server only, no network-to-root pipe, base-patches flag forbidden, key fingerprint and pinned versions. | Doc change. |
| D04 | Landing copy says "designed to leave base AtoM unchanged" and that a base-tree comparison is not yet a release check. ARCHITECTURE.md and Why-Heratio-Is-Not-A-Theme.md now say the ProjectConfiguration template and patch copy run only under the forbidden flag. | Doc change. |
| D05 | EndToEnd and merged checklists, and their generator, state that a PASS is one GET (1020 = 522 x 200, 294 x 302, 203 x 403, 1 x 405), not a functional, ACL, CSRF or workflow test, and that both FAILs are one route. | Counts taken from the files. |
| D07 | Fixed the 11 broken links (5 paths in PR_REVIEW_CHECKLIST, NARSSA overview name, 2 diagram paths, 3 missing embargo screenshots replaced by existing training screenshots). Added docs/assets/images/favicon.png. Wrote the empty Request to Publish guide (md and docx) from the technical reference. | Targets checked to exist. |
| D06 | Removed docs/technical/Daya_Magration_TECHNICAL_DOCUMENTATION.md (identical to TECHNICAL_DOCUMENTATION.md) and its docx (same text), and the index entry. | sha256 and text comparison. |

## Test results

- `python3 landing/test_build.py`: 31 ok, all passed.
- Full scratch build into /tmp/claude-1000/.../site-final: 121 plugin pages (119 features), 9 capabilities, 123 files in plugins/ (including the retired redirect), about 24 s warm cache.

## Not done

- `landing/public/` (committed output) was not rebuilt; the next build after merge refreshes it.
- docs/embargo-user-guide.docx was not regenerated from the edited md.
- Inventory error stubs under docs/_inventory (D01) left for that finding.
- MkDocs was not built.
