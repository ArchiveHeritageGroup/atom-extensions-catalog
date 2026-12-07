# Third-party licences

Licences of the third-party software this repository uses. Code in this repository is GPL-3.0-or-later; documentation is CC BY 4.0 (see LICENSING.md).

## Documentation toolchain (requirements.txt)

Read from the installed packages' own metadata on 7 Dec 2026. All are permissive or LGPL and are used as build tools only; none is shipped inside the published site except generated output.

| Package | Version | Licence |
|---|---|---|
| babel | 2.18.0 | BSD-3-Clause |
| backrefs | 6.2 | MIT |
| cairocffi | 1.7.1 | BSD License |
| CairoSVG | 2.8.2 | LGPL-3.0-or-later |
| certifi | 2026.2.25 | MPL-2.0 |
| cffi | 2.0.0 | MIT |
| charset-normalizer | 3.4.5 | MIT |
| click | 8.3.1 | BSD-3-Clause |
| colorama | 0.4.6 | BSD License |
| cssselect2 | 0.9.0 | BSD License |
| defusedxml | 0.7.1 | PSFL |
| ghp-import | 2.1.0 | Apache Software License |
| gitdb | 4.0.12 | BSD License |
| GitPython | 3.1.46 | BSD-3-Clause |
| idna | 3.11 | BSD-3-Clause |
| Jinja2 | 3.1.6 | BSD License |
| Markdown | 3.10.2 | BSD-3-Clause |
| MarkupSafe | 3.0.3 | BSD-3-Clause |
| mergedeep | 1.3.4 | UNKNOWN |
| mike | 2.1.4 | BSD-3-Clause |
| mkdocs | 1.6.1 | BSD-2-Clause |
| mkdocs-get-deps | 0.2.2 | MIT |
| mkdocs-git-revision-date-localized-plugin | 1.5.1 | MIT |
| mkdocs-material | 9.7.5 | MIT |
| mkdocs-material-extensions | 1.3.1 | MIT |
| packaging | 26.0 | Apache-2.0 OR BSD-2-Clause |
| paginate | 0.5.7 | MIT |
| pathspec | 1.0.4 | Mozilla Public License 2.0 (MPL 2.0) |
| pillow | 12.1.1 | MIT-CMU |
| platformdirs | 4.9.4 | MIT |
| pycparser | 3.0 | BSD-3-Clause |
| Pygments | 2.19.2 | BSD-2-Clause |
| pymdown-extensions | 10.21 | MIT |
| pyparsing | 3.3.2 | MIT |
| python-dateutil | 2.9.0.post0 | Dual License |
| PyYAML | 6.0.3 | MIT |
| pyyaml_env_tag | 1.1 | MIT |
| requests | 2.32.5 | Apache-2.0 |
| six | 1.17.0 | MIT |
| smmap | 5.0.3 | BSD-3-Clause |
| tinycss2 | 1.5.1 | BSD License |
| urllib3 | 2.6.3 | MIT |
| verspec | 0.1.0 | BSD 2-Clause or Apache-2.0 |
| watchdog | 6.0.0 | Apache-2.0 |
| webencodings | 0.5.1 | BSD |

## SharePoint client (spfx/atom-archive-push/package.json)

The client's packages are not installed on the build host, so their licences are recorded at build time: run `npx license-checker --production --summary` after `npm ci` on Node 18 and paste the result here. The packages and versions declared are:

| Package | Declared version | Section |
|---|---|---|
| @fluentui/react | ^8.115.0 | dependencies |
| @microsoft/sp-application-base | 1.18.2 | dependencies |
| @microsoft/sp-core-library | 1.18.2 | dependencies |
| @microsoft/sp-dialog | 1.18.2 | dependencies |
| @microsoft/sp-http | 1.18.2 | dependencies |
| @microsoft/sp-listview-extensibility | 1.18.2 | dependencies |
| @microsoft/sp-property-pane | 1.18.2 | dependencies |
| react | 17.0.1 | dependencies |
| react-dom | 17.0.1 | dependencies |
| tslib | 2.3.1 | dependencies |
| @microsoft/eslint-config-spfx | 1.18.2 | devDependencies |
| @microsoft/eslint-plugin-spfx | 1.18.2 | devDependencies |
| @microsoft/rush-stack-compiler-4.7 | 0.1.0 | devDependencies |
| @microsoft/sp-build-web | 1.18.2 | devDependencies |
| @microsoft/sp-module-interfaces | 1.18.2 | devDependencies |
| @rushstack/eslint-config | 2.5.1 | devDependencies |
| @types/react | 17.0.45 | devDependencies |
| @types/react-dom | 17.0.17 | devDependencies |
| @types/webpack-env | 1.15.2 | devDependencies |
| ajv | ^6.12.5 | devDependencies |
| eslint | 8.7.0 | devDependencies |
| gulp | 4.0.2 | devDependencies |
| typescript | 4.7.4 | devDependencies |
