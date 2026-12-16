#!/usr/bin/env python3
"""Tests for build.py: each deliberate mistake must stop the build, a refused build must
leave the previous site byte-for-byte untouched, and the counts must follow whatever
manifests are on disk. Builds from a copy of the plugin data into a temporary folder;
the live site and the real catalog.json are never touched.

    python3 landing/test_build.py
    AHG_PLUGINS_DIR=/path/to/atom-ahg-plugins python3 landing/test_build.py
"""
import fcntl
import glob
import hashlib
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
PLUGINS = next(p for p in (os.environ.get('AHG_PLUGINS_DIR', ''),
                           os.path.normpath(os.path.join(HERE, '..', '..', 'atom-ahg-plugins')),
                           '/usr/share/nginx/archive/atom-ahg-plugins') if p and os.path.isdir(p))
CATALOG = os.path.normpath(os.path.join(HERE, '..', 'catalog.json'))


def copy_plugin_data(dst):
    """Only what build.py reads: manifests, READMEs, version.json and the downloads page."""
    for f in glob.glob(os.path.join(PLUGINS, '*', 'extension.json')) + glob.glob(os.path.join(PLUGINS, '*', 'README.md')):
        rel = os.path.relpath(f, PLUGINS)
        os.makedirs(os.path.join(dst, os.path.dirname(rel)), exist_ok=True)
        shutil.copy(f, os.path.join(dst, rel))
    for rel in ('README.md', 'docs/plugins/README.md', 'version.json'):
        os.makedirs(os.path.join(dst, os.path.dirname(rel)), exist_ok=True)
        # version.json is not in git (the plugins .gitignore), so a CI checkout has none;
        # build.py reads it when present and copes without it.
        if os.path.exists(os.path.join(PLUGINS, rel)):
            shutil.copy(os.path.join(PLUGINS, rel), os.path.join(dst, rel))


def tree_digest(root):
    h = hashlib.sha256()
    for path in sorted(glob.glob(os.path.join(root, '**', '*'), recursive=True)):
        if os.path.isfile(path):
            h.update(os.path.relpath(path, root).encode() + b'\0' + open(path, 'rb').read())
    return h.hexdigest()


def build(plugins, out, catalog, *args):
    env = {**os.environ, 'AHG_PLUGINS_DIR': plugins, 'AHG_SITE_OUT': out, 'AHG_CATALOG': catalog}
    r = subprocess.run([sys.executable, os.path.join(HERE, 'build.py'), *args], env=env, capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def edit_json(path, change):
    data = json.load(open(path))
    change(data)
    json.dump(data, open(path, 'w'), indent=4)


def edit_text(path, old, new):
    s = open(path).read()
    open(path, 'w').write(s.replace(old, new, 1))


def manifest(d, machine):
    return os.path.join(d, machine, 'extension.json')


def site_checker_cases(tmp):
    """check_site directly: relative links, images, duplicate ids and active schemes."""
    os.environ.setdefault('AHG_PLUGINS_DIR', PLUGINS)
    spec = importlib.util.spec_from_file_location('landing_build', os.path.join(HERE, 'build.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    root = os.path.join(tmp, 'checker')
    os.makedirs(os.path.join(root, 'plugins'))
    open(os.path.join(root, 'plugins', 'a.html'), 'w').write(
        '<p id="x">one</p><p id="x">two</p>'
        '<a href="b.html">relative ok</a><a href="missing.html">relative broken</a>'
        '<a href="../plugins/b.html#nope">bad anchor</a><img src="/img/none.webp">'
        '<a href="javascript:alert(1)">bad scheme</a><a href="https://www.atom-extensions.com/gone.html">same site</a>'
        '<a href="https://example.org/">external ok</a>')
    open(os.path.join(root, 'plugins', 'b.html'), 'w').write('<p id="here">b</p>')
    problems = '\n'.join(mod.check_site(root))
    expect = ['duplicate id x', 'link to missing.html has no page', 'has no #nope', 'link to /img/none.webp has no page',
              'javascript:alert(1) is an active scheme', 'link to https://www.atom-extensions.com/gone.html has no page']
    failures = 0
    for x in expect:
        if x in problems:
            print(f'ok   site checker finds: {x}')
        else:
            failures += 1
            print(f'FAIL site checker missed: {x}\n{problems}')
    for x in ('link to b.html', 'example.org'):
        if x in problems:
            failures += 1
            print(f'FAIL site checker flagged a good link: {x}')
    return failures


def main():
    failures = 0
    with tempfile.TemporaryDirectory(prefix='atom-ext-test-') as tmp:
        base = os.path.join(tmp, 'plugins')
        out = os.path.join(tmp, 'site')
        catalog = os.path.join(tmp, 'catalog.json')
        shutil.copy(CATALOG, catalog)
        copy_plugin_data(base)

        code, log = build(base, out, catalog)
        if code != 0:
            print('FAIL baseline build should pass:\n' + log)
            return 1
        good = tree_digest(out)
        total = len(glob.glob(os.path.join(base, '*', 'extension.json')))
        print(f'ok   baseline build passes ({total} manifests)')
        if '<meta http-equiv="refresh" content="0; url=/plugins/preservation.html">' in open(os.path.join(out, 'plugins', 'tiff-pdf-merge.html')).read():
            print('ok   retired TIFF/PDF merge page redirects to Digital Preservation')
        else:
            failures += 1
            print('FAIL retired TIFF/PDF merge page does not redirect')

        def unsafe_name(d):
            src = os.path.join(d, 'ahgSubtreeExportPlugin')
            os.rename(src, os.path.join(d, 'ahgIndexPlugin'))
            edit_json(manifest(d, 'ahgIndexPlugin'), lambda j: j.update(machine_name='ahgIndexPlugin'))

        cases = [
            ('missing licence', lambda d: edit_json(manifest(d, 'ahgAIPlugin'), lambda j: j.pop('license')), 'no license'),
            ('wrong licence', lambda d: edit_json(manifest(d, 'ahgAIPlugin'), lambda j: j.update(license='GPL-3.0')),
             'is not AGPL-3.0-or-later'),
            ('unsupported status', lambda d: edit_json(manifest(d, 'ahgAIPlugin'), lambda j: j.update(status='production-ready')),
             "status 'production-ready' is not one of"),
            ('tested without evidence', lambda d: edit_json(manifest(d, 'ahgAIPlugin'), lambda j: j.update(status='tested')),
             'status tested but no evidence run'),
            ('unjustified tested_at', lambda d: edit_json(manifest(d, 'ahgAIPlugin'), lambda j: j.update(tested_at='2026-08-18')),
             'tested_at 2026-08-18 has no matching evidence run'),
            ('evidence plugin missing its date', lambda d: edit_json(manifest(d, 'ahgBackupPlugin'), lambda j: j.pop('tested_at')),
             'named in evidence run clean-install-20260818 but has no tested_at'),
            ('missing dependency', lambda d: edit_json(manifest(d, 'ahgAIPlugin'), lambda j: j.update(dependencies=['ahgNoSuchPlugin'])),
             'depends on ahgNoSuchPlugin, which has no manifest'),
            ('dependency cycle', lambda d: edit_json(manifest(d, 'ahgCorePlugin'), lambda j: j.update(dependencies=['ahgAIPlugin'])),
             'dependency cycle'),
            ('traversal machine name', lambda d: edit_json(manifest(d, 'ahgAIPlugin'), lambda j: j.update(machine_name='../../evil')),
             'does not match its folder'),
            ('reserved slug', unsafe_name, "page address 'index' is not a safe slug"),
            ('bad version', lambda d: edit_json(manifest(d, 'ahgAIPlugin'), lambda j: j.update(version='latest')),
             "version 'latest' is not x.y.z"),
            ('unknown category', lambda d: edit_json(manifest(d, 'ahgAIPlugin'), lambda j: j.update(category='misc')),
             "category 'misc' is not one of"),
            ('malformed manifest', lambda d: open(manifest(d, 'ahgAIPlugin'), 'a').write('}'), 'does not load'),
            ('duplicate JSON key', lambda d: edit_text(manifest(d, 'ahgAIPlugin'), '{', '{"version": "9.9.9",'),
             'duplicate key version'),
            ('packaged claim with no release', lambda d: edit_json(manifest(d, 'ahgAIPlugin'), lambda j: j.update(status='packaged')),
             'downloads page has no release for it'),
            ('catalog drift', lambda d: edit_json(manifest(d, 'ahgAIPlugin'), lambda j: j.update(version='99.0.0')),
             "ahgAIPlugin: version '"),
            ('broken internal link', lambda d: edit_text(os.path.join(d, 'ahgAIPlugin', 'README.md'), '## Requirements\n',
                                                         '## Requirements\n\n[gone](/plugins/no-such-page.html)\n'),
             'link to /plugins/no-such-page.html has no page'),
            ('malformed flagship row', lambda d: edit_text(os.path.join(d, 'README.md'), '| **Library Services** |', '| **Library Services** | extra |'),
             'flagship row is not'),
        ]
        for name, mutate, expect in cases:
            case = os.path.join(tmp, 'case')
            shutil.rmtree(case, ignore_errors=True)
            shutil.copytree(base, case)
            before = tree_digest(case)
            mutate(case)
            if tree_digest(case) == before:
                failures += 1
                print(f'FAIL {name}: the mutation changed nothing, so the test proves nothing')
                continue
            code, log = build(case, out, catalog)
            untouched = tree_digest(out) == good and not glob.glob(os.path.join(tmp, '.site.stage-*'))
            if code != 0 and expect in log and untouched:
                print(f'ok   {name}: refused, site untouched')
            else:
                failures += 1
                print(f'FAIL {name}: exit {code}, expected "{expect}", site untouched={untouched}\n{log[-600:]}')

        # Counts follow the manifests on disk, whatever the README total says.
        case = os.path.join(tmp, 'case')
        shutil.rmtree(case, ignore_errors=True)
        shutil.copytree(base, case)
        shutil.rmtree(os.path.join(case, 'ahgSubtreeExportPlugin'))
        cat2 = os.path.join(tmp, 'catalog2.json')
        shutil.copy(catalog, cat2)
        out2 = os.path.join(tmp, 'site2')
        code, log = build(case, out2, cat2, '--write-catalog')
        index = open(os.path.join(out2, 'plugins', 'index.html')).read() if code == 0 else ''
        in_catalog = 'ahgSubtreeExportPlugin' in open(cat2).read()
        # Compare with the count the baseline site showed, not the manifests on disk: a
        # generated plugin (ahgRuntimePlugin) has no manifest in a git checkout and is
        # listed from components.json, so the site can show one more than the manifests.
        shown = int(re.search(r'All (\d+) plugins', open(os.path.join(out, 'plugins', 'index.html')).read()).group(1))
        if code == 0 and f'All {shown - 1} plugins' in index and not in_catalog:
            print(f'ok   one manifest fewer: site says {shown - 1}, catalog.json regenerated without it')
        else:
            failures += 1
            print(f'FAIL count did not follow the manifests: exit {code}\n{log[-400:]}')

        # A clean clone has no generated runtime manifest: the components.json record stands in.
        case = os.path.join(tmp, 'case')
        shutil.rmtree(case, ignore_errors=True)
        shutil.copytree(base, case)
        shutil.rmtree(os.path.join(case, 'ahgRuntimePlugin'), ignore_errors=True)
        code, log = build(case, out2, catalog)
        if code == 0 and os.path.isfile(os.path.join(out2, 'plugins', 'runtime.html')):
            print('ok   clean clone without the generated runtime builds, runtime page from components.json')
        else:
            failures += 1
            print(f'FAIL clean clone without runtime: exit {code}\n{log[-400:]}')

        # A second build while one holds the lock is refused, and leaves the site alone.
        with open(os.path.join(tmp, '.site.lock'), 'w') as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            code, log = build(base, out, catalog)
        if code != 0 and 'another build of this site is running' in log and tree_digest(out) == good:
            print('ok   concurrent build refused, site untouched')
        else:
            failures += 1
            print(f'FAIL concurrent build: exit {code}\n{log[-400:]}')

        # Output outside landing/ and the temporary directory is refused.
        code, log = build(base, '/var/www/not-here', catalog)
        if code != 0 and 'is outside' in log:
            print('ok   output outside the safe tree refused')
        else:
            failures += 1
            print(f'FAIL unsafe output accepted: exit {code}\n{log[-400:]}')

        # The same input builds the same bytes, and the previous site is kept for rollback.
        code, log = build(base, out, catalog)
        if code == 0 and tree_digest(out) == good and os.path.isdir(out + '.previous'):
            print('ok   rebuild is byte-identical; previous site kept as site.previous')
        else:
            failures += 1
            print(f'FAIL rebuild differs or no previous copy: exit {code}\n{log[-400:]}')

        failures += site_checker_cases(tmp)

    print('all passed' if not failures else f'{failures} failed')
    return 1 if failures else 0


if __name__ == '__main__':
    sys.exit(main())
