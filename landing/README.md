# www.atom-extensions.com

The product page and plugin catalogue for AHG Extensions for AtoM, as static HTML.

`build.py` reads every plugin's `extension.json` and README in `atom-ahg-plugins`, the
flagship table in its README, and `components.json` here, and writes the site to `public/`.
Run it after a plugins release so versions and descriptions stay current:

    python3 landing/build.py --write-catalog

nginx serves `public/` (vhost: `stuff/atom-extensions.com.conf` on the PSIS host). www.atom-extensions.com is the main address; atom-extensions.com, atom-extensions.info and atom-extensions.theahg.co.za redirect to it.

## Where the data comes from

- **Plugins, counts and groups** come from the manifests on disk, never from a total typed in
  a README. If the plugins README "Totals" line disagrees, the build prints a note and uses
  the manifests. The site shows feature plugins and foundations separately.
- **`components.json`** holds what a manifest cannot say:
  - `generated` - components built from atom-framework rather than cloned (the runtime). Its
    record stands in when the generated manifest is absent, as in a clean clone.
  - `retired` - plugins no longer shipped on their own (TIFF/PDF merge, now part of Digital
    Preservation). Their old page redirects to the plugin that carries the feature.
  - `evidence` - install runs, each tied to a plugins release. A status of `tested`, or a
    `tested_at` date, is accepted only for a plugin named in a passing run, and the page says
    which run, on which release, and whether it has been repeated since. A plugin with no
    run shows "No recorded clean-database install", never "tested".
- **`../catalog.json`** (the machine-readable registry) is generated from the same records.
  The build refuses when it has drifted, listing each difference; `--write-catalog`
  regenerates it once the site has passed its checks. Commit the result.

## Checks

The build refuses, and leaves the live site as it was, when:

- a manifest does not parse, repeats a key, or its `machine_name` does not match its folder;
- a machine name or page address is unsafe (letters, digits and hyphens only; `index`,
  `style`, `sitemap`, `robots`, `img` and `plugins` are reserved);
- a licence, version or description is missing, the licence is not AGPL-3.0-or-later, or
  the version is not x.y.z;
- a status is not one of packaged, tested, source, experimental, deprecated; `packaged`
  disagrees with the downloads page; or a `tested` status or `tested_at` date has no evidence run;
- a category is not one of the catalogue groups;
- a dependency names a plugin with no manifest, is neither a plugin nor a Composer package,
  or the dependencies form a cycle;
- the flagship table is missing or has a malformed row, or names a plugin with no manifest;
- `catalog.json` does not match the manifests;
- in the built site, any link, image or `#anchor` does not resolve (root, relative and
  same-site absolute URLs alike), an id repeats on a page, a link uses an active scheme
  such as `javascript:`, or a sitemap entry has no page.

Markdown taken from plugin READMEs and `content/` is converted with raw HTML disabled, so a
tag in a README shows as text rather than running. Screenshots must be PNG or JPEG files
inside `docs/images`, under 8 MB, and are not followed through symlinks.

`python3 landing/build.py --check-external` also requests every packaged download's GitHub
release page and every walkthrough video, and refuses on any status other than 200 or on a
network failure. It proves the pages exist, not that a release asset or its digest is right.

## Publishing

The build holds a lock (`.public.lock`) so two builds cannot run at once; a second one is
refused. It writes into a private staging folder beside `public/`, and once every check has
passed it swaps that folder into place in a single rename exchange. The previous site is
kept as `public.previous/`; to roll back, swap the two folders. A build killed part-way
leaves only a staging folder, which the next build removes. `AHG_SITE_OUT` may only point
inside `landing/` or the temporary directory.

The output is deterministic: sorted input, no build-day timestamps (the sitemap date is
the plugins release's commit date), and converted screenshots are cached by digest in
`.cache/`.

`bin/build` (the documentation webhook) builds only the MkDocs site; it does not run this
build. After a plugins release, run `python3 landing/build.py --write-catalog`, then
`python3 landing/test_build.py`, and commit `catalog.json` with any other changes.

`python3 landing/test_build.py` proves each refusal: it builds from a copy of the plugin
data into a temporary folder, breaks one thing at a time, confirms the build stops and
the previous output is byte-for-byte untouched, and checks counts, the clean-clone runtime,
the lock, the retired redirect and a byte-identical rebuild.
