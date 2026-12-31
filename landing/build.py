#!/usr/bin/env python3
"""Build www.atom-extensions.com: the product page (index.html) and the plugin
catalogue (plugins/), from the plugins' own extension.json files, landing/components.json
(generated, retired and install-evidence records) and the flagship table in
atom-ahg-plugins/README.md. Static HTML; the catalogue filter is the only script, and the
full list works without it.

    python3 landing/build.py                   # writes landing/public/
    python3 landing/build.py --write-catalog   # also regenerates ../catalog.json
    python3 landing/build.py --check-external  # also checks release and video links

Run it after a plugins release so versions and descriptions stay current. Counts and the
plugin set come from the manifests on disk; catalog.json must match them (see
generate_catalog), or the build refuses with the difference.
"""
import ctypes
import datetime
import fcntl
import glob
import hashlib
import html
import json
import os
import posixpath
import re
import shutil
import subprocess
import sys
import tempfile
from html.parser import HTMLParser
from urllib.parse import unquote, urlsplit

HERE = os.path.dirname(os.path.abspath(__file__))
PLUGINS = next(p for p in (os.environ.get('AHG_PLUGINS_DIR', ''),
                           os.path.normpath(os.path.join(HERE, '..', '..', 'atom-ahg-plugins')),
                           '/usr/share/nginx/archive/atom-ahg-plugins') if p and os.path.isdir(p))
# Built into a private staging folder beside the output and swapped in atomically only
# when every check passes, so a refused or crashed build never leaves the live site
# half-written. AHG_SITE_OUT lets the tests build somewhere harmless; it must stay
# inside landing/ or the temporary directory.
OUT_FINAL = os.path.realpath(os.environ.get('AHG_SITE_OUT') or os.path.join(HERE, 'public'))
OUT = None  # the staging folder of the running build
CATALOG = os.environ.get('AHG_CATALOG') or os.path.normpath(os.path.join(HERE, '..', 'catalog.json'))
COMPONENTS = json.load(open(os.path.join(HERE, 'components.json'), encoding='utf-8'))
GENERATED = COMPONENTS['generated']
RETIRED = COMPONENTS['retired']
EVIDENCE = COMPONENTS['evidence']
SITE = 'https://www.atom-extensions.com'
ROADMAP = 'https://github.com/ArchiveHeritageGroup/atom-ahg-plugins/blob/atom-plugins-4/docs/roadmap-next.md'
DEMO = 'https://psis.theahg.co.za'
REPO = 'https://github.com/ArchiveHeritageGroup/atom-ahg-plugins'
DOCS = 'https://github.com/ArchiveHeritageGroup/atom-extensions-catalog/tree/main/docs'
YOUTUBE = 'https://www.youtube.com/@TheArchiveandHeritageGroup'
DOWNLOADS = REPO + '/blob/main/docs/plugins/README.md'
SUPPORT_EMAIL = 'support@theahg.co.za'
WHATSAPP = 'https://wa.me/27648830533?text=' + 'Tell%20me%20about%20the%20AHG%20Plugins'
CALLHUB = 'https://callhub.theahg.co.za/login'
LICENCE = 'AGPL-3.0-or-later'
# The "status" field in each extension.json; any other value refuses the build.
# 'tested' is accepted only for a plugin named in an evidence run (components.json).
STATUS = {
    'packaged': 'Packaged download with its own installer',
    'tested': 'Installs from source',
    'source': 'Installs from source',
    'experimental': 'Experimental: not for production',
    'deprecated': 'Deprecated: will be removed',
}
# Labels for the catalogue's Status filter.
STATUS_FILTER = {'packaged': 'Packaged download', 'tested': 'Clean-install verified, from source', 'source': 'Source, not yet verified',
                 'experimental': 'Experimental', 'deprecated': 'Deprecated'}
MACHINE_RX = re.compile(r'^ahg[A-Z0-9][A-Za-z0-9]*Plugin$')
SLUG_RX = re.compile(r'^[a-z0-9]+(?:-[a-z0-9]+)*$')
RESERVED_SLUGS = {'index', 'style', 'sitemap', 'robots', 'img', 'plugins'}
SEMVER_RX = re.compile(r'^\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?$')
COMPOSER_RX = re.compile(r'^[a-z0-9_.-]+/[a-z0-9_.-]+$')   # e.g. webonyx/graphql-php
IMG_RX = re.compile(r'^[A-Za-z0-9][A-Za-z0-9_-]*(?:/[A-Za-z0-9][A-Za-z0-9_.-]*)*\.(?:png|jpe?g)$')
IMG_MAX = 8 * 1024 * 1024
# Foundations rather than features: installed because other plugins need them.
FOUNDATIONS = {
    'ahgRuntimePlugin': 'a shared runtime, downloaded once as its own package and installed before any other; on its own it adds nothing to AtoM',
    'ahgCorePlugin': 'shared services (database access, settings, file storage) that the other plugins build on; on its own it adds no screens',
}
e = html.escape

CATEGORY_LABELS = {
    'sector': 'GLAM sectors', 'browse': 'Browse and manage', 'admin': 'Administration',
    'integration': 'Integration and APIs', 'compliance': 'Compliance', 'viewer': 'Viewing',
    'user-engagement': 'Public engagement', 'rights': 'Rights', 'preservation': 'Digital preservation',
    'ingest': 'Ingest and import', 'descriptive-standard': 'Descriptive standards',
    'collection-management': 'Collection management', 'search': 'Search and discovery', 'export': 'Export',
    'ai': 'AI-assisted description', 'research': 'Research services', 'reporting': 'Reporting',
    'records-management': 'Records management', 'provenance': 'Provenance', 'metadata': 'Metadata',
    'core': 'Foundation', 'security': 'Security', 'finance': 'Heritage finance',
    'authority': 'Authority records', 'workflow': 'Workflow', 'theme': 'Theme', 'data-quality': 'Data quality',
}

CONTENT = os.path.join(HERE, 'content')          # hand-written sections: content/<slug>.md
DOC_IMAGES = os.path.normpath(os.path.join(HERE, '..', 'docs', 'images'))

# External services a plugin can use, found in its own code (PHP, Python, shell).
# The settings and theme plugins only configure or display these, so they are skipped.
SERVICES = {
    'Cantaloupe IIIF image server': r'cantaloupe|:8182',
    'Apache Jena Fuseki triplestore': r'fuseki|:3030',
    'ExifTool': r'exiftool',
    'ClamAV virus scanner': r'clamdscan|clamscan',
    'Siegfried format identification': r"siegfried|'sf'",
    'Qdrant vector database': r'qdrant|:6333',
    'AHG AI gateway': r'AiGatewayClient|ai\.theahg\.co\.za',
    'Tesseract OCR': r'tesseract',
    'FFmpeg': r'ffmpeg',
    'LibreOffice': r'soffice|libreoffice',
    'Gearman job server': r'gearman',
    'DataCite (DOIs)': r'datacite',
}
SERVICE_SKIP = {'ahgSettingsPlugin', 'ahgThemeB5Plugin'}

# Pages on the live demo that work without signing in, checked 15 Oct 2026.
DEMO_PAGES = {
    'ahgDiscoveryPlugin': ('/discovery', 'Discover search'),
    'ahgIiifPlugin': ('/hendrik-and-debora-engelbrecht', 'a photograph in the IIIF viewer'),
    'ahg3DModelPlugin': ('/3d-more-glb', 'a record with a 3D model'),
    'ahgHeritagePlugin': ('/heritage', 'the heritage discovery portal'),
    'ahgGalleryPlugin': ('/gallery/browse', 'the gallery browse'),
    'ahgMarketplacePlugin': ('/marketplace', 'the marketplace'),
    'ahgLibraryPlugin': ('/library', 'the library catalogue'),
    'ahgDisplayPlugin': ('/glam/browse', 'the GLAM browse'),
    'ahgMuseumPlugin': ('/glam/browse?type=museum', 'museum objects in the GLAM browse'),
    'ahgActorManagePlugin': ('/actor/browse', 'the authority record browse'),
    'ahgRepositoryManagePlugin': ('/repository/browse', 'the archival institution browse'),
    'ahgFunctionManagePlugin': ('/function/browse', 'the function browse'),
    'ahgSearchPlugin': ('/search/descriptionUpdates', 'newest additions'),
    'ahgUserRegistrationPlugin': ('/register', 'the registration form'),
    'ahgFeedbackPlugin': ('/feedback/general', 'the feedback form'),
    'ahgChatbotPlugin': ('/', 'the home page: use "Ask the archive"'),
}


def code_services():
    """{machine_name: [service, ...]} from one walk of each plugin's own code (PHP,
    Python, shell). A heuristic: it can match a comment, so the page says "can use"."""
    rxs = [(label, re.compile(pattern, re.I)) for label, pattern in SERVICES.items()]
    found = {}
    for machine in sorted(os.listdir(PLUGINS)):
        if not MACHINE_RX.match(machine) or machine in SERVICE_SKIP:
            continue
        hits = set()
        for root, dirs, files in os.walk(os.path.join(PLUGINS, machine)):  # does not follow symlinks
            dirs[:] = sorted(d for d in dirs if d != 'vendor' and not d.startswith('test'))
            for name in sorted(files):
                if not name.endswith(('.php', '.py', '.sh')) or name.startswith('test'):
                    continue
                try:
                    with open(os.path.join(root, name), encoding='utf-8', errors='ignore') as f:
                        text = f.read()
                except OSError:
                    continue
                hits.update(label for label, rx in rxs if label not in hits and rx.search(text))
        if hits:
            found[machine] = [label for label in SERVICES if label in hits]
    return found


_md_count = [0]


def md_html(text):
    """GitHub markdown to HTML through pandoc (no python-markdown on this host). Raw HTML
    in the source is not passed through (gfm-raw_html: it shows as text), links with an
    active scheme are dropped, and every call after the first on a page (see
    _md_count) gets its own id prefix, so two converted sections never repeat an id."""
    if not text.strip():
        return ''
    _md_count[0] += 1
    prefix = [f'--id-prefix=s{_md_count[0]}-'] if _md_count[0] > 1 else []
    out = subprocess.run(['pandoc', '-f', 'gfm-raw_html', '-t', 'html5', '--wrap=none'] + prefix, input=text,
                         capture_output=True, text=True, check=True).stdout
    out = re.sub(r'\s(?:href|src)="\s*(?:javascript|vbscript|data|file):[^"]*"', '', out, flags=re.I)
    # links into the repository are relative: point them at GitHub
    out = re.sub(r'href="(?!https?:|#|/|mailto:)([^"]+)"', lambda m: f'href="{REPO}/blob/main/{m.group(1)}"', out)
    return focusable_pre(out)


def focusable_pre(html_text):
    """Code blocks scroll sideways on phones; tabindex lets keyboard users scroll them (WCAG 2.1.1)."""
    return re.sub(r'<pre(?![^>]*tabindex)', '<pre tabindex="0" aria-label="Code"', html_text)


def readme_sections(machine):
    """The README's level-2 sections, {title: markdown}."""
    path = os.path.join(PLUGINS, machine, 'README.md')
    if not os.path.isfile(path):
        return {}
    sections, title = {}, None
    for line in open(path, encoding='utf-8', errors='replace'):
        m = re.match(r'^## (.+?)\s*$', line)
        if m:
            title = m.group(1)
            sections[title] = ''
        elif title:
            sections[title] += line
    return sections


def safe_image(slug, rel):
    """The screenshot docs/images/<rel>, refused unless it is a plain PNG or JPEG file
    inside docs/images (no traversal, no symlink, bounded size)."""
    src = os.path.join(DOC_IMAGES, rel)
    real = os.path.realpath(src)
    if (not IMG_RX.match(rel) or '..' in rel.split('/') or os.path.islink(src)
            or not real.startswith(os.path.realpath(DOC_IMAGES) + os.sep)):
        raise SystemExit(f'build refused: {slug}.md uses an unsafe image path {rel!r}')
    if not os.path.isfile(real):
        raise SystemExit(f'build refused: {slug}.md uses missing image {rel}')
    if os.path.getsize(real) > IMG_MAX:
        raise SystemExit(f'build refused: {slug}.md image {rel} is over {IMG_MAX // 1048576} MB')
    return real


def webp(src, dst):
    """Served as WebP (quality 82): about a fifth of the PNG size, same look. Cached by
    the source's digest, so an unchanged screenshot is not re-encoded every build."""
    digest = hashlib.sha256(open(src, 'rb').read()).hexdigest()
    cached = os.path.join(HERE, '.cache', 'img', digest + '.webp')
    if not os.path.isfile(cached):
        from PIL import Image
        os.makedirs(os.path.dirname(cached), exist_ok=True)
        tmp = cached + f'.{os.getpid()}.tmp'
        with Image.open(src) as im:
            im.save(tmp, 'WEBP', quality=82, method=6)
        os.replace(tmp, cached)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copyfile(cached, dst)


def content_html(slug):
    """Hand-written page content (content/<slug>.md), copying the screenshots it uses."""
    path = os.path.join(CONTENT, slug + '.md')
    if not os.path.isfile(path):
        return ''
    text = open(path, encoding='utf-8').read()
    for rel in re.findall(r'\(/img/([^)]+)\)', text):
        webp(safe_image(slug, rel), out_path('img', os.path.splitext(rel)[0] + '.webp'))
    html_out = md_html(text)

    def sized(m):
        # width/height reserve the space, so the page does not jump as lazy images arrive
        src = re.search(r'src="/img/([^"]+)"', m.group(0))
        attrs = ' loading="lazy"'
        if src:
            with open(safe_image(slug, unquote(src.group(1))), 'rb') as f:
                head = f.read(24)
            if head[:8] == b'\x89PNG\r\n\x1a\n':
                attrs += f' width="{int.from_bytes(head[16:20], "big")}" height="{int.from_bytes(head[20:24], "big")}"'
        tag = re.sub(r'(src="/img/[^"]+)\.(?:png|jpe?g)"', r'\1.webp"', m.group(0))
        return '<img' + attrs + tag[4:]
    html_out = re.sub(r'<img [^>]*>', sized, html_out)
    return html_out


def out_path(*parts):
    """A path inside the staging folder; anything that would land outside refuses."""
    path = os.path.realpath(os.path.join(OUT, *parts))
    if not path.startswith(os.path.realpath(OUT) + os.sep):
        raise SystemExit(f'build refused: output path {"/".join(parts)!r} leaves the site folder')
    return path


def write(text, *parts):
    path = out_path(*parts)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(text)


# Readable slugs where the package name would give a poor one. The collections
# procedures plugin's package name is never shown as text on these pages.
SLUGS = {'ahg3DModelPlugin': '3d-model', 'ahgSpectrumPlugin': 'collections-procedures'}
HIDE_PACKAGE = {'ahgSpectrumPlugin'}

# AHG palette (theahg.co.za): gold primary, green as background, cream on green.
CSS = """
:root{--gold:#E1B34F;--green:#10373E;--cream:#F2EDE6;--body:#262626;--link:#653332;--muted:#55656a}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;font:17px/1.6 Arial,Helvetica,sans-serif;color:var(--body);background:#fff}
a{color:var(--link)}a:hover{text-decoration:none}
code{font-size:15px;background:var(--cream);padding:1px 5px;border-radius:3px}
.wrap{max-width:1080px;margin:0 auto;padding:0 16px}
header.top{background:var(--green);color:var(--cream)}
header.top .wrap{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:14px 16px;flex-wrap:wrap}
header.top a{color:var(--cream);text-decoration:none}
header.top .brand{font-weight:bold;color:var(--gold)}
header.top nav a{margin-left:18px}
.hero{background:var(--green);color:var(--cream);padding:56px 0 64px}
.hero h1{color:var(--gold);font-size:40px;line-height:1.15;margin:0 0 16px}
.hero p{font-size:20px;max-width:760px;margin:0 0 26px}
.btn{display:inline-block;background:var(--gold);color:var(--green);padding:12px 22px;border-radius:4px;font-weight:bold;text-decoration:none;margin:0 10px 10px 0}
.btn.ghost{background:transparent;color:var(--cream);border:2px solid var(--gold)}
main section{padding:44px 0;border-bottom:1px solid #e6e2da}
h2,main h1{color:var(--green);font-size:28px;line-height:1.25;margin:0 0 14px}
h3{color:var(--green);font-size:19px;margin:0 0 6px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:18px}
.card{border:1px solid #ddd6ca;border-top:4px solid var(--gold);padding:18px;border-radius:4px;background:#fff}
.card p{margin:0 0 10px}.card .by{font-size:15px;color:var(--muted)}
.tag{display:inline-block;font-size:14px;background:var(--cream);border-radius:3px;padding:1px 8px;margin:2px 4px 2px 0}
table{border-collapse:collapse;width:100%;margin:12px 0}
th,td{border:1px solid #ddd6ca;padding:8px 10px;text-align:left;vertical-align:top}
th{background:var(--green);color:#fff;font-weight:bold;width:150px}
.cat h2{margin-top:32px;font-size:23px}
.plugin-list{columns:2 300px;padding-left:20px}.plugin-list li{margin:0 0 8px;break-inside:avoid}
footer{background:var(--green);color:var(--cream);padding:28px 0;font-size:15px}footer a{color:var(--gold)}
.crumb{font-size:15px;margin:0 0 14px}
.detail h2{font-size:22px;margin:28px 0 10px}
.detail img{max-width:100%;height:auto;border:1px solid #ddd6ca;border-radius:4px;margin:6px 0}
.detail pre{background:var(--cream);padding:10px 12px;overflow-x:auto;font-size:14px;border-radius:4px}
.detail pre code{background:none;padding:0}
.filters{display:flex;flex-wrap:wrap;gap:10px;margin:14px 0 6px}
.filters label{display:flex;flex-direction:column;font-size:14px;color:var(--muted);gap:2px}
.filters input,.filters select{font:16px Arial,sans-serif;padding:7px 9px;border:1px solid #bdb5a6;border-radius:4px;min-width:200px}
.filters input:focus,.filters select:focus,a:focus{outline:3px solid var(--gold);outline-offset:2px}
.badge{display:inline-block;font-size:13px;border-radius:3px;padding:0 6px;margin-left:6px;background:var(--cream);color:var(--green)}
#count{font-weight:bold}
@media(max-width:600px){.hero{padding:40px 0 44px}.hero h1{font-size:30px}.hero p{font-size:18px}
header.top nav a{margin:0 14px 0 0}th{width:auto}}
"""


def no_long_dashes(text):
    """House style: plain hyphens only, whatever the source READMEs use."""
    text = re.sub(r'\s*\u2014\s*', ' - ', text)
    return text.replace('\u2013', '-').replace('&mdash;', ' - ').replace('&ndash;', '-')


def page(title, description, path, body, jsonld=None):
    return no_long_dashes(_page(title, description, path, body, jsonld))


def _page(title, description, path, body, jsonld=None):
    url = SITE + path
    # JSON-LD inside <script>: escape <, > and & so no value can close the element.
    ld_json = json.dumps(jsonld, ensure_ascii=False, sort_keys=True).replace('<', '\\u003c').replace('>', '\\u003e').replace('&', '\\u0026') if jsonld else ''
    ld = f'<script type="application/ld+json">{ld_json}</script>' if jsonld else ''
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(description)}"><link rel="canonical" href="{url}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(description)}">
<meta property="og:url" content="{url}"><meta property="og:type" content="website">
<link rel="stylesheet" href="/style.css">{ld}</head><body>
<header class="top"><div class="wrap"><a class="brand" href="/">AHG Extensions for AtoM</a>
<nav><a href="/#capabilities">Capabilities</a><a href="/plugins/">Plugins</a><a href="{DEMO}">Live demo</a><a href="/#contact">Contact</a></nav></div></header>
{body}
<footer><div class="wrap">AHG Extensions for AtoM were developed by <a href="https://plainsailingisystems.co.za/">Plain Sailing Information Systems</a> and are offered by <a href="https://theahg.co.za">The Archive and Heritage Group (Pty) Ltd</a>, South Africa. The software is open source under AGPL-3.0-or-later (<a href="{REPO}">source code</a>); the <a href="{DOCS}">documentation</a> is licensed under <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>.</div></footer>
</body></html>
"""


def inline_md(text):
    """Escaped HTML for one line of README markdown: bold and code kept, links
    kept only when absolute (relative ones point into the repository)."""
    out = e(text)
    out = re.sub(r'\[([^\]]+)\]\((https?://[^)]+)\)', r'<a href="\2">\1</a>', out)
    out = re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', out)
    out = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', out)
    return re.sub(r'`([^`]+)`', r'<code>\1</code>', out)


def readme_summary(machine):
    """The README's opening paragraphs and its Features list, as HTML."""
    path = os.path.join(PLUGINS, machine, 'README.md')
    if not os.path.isfile(path):
        return ''
    lines = open(path, encoding='utf-8', errors='replace').read().splitlines()
    intro, i = [], 0
    while i < len(lines) and not lines[i].startswith('# '):
        i += 1
    for line in lines[i + 1:]:
        if line.startswith('#'):
            break
        t = line.strip()
        if t and not t.startswith(('|', '**Current version', '>', '!', '<')):
            intro.append(t)
    # Shorten the text, not the HTML: cutting the HTML could end inside a tag and break
    # the rest of the page (the Installation anchor vanished for ahgDiscussionPlugin).
    text = ' '.join(intro)
    if len(text) > 1200:
        text = text[:1200].rsplit(' ', 1)[0].rstrip(' -,;:') + ' ...'
    paras = text.split('  ')
    html_out = ''.join(f'<p>{inline_md(x.strip())}</p>' for x in paras if x.strip())
    feats, on = [], False
    for line in lines:
        if re.match(r'^##\s+(Key\s+)?Features\b', line, re.I):
            on = True
            continue
        if on and line.startswith('## '):
            break
        if on and re.match(r'^\s*[-*]\s+', line):
            feats.append(re.sub(r'^\s*[-*]\s+', '', line).strip())
    if feats:
        html_out += '<h2>Features</h2><ul>' + ''.join(f'<li>{inline_md(f)}</li>' for f in feats[:15]) + '</ul>'
    return html_out


def _no_duplicate_keys(pairs):
    keys = [k for k, _ in pairs]
    dup = sorted({k for k in keys if keys.count(k) > 1})
    if dup:
        raise ValueError('duplicate key ' + ', '.join(dup))
    return dict(pairs)


def slug_for(machine):
    base = re.sub(r'^ahg', '', machine.replace('Plugin', ''))
    return SLUGS.get(machine) or re.sub(r'(?<=[a-z0-9])(?=[A-Z])|(?<=[A-Z])(?=[A-Z][a-z])', '-', base).lower()


def load_plugins():
    """(components, load problems). Every ahg*/extension.json on disk, plus a generated
    component (components.json) whose manifest is absent, as in a clean clone. A manifest
    that does not parse, or repeats a key, is a problem, never silently skipped."""
    out, problems = [], []
    for f in sorted(glob.glob(os.path.join(PLUGINS, '*', 'extension.json'))):
        folder = os.path.basename(os.path.dirname(f))
        try:
            with open(f, encoding='utf-8') as fh:
                d = json.load(fh, object_pairs_hook=_no_duplicate_keys)
        except (OSError, ValueError) as ex:
            problems.append(f'{folder}/extension.json does not load: {ex}')
            continue
        if not isinstance(d, dict):
            problems.append(f'{folder}/extension.json is not a JSON object')
            continue
        machine = d.get('machine_name') or folder
        if machine != folder:
            problems.append(f'{folder}: machine_name {machine!r} does not match its folder')
        d['machine_name'] = machine
        out.append(d)
    on_disk = {p['machine_name'] for p in out}
    for machine, record in sorted(GENERATED.items()):
        if machine not in on_disk:
            out.append(dict(record))
    for p in out:
        p['slug'] = slug_for(p['machine_name']) if isinstance(p['machine_name'], str) else ''
    return sorted(out, key=lambda p: str(p['machine_name'])), problems


def packaged():
    """Plugins with a packaged download today: the release links on the
    downloads page, so the site never claims a package that does not exist."""
    path = os.path.join(PLUGINS, 'docs', 'plugins', 'README.md')
    text = open(path, encoding='utf-8').read() if os.path.isfile(path) else ''
    return set(re.findall(r'releases/tag/(ahg\w+Plugin)-v', text))


def evidence_for(machine):
    """The latest passing install run that names this plugin, or None."""
    runs = [r for r in EVIDENCE if machine in r['plugins'] and r['result'] == 'passed']
    return max(runs, key=lambda r: r['date']) if runs else None


def plugins_release():
    """(version, date) of the plugins checkout the site is built from: the version from
    version.json, the date from the last commit. Either may be None outside a git clone."""
    version = date = None
    try:
        version = json.load(open(os.path.join(PLUGINS, 'version.json'), encoding='utf-8')).get('version')
    except (OSError, ValueError):
        pass
    try:
        date = subprocess.run(['git', '-C', PLUGINS, 'log', '-1', '--format=%cs'], capture_output=True,
                              text=True, timeout=20).stdout.strip() or None
    except (OSError, subprocess.SubprocessError):
        pass
    return version, date


# Catalogue filter. The full list is plain HTML; without JavaScript nothing is hidden.
FILTER_JS = """<script>
(function(){var q=document.getElementById('q'),c=document.getElementById('cat'),s=document.getElementById('status'),i=document.getElementById('install');
var items=[].slice.call(document.querySelectorAll('#catalogue li')),groups=[].slice.call(document.querySelectorAll('#catalogue .cat'));
function run(){var t=q.value.trim().toLowerCase(),n=0;items.forEach(function(li){var ok=(!t||t.split(/\\s+/).every(function(w){return (' '+li.dataset.text).indexOf(' '+w)>-1;}))&&(!c.value||li.dataset.cat===c.value)&&(!s.value||li.dataset.status===s.value)&&(!i.value||li.dataset.install===i.value);li.hidden=!ok;if(ok)n++;});
groups.forEach(function(g){g.hidden=!g.querySelector('li:not([hidden])');});document.getElementById('count').textContent=n;document.getElementById('none').hidden=n>0;
var u=new URLSearchParams();if(t)u.set('q',t);if(c.value)u.set('group',c.value);if(s.value)u.set('status',s.value);if(i.value)u.set('install',i.value);history.replaceState(null,'',u.toString()?'?'+u:location.pathname);}
var p=new URLSearchParams(location.search);q.value=p.get('q')||'';c.value=p.get('group')||'';s.value=p.get('status')||'';i.value=p.get('install')||'';
[q,c,s,i].forEach(function(el){el.addEventListener('input',run);el.addEventListener('change',run);});run();})();
</script>"""


def check(plugins, load_problems, bundles):
    """Refuse to publish a catalogue with gaps a visitor would notice, or claims the
    data does not support."""
    problems, seen, machines = list(load_problems), {}, {}
    names = {p['machine_name'] for p in plugins}
    for run in EVIDENCE:
        if not run.get('plugins_version') or not re.match(r'^\d{4}-\d{2}-\d{2}$', run.get('date', '')):
            problems.append(f'evidence run {run.get("id")}: needs a date and the plugins release it ran on')
    for m, r in RETIRED.items():
        if m in names:
            problems.append(f'{m}: listed as retired in components.json but still has a manifest')
        if r.get('merged_into') not in names:
            problems.append(f'{m}: retired into {r.get("merged_into")}, which has no manifest')
        if not SLUG_RX.match(r.get('slug', '')) or r['slug'] in RESERVED_SLUGS:
            problems.append(f'{m}: retired slug {r.get("slug")!r} is not safe')
    for p in plugins:
        m = p['machine_name']
        if not isinstance(m, str) or not MACHINE_RX.match(m):
            problems.append(f'{m!r}: machine_name must match {MACHINE_RX.pattern}')
            continue
        if m in machines:
            problems.append(f'{m}: appears twice')
        machines[m] = p
        if not SLUG_RX.match(p['slug']) or p['slug'] in RESERVED_SLUGS:
            problems.append(f'{m}: page address {p["slug"]!r} is not a safe slug')
        if p['slug'] in seen:
            problems.append(f'{m}: slug {p["slug"]} also used by {seen[p["slug"]]}')
        seen[p['slug']] = m
        generated = m in GENERATED
        if generated:
            for field in ('name', 'category', 'license', 'status', 'tested_at'):
                if p.get(field) != GENERATED[m].get(field):
                    problems.append(f'{m}: generated manifest {field} {p.get(field)!r} differs from components.json '
                                    f'{GENERATED[m].get(field)!r}')
        for field in ('license', 'description') + (() if generated else ('version',)):
            if not p.get(field):
                problems.append(f'{m}: no {field} in extension.json')
        if p.get('version') and not SEMVER_RX.match(str(p['version'])):
            problems.append(f'{m}: version {p["version"]!r} is not x.y.z')
        if p.get('license') and p['license'] != LICENCE:
            problems.append(f'{m}: licence {p["license"]} is not {LICENCE}')
        if p.get('category') not in CATEGORY_LABELS:
            problems.append(f'{m}: category {p.get("category")!r} is not one of the catalogue groups')
        status = p.get('status')
        if status not in STATUS:
            problems.append(f'{m}: status {status!r} is not one of {", ".join(STATUS)}')
        if (status == 'packaged') != (m in bundles):
            problems.append(f'{m}: status {status!r} but the downloads page '
                            + ('has a release for it' if m in bundles else 'has no release for it'))
        run = evidence_for(m)
        if status == 'tested' and not run:
            problems.append(f'{m}: status tested but no evidence run in components.json names it')
        if p.get('tested_at'):
            if not re.match(r'^\d{4}-\d{2}-\d{2}$', str(p['tested_at'])):
                problems.append(f'{m}: tested_at {p["tested_at"]!r} is not a date')
            elif not run or run['date'] != p['tested_at']:
                problems.append(f'{m}: tested_at {p["tested_at"]} has no matching evidence run in components.json')
        elif run:
            problems.append(f'{m}: named in evidence run {run["id"]} but has no tested_at')
        deps = p.get('dependencies') or []
        if not isinstance(deps, list) or not all(isinstance(d, str) for d in deps):
            problems.append(f'{m}: dependencies must be a list of names')
            continue
        for d in deps:
            if MACHINE_RX.match(d):
                if d not in names:
                    problems.append(f'{m}: depends on {d}, which has no manifest')
            elif not COMPOSER_RX.match(d):
                problems.append(f'{m}: dependency {d!r} is neither a plugin nor a Composer package')
    for b in sorted(bundles - names):
        problems.append(f'downloads page offers {b}, which has no manifest')
    problems += dependency_cycles(machines)
    if problems:
        raise SystemExit('build refused:\n  ' + '\n  '.join(problems))
    # The README total is the plugins repository's own prose: report a drift, never build from it.
    total = re.search(r'^Totals: (\d+) plugins', open(os.path.join(PLUGINS, 'README.md'), encoding='utf-8').read(), re.M)
    if total and int(total.group(1)) != len(plugins):
        print(f'note: atom-ahg-plugins README says {total.group(1)} plugins; the manifests give {len(plugins)} '
              '(the site uses the manifests)', file=sys.stderr)


def dependency_cycles(machines):
    problems, state = [], {}

    def visit(m, trail):
        if state.get(m) == 'done':
            return
        if state.get(m) == 'open':
            problems.append('dependency cycle: ' + ' -> '.join(trail[trail.index(m):] + [m]))
            return
        state[m] = 'open'
        for d in machines.get(m, {}).get('dependencies') or []:
            if d in machines:
                visit(d, trail + [m])
        state[m] = 'done'
    for m in sorted(machines):
        visit(m, [])
    return problems


def generate_catalog(existing, plugins):
    """catalog.json from the manifests: same identities, versions, categories and status.
    Group membership, 'requires' (when a manifest has none) and the locked/required
    flags carry over from the existing file; plugins new to it join 'official'."""
    old = {p['name']: (group, p) for group, entries in existing.get('plugins', {}).items() for p in entries}
    groups = {g: [] for g in existing.get('plugins', {}) or {'core': [], 'official': []}}
    for p in plugins:
        m = p['machine_name']
        group, prev = old.get(m, ('official', {}))
        # A generated component is described by components.json, so a clean clone and a
        # host with the generated manifest produce the same catalog.
        p = GENERATED.get(m, p)
        rec = {'name': m, 'title': p.get('name') or m, 'description': p.get('description', ''),
               'category': p.get('category'), 'type': 'generated' if m in GENERATED else 'source',
               'status': p.get('status')}
        if m in GENERATED:
            rec['generated_from'] = GENERATED[m]['generated_from']
        else:
            rec['version'] = str(p['version'])
        rec['license'] = p.get('license')
        requires = p.get('requires') if isinstance(p.get('requires'), dict) else prev.get('requires')
        if requires:
            rec['requires'] = requires
        if p.get('dependencies'):
            rec['dependencies'] = list(p['dependencies'])
        if isinstance(p.get('tables'), list):
            rec['tables'] = len(p['tables'])
        if p.get('tested_at'):
            rec['tested_at'] = p['tested_at']
            rec['evidence'] = evidence_for(m)['id']
        for flag in ('locked', 'required'):
            if prev.get(flag):
                rec[flag] = prev[flag]
        groups.setdefault(group, []).append(rec)
    used = sorted({p.get('category') for p in plugins})
    cats = existing.get('categories', {})
    out = {k: v for k, v in existing.items() if k not in ('plugins', 'retired', 'categories', 'updated_at')}
    out['plugins'] = groups
    out['retired'] = [{'name': m, 'title': r['name'], 'merged_into': r['merged_into'], 'retired': r['retired']}
                      for m, r in sorted(RETIRED.items())]
    out['categories'] = {c: (cats[c].get('description') if isinstance(cats.get(c), dict) else cats.get(c)) or CATEGORY_LABELS[c]
                         for c in used}
    out['updated_at'] = plugins_release()[1] or existing.get('updated_at')
    return out


def catalog_diff(existing, expected):
    """Readable differences in identities, versions, categories and status."""
    def flat(doc):
        return {p['name']: p for entries in doc.get('plugins', {}).values() for p in entries}
    a, b = flat(existing), flat(expected)
    lines = [f'{m}: in catalog.json, no manifest' for m in sorted(set(a) - set(b))]
    lines += [f'{m}: manifest, not in catalog.json' for m in sorted(set(b) - set(a))]
    for m in sorted(set(a) & set(b)):
        for field in ('version', 'category', 'status', 'type', 'tested_at'):
            if a[m].get(field) != b[m].get(field):
                lines.append(f'{m}: {field} {a[m].get(field)!r} in catalog.json, {b[m].get(field)!r} in the manifest')
    if not lines:
        lines = ['other fields differ (title, description, dependencies, tables, retired or categories)']
    return lines


def sync_catalog(plugins, write_it):
    """None when catalog.json matches the manifests; with write_it, the regenerated
    document to write; otherwise the build refuses with the difference."""
    existing = json.load(open(CATALOG, encoding='utf-8')) if os.path.isfile(CATALOG) else {}
    expected = generate_catalog(existing, plugins)
    keys = ('plugins', 'retired', 'categories')
    if all(existing.get(k) == expected.get(k) for k in keys):
        return None
    if write_it:
        return expected  # written once the site has passed its checks
    diff = catalog_diff(existing, expected)
    raise SystemExit('build refused: catalog.json does not match the manifests '
                     '(run with --write-catalog and commit the result):\n  ' + '\n  '.join(diff[:40])
                     + (f'\n  ... and {len(diff) - 40} more' if len(diff) > 40 else ''))


class _Refs(HTMLParser):
    """Every id, and every href, src, srcset and refresh target, in one page."""
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids, self.refs = [], []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get('id'):
            self.ids.append(a['id'])
        for k in ('href', 'src'):
            if a.get(k) is not None:
                self.refs.append(a[k])
        for part in (a.get('srcset') or '').split(','):
            if part.strip():
                self.refs.append(part.strip().split()[0])
        if tag == 'meta' and (a.get('http-equiv') or '').lower() == 'refresh':
            m = re.search(r'url=(.+)$', a.get('content') or '', re.I)
            if m:
                self.refs.append(m.group(1).strip())


def check_site(root):
    """Every internal link, image and #anchor in the built site must resolve: root,
    relative and same-site absolute URLs alike. Ids must be unique on a page, and no
    link may use an active scheme. Sitemap entries must be pages that exist."""
    problems, pages = [], {}
    site_host = urlsplit(SITE).netloc
    for path in sorted(glob.glob(os.path.join(root, '**', '*.html'), recursive=True)):
        rel = '/' + os.path.relpath(path, root).replace(os.sep, '/')
        parser = _Refs()
        parser.feed(open(path, encoding='utf-8').read())
        pages[rel] = parser
        dups = sorted({i for i in parser.ids if parser.ids.count(i) > 1})
        if dups:
            problems.append(f'{rel}: duplicate id {", ".join(dups)}')

    def resolve(rel, ref):
        u = urlsplit(ref)
        scheme = u.scheme.lower()
        if scheme in ('javascript', 'vbscript', 'data', 'file'):
            return 'unsafe', None
        if scheme in ('mailto', 'tel') or (scheme in ('http', 'https', '') and u.netloc and u.netloc != site_host):
            return 'external', None
        if scheme not in ('http', 'https', ''):
            return 'unsafe', None
        path = unquote(u.path)
        if not path:
            target = rel
        else:
            target = posixpath.normpath(path if path.startswith('/') else posixpath.join(posixpath.dirname(rel), path))
            if target.startswith('..') or not target.startswith('/'):
                return 'outside', None
            if path.endswith('/'):
                target = target.rstrip('/') + '/index.html'
        return target, unquote(u.fragment)

    for rel, parser in pages.items():
        for ref in parser.refs:
            target, anchor = resolve(rel, ref)
            if target in ('unsafe', 'outside'):
                problems.append(f'{rel}: link {ref} is {"an active scheme" if target == "unsafe" else "outside the site"}')
            elif target == 'external':
                continue
            elif not os.path.isfile(os.path.join(root, target.lstrip('/'))):
                problems.append(f'{rel}: link to {ref} has no page')
            elif anchor and target.endswith('.html') and anchor not in pages.get(target, _Refs()).ids:
                problems.append(f'{rel}: link to {ref} has no #{anchor} on that page')
    sitemap = os.path.join(root, 'sitemap.xml')
    if os.path.isfile(sitemap):
        for loc in re.findall(r'<loc>([^<]+)</loc>', open(sitemap, encoding='utf-8').read()):
            target, _ = resolve('/', loc)
            if target in ('unsafe', 'outside', 'external') or not os.path.isfile(os.path.join(root, target.lstrip('/'))):
                problems.append(f'sitemap.xml: {loc} has no page')
    return problems


def http_status(url):
    """The HTTP status of url after redirects: HEAD first, then GET when a server
    refuses HEAD. A network failure is reported, never taken as success."""
    import urllib.error
    import urllib.request
    code = None
    for method in ('HEAD', 'GET'):
        req = urllib.request.Request(url, method=method, headers={'User-Agent': 'atom-extensions-build/1.1'})
        try:
            with urllib.request.urlopen(req, timeout=20) as r:
                code = r.status
        except urllib.error.HTTPError as ex:
            code = ex.code
        except (urllib.error.URLError, OSError) as ex:
            return f'network error: {getattr(ex, "reason", ex)}'
        if code not in (403, 405, 501):
            break
    return code


def check_external(plugins, bundles, flags):
    """Optional (--check-external): packaged downloads and walkthrough videos answer 200.
    This proves the pages exist, not that a release asset or its digest is right."""
    text = open(os.path.join(PLUGINS, 'docs', 'plugins', 'README.md'), encoding='utf-8').read()
    urls = [f'{REPO}/releases/tag/{t}' for t in sorted(set(re.findall(r'releases/tag/(ahg\w+Plugin-v[\w.]+)', text)))]
    urls += sorted({f['video'] for f in flags if f['video']})
    problems = []
    for u in urls:
        code = http_status(u)
        if code != 200:
            problems.append(f'{u}: {"HTTP " + str(code) if isinstance(code, int) else code}')
    return problems


def flagships():
    """The flagship table in the plugins README. A missing heading or a malformed row
    refuses the build rather than silently dropping a capability."""
    readme = open(os.path.join(PLUGINS, 'README.md'), encoding='utf-8').read()
    m = re.search(r'^## (\w+ flagship capabilities)\s*$', readme, re.M)
    if not m:
        raise SystemExit('build refused: README has no "## <N> flagship capabilities" table')
    block = readme[m.end():].split('\n## ', 1)[0]
    rows, problems = [], []
    table = [line.strip() for line in block.splitlines() if line.strip().startswith('|')]
    for line in table[2:]:  # after the header and separator rows
        cells = [c.strip() for c in line.strip('|').split('|')]
        if len(cells) != 4 or not re.match(r'^\*\*[^*]+\*\*$', cells[0]):
            problems.append(f'flagship row is not "| **Name** | what | plugins | video |": {line[:80]}')
            continue
        plugins = re.findall(r'\[([^\]]+)\]\((ahg\w+Plugin)/\)', cells[2])
        if not plugins:
            problems.append(f'flagship {cells[0]} names no plugin')
        rows.append({'name': cells[0].strip('*'), 'what': cells[1], 'plugins': plugins,
                     'video': (re.findall(r'\((https://youtu\.be/[\w-]+)\)', cells[3]) or [None])[0]})
    if problems:
        raise SystemExit('build refused:\n  ' + '\n  '.join(problems))
    return m.group(1), rows


def build(check_ext=False, write_catalog=False):
    """Write the whole site into the staging folder OUT and check it."""
    os.makedirs(out_path('plugins'))
    write(CSS.strip() + '\n', 'style.css')
    plugins, load_problems = load_plugins()
    bundles = packaged()
    check(plugins, load_problems, bundles)
    new_catalog = sync_catalog(plugins, write_catalog)
    services = code_services()
    by_machine = {p['machine_name']: p for p in plugins}
    flag_heading, flags = flagships()
    missing = [f'flagship {f["name"]}: {m} has no manifest' for f in flags for _, m in f['plugins'] if m not in by_machine]
    if missing:
        raise SystemExit('build refused:\n  ' + '\n  '.join(missing))
    release_version, release_date = plugins_release()
    foundations = [m for m in FOUNDATIONS if m in by_machine]
    features = len(plugins) - len(foundations)

    # Product page
    cards = []
    for f in flags:
        links = ', '.join(f'<a href="/plugins/{by_machine[m]["slug"]}.html">{e(label)}</a>'
                          for label, m in f['plugins'])
        video = f' <a href="{e(f["video"])}">Watch the walkthrough</a>.' if f['video'] else ''
        cards.append(f'<div class="card"><h3>{e(f["name"])}</h3><p>{e(f["what"])}</p>'
                     f'<p class="by">Plugins: {links}.{video}</p></div>')
    body = f"""<main><div class="hero"><div class="wrap">
<h1>AHG Extensions for AtoM</h1>
<p>Preservation, provenance, Records in Contexts, AI-assisted description, museum, library and digital asset workflows, rights and privacy, added to Access to Memory (AtoM) 2.10 as plugins. They are built to leave base AtoM as upstream ships it, and an institution installs only the capabilities it needs.</p>
<a class="btn" href="{DEMO}">Try the live demo</a><a class="btn ghost" href="/plugins/">Browse all {len(plugins)} plugins</a>
</div></div>
<section id="capabilities"><div class="wrap">
<h2>{e(flag_heading)}</h2>
<p>Each is a family of plugins rather than a single module. Most have a short walkthrough recorded on the live demo.</p>
<div class="grid">{''.join(cards)}</div>
</div></section>
<section><div class="wrap">
<h2>Not a fork of AtoM</h2>
<p>AtoM is installed and updated as normal. The extensions sit beside it: a shared framework, <code>atom-framework</code>, and the plugins, <code>atom-ahg-plugins</code>. Each plugin is switched on or off from the administration screens. The plugins are designed not to edit AtoM's own code, and the installer leaves base AtoM unchanged by default, so upstream upgrades stay open to you. A before-and-after comparison of the AtoM code tree is not yet part of every release check: install on a staging copy first.</p>
</div></section>
<section><div class="wrap">
<h2>Who it is for</h2>
<div class="grid">
<div class="card"><h3>Archives</h3><p>ISAD(G), RAD, DACS and Dublin Core description. OAIS ingest with SIP, AIP and DIP packages. Fixity, format identification and PREMIS events. Records in Contexts.</p></div>
<div class="card"><h3>Museums and galleries</h3><p>Object cataloguing to museum standards, collections procedures run as workflows, condition checks, provenance, loans, exhibitions, and heritage asset accounting under GRAP 103 and IPSAS 45.</p></div>
<div class="card"><h3>Libraries</h3><p>Cataloguing with ISBN lookup, copies and barcodes, circulation with holds and fines, and a public catalogue, on the same platform as the archive.</p></div>
<div class="card"><h3>Public bodies and regulated institutions</h3><p>Tools that support POPIA, GDPR and other privacy obligations, security classification, embargoes, audit trails and retention rules, inside the catalogue rather than beside it. They help an institution meet its obligations; they do not certify compliance.</p></div>
</div></div></section>
<section><div class="wrap">
<h2>Learn it</h2>
<p>Training videos take you through the research portal, compliance and rights, museum collections, digital preservation and discovery, step by step, each with a written guide. Watch them on the <a href="{YOUTUBE}">AHG YouTube channel</a> and read the guides in the <a href="{DOCS}">documentation</a>.</p>
</div></section>
<section id="releases"><div class="wrap">
<h2>How releases work</h2>
<p>Fixes are released as soon as they are tested. New features arrive together in a minor release every three months, and a minor release must not break a running site. A new major version comes only with a big new addition, and anything that could break a site waits for it, announced at least six months ahead.</p>
<p>The next release is the <strong>AHG Extensions for AtoM, March 2027 release</strong>: plugins 4.0.0 with framework 3.0.0. The first minor after it, 4.1.0, is planned for the end of June 2027. See the <a href="{ROADMAP}">roadmap and progress</a>.</p>
</div></section>
<section id="contact"><div class="wrap">
<h2>Installation, hosting and support</h2>
<p>The software is free and open source. The Archive and Heritage Group offers the services around it: installation, hosting, migration of existing AtoM catalogues, staff training and support in production. None of them is required to use the plugins.</p>
<ul>
<li>Email <a href="mailto:{SUPPORT_EMAIL}">{SUPPORT_EMAIL}</a> with your institution, your AtoM version and the extensions you are interested in.</li>
<li>Message us on <a href="{WHATSAPP}">WhatsApp</a>.</li>
<li>Existing clients: log a call in <a href="{CALLHUB}">CallHub</a>.</li>
</ul>
<p>Packaged downloads and install steps are on the <a href="{DOWNLOADS}">downloads page</a>. Install on a staging copy first, with a backup.</p>
</div></section>
</main>"""
    ld = {'@context': 'https://schema.org', '@type': 'SoftwareApplication', 'name': 'AHG Extensions for AtoM',
          'applicationCategory': 'BusinessApplication', 'operatingSystem': 'Linux',
          'description': 'Plugins that extend Access to Memory (AtoM) 2.10 into a GLAM platform: preservation, provenance, Records in Contexts, AI-assisted description, museum, library and DAM workflows, rights and privacy.',
          'license': 'https://www.gnu.org/licenses/agpl-3.0.html', 'url': SITE + '/',
          'author': {'@type': 'Organization', 'name': 'Plain Sailing Information Systems', 'url': 'https://plainsailingisystems.co.za/'},
          'provider': {'@type': 'Organization', 'name': 'The Archive and Heritage Group (Pty) Ltd', 'url': 'https://theahg.co.za'},
          'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'ZAR'}}
    write(page(
        'AHG Extensions for AtoM: preservation, museum, library and AI plugins for Access to Memory',
        'Plugins that extend AtoM 2.10 with preservation, provenance, Records in Contexts, AI-assisted description, museum, library and DAM workflows, rights and privacy, designed to leave base AtoM unchanged.',
        '/', body, ld), 'index.html')

    # Catalogue index
    groups = {}
    for p in plugins:
        label = CATEGORY_LABELS.get(p.get('category', ''), (p.get('category') or 'Other').replace('-', ' ').capitalize())
        groups.setdefault(label, []).append(p)
    sections = []
    for label in sorted(groups):
        items = ''.join(
            f'<li data-cat="{e(label)}" data-status="{e(p.get("status") or "unknown")}" '
            f'data-install="{"packaged" if p["machine_name"] in bundles else "source"}" '
            f'data-text="{e(re.sub(r"[^a-z0-9]+", " ", ((p.get("name") or "") + " " + p.get("description", "") + " " + p["machine_name"]).lower()).strip())}">'
            f'<a href="/plugins/{p["slug"]}.html">{e(p.get("name") or p["machine_name"])}</a>'
            f'{"<span class=badge>packaged</span>" if p["machine_name"] in bundles else ""}: {e(p.get("description", ""))}</li>'
            for p in sorted(groups[label], key=lambda x: (x.get('name') or '').lower()))
        sections.append(f'<div class="cat"><h2>{e(label)}</h2><ul class="plugin-list">{items}</ul></div>')
    cat_opts = ''.join(f'<option>{e(l)}</option>' for l in sorted(groups))
    status_opts = ''.join(f'<option value="{k}">{e(v)}</option>' for k, v in STATUS_FILTER.items())
    filters = (f'<form class="filters" role="search" onsubmit="return false">'
               f'<label>Search<input id="q" type="search" placeholder="e.g. preservation, IIIF, POPIA" autocomplete="off"></label>'
               f'<label>Group<select id="cat"><option value="">All groups</option>{cat_opts}</select></label>'
               f'<label>Status<select id="status"><option value="">Any status</option>{status_opts}</select></label>'
               f'<label>Install<select id="install"><option value="">Any</option><option value="packaged">Packaged download</option><option value="source">From source</option></select></label>'
               f'</form><p aria-live="polite">Showing <span id="count">{len(plugins)}</span> of {len(plugins)} plugins.</p>')
    runs = sorted({r['id']: r for p in plugins for r in [evidence_for(p['machine_name'])] if r}.values(), key=lambda r: r['date'])
    evidence_text = ' '.join(
        f'{sum(1 for p in plugins if evidence_for(p["machine_name"]) is r)} components passed a {e(r["kind"])} run on '
        f'{datetime.date.fromisoformat(r["date"]).strftime("%-d %B %Y")} at plugins v{e(r["plugins_version"])}'
        + (f'; it has not been repeated on later releases' if r['plugins_version'] != release_version else '')
        + ('' if r.get('log_kept') else ', and its log was not kept') + '.' for r in runs)
    foundations_text = '; '.join(f'<a href="/plugins/{by_machine[m]["slug"]}.html">{e(by_machine[m].get("name") or m)}</a>, {e(why)}'
                                 for m, why in FOUNDATIONS.items() if m in by_machine)
    built_from = f' This list is built from plugins v{e(release_version)}.' if release_version else ''
    write(page(
        f'All {len(plugins)} AtoM plugins: AHG Extensions for AtoM catalogue',
        f'Every plugin in AHG Extensions for AtoM, grouped by what it does: {features} feature plugins and {len(foundations)} foundations for archives, museums, libraries and galleries running AtoM 2.10.',
        '/plugins/',
        f'<main><section><div class="wrap"><p class="crumb"><a href="/">Home</a> / Plugins</p><h1>All {len(plugins)} plugins</h1>'
        f'<p>Grouped by what they do. Each page gives the plugin\'s purpose, what it depends on, and where its source and documentation are.</p>'
        f'<p>{features} of the {len(plugins)} are feature plugins. {len(foundations)} are foundations rather than features: {foundations_text}. You install them because the other plugins need them, not for what they do alone.{built_from}</p>'
        f'<p>{len(bundles - {"ahgRuntimePlugin"})} plugins are currently offered as <a href="{DOWNLOADS}">packaged downloads</a> with installers, together with the shared runtime. Additional plugins can be installed from source. '
        f'{evidence_text} Other plugins have no recorded install evidence on this site, which is not the same as a known fault. '
        f'The plugins state AtoM 2.9 and 2.10 as targets; the recorded evidence does not name an AtoM version, so neither is shown as verified here. '
        f'Each plugin page shows its status: consult it, and the plugin\'s documentation, before deployment.</p>'
        f'{filters}<div id="catalogue">{"".join(sections)}</div><p id="none" hidden>No plugin matches. Clear a filter to see more.</p></div></section></main>{FILTER_JS}'),
        'plugins', 'index.html')

    # One page per plugin
    for p in plugins:
        _md_count[0] = 0  # ids from the first converted section keep their plain names
        name = p.get('name') or p['machine_name']
        desc = p.get('description', '')
        cat = CATEGORY_LABELS.get(p.get('category', ''), p.get('category', ''))
        deps = ''.join(f'<span class="tag">{e(by_machine[d].get("name") or d) if d in by_machine else e(d)}</span>'
                       for d in p.get('dependencies', []))
        rows = [('Category', e(cat))]
        if p['machine_name'] not in HIDE_PACKAGE:
            rows.append(('Package', f'<code>{e(p["machine_name"])}</code>'))
        if p.get('version'):
            rows.append(('Version', e(str(p['version']))))
        elif p['machine_name'] in GENERATED:
            rows.append(('Version', 'Generated from ' + e(GENERATED[p['machine_name']]['generated_from']) + ' when packaged'))
        status = STATUS[p['status']]
        run = evidence_for(p['machine_name'])
        if run:
            when = datetime.date.fromisoformat(run['date']).strftime('%-d %B %Y')
            status += (f'. Passed a {e(run["kind"])} run on {when} at plugins v{e(run["plugins_version"])}'
                       f' (evidence {e(run["id"])})'
                       + ('; not repeated on later releases.' if run['plugins_version'] != release_version else '.'))
        elif p['status'] in ('packaged', 'tested', 'source'):
            status += '. No recorded clean-database install.'
        rows.append(('Status', status))
        if deps:
            rows.append(('Requires', deps))
        optional = []
        for field in ('optional', 'optional_dependencies', 'suggests'):
            v = p.get(field) or []
            if isinstance(v, dict):  # {"extensions": [...]} or {"ahgXPlugin": "why"}
                v = v.get('extensions', []) if 'extensions' in v else list(v)
            optional += [o for o in v if isinstance(o, str) and re.match(r'^ahg\w+Plugin$', o)]
        optional = list(dict.fromkeys(optional))
        if optional:
            rows.append(('Works with', ''.join(f'<a class="tag" href="/plugins/{by_machine[o]["slug"]}.html">{e(by_machine[o].get("name") or o)}</a>' if o in by_machine else f'<span class="tag">{e(o)}</span>' for o in optional)))
        if services.get(p['machine_name']):
            rows.append(('External services', 'Can use, when installed: ' + ', '.join(e(x) for x in services[p['machine_name']])))
        if p.get('license'):
            rows.append(('Licence', e(p['license'])))
        if p['machine_name'] in bundles:
            rows.append(('Install', f'Packaged download with its own installer: see the <a href="{DOWNLOADS}">downloads page</a>'))
        else:
            rows.append(('Install', 'From the source repository: see <a href="#install">Installation</a> below. No packaged download yet.'))
        if p['machine_name'] in FOUNDATIONS:
            rows.append(('Role', 'Foundation: ' + e(FOUNDATIONS[p['machine_name']])))
        flag = next((f for f in flags if any(m == p['machine_name'] for _, m in f['plugins'])), None)
        flag_html = ''
        if flag:
            flag_html = f'<p>Part of the <a href="/#capabilities">{e(flag["name"])}</a> capability.'
            flag_html += (f' <a href="{e(flag["video"])}">Watch the walkthrough</a>.' if flag['video'] else '') + '</p>'
        table = ''.join(f'<tr><th scope="row">{k}</th><td>{v}</td></tr>' for k, v in rows)

        sec = readme_sections(p['machine_name'])
        extra = content_html(p['slug'])
        req = sec.get('Requirements', '')
        limits = sec.get('Not implemented', '')
        if p['machine_name'] in bundles:
            install = (f'<p>Download the bundle and the runtime from the <a href="{DOWNLOADS}">downloads page</a>, '
                       'then follow the bundle\'s INSTALL.md. In short, from the AtoM root, after a backup and on a staging copy first:</p>'
                       '<pre tabindex="0" aria-label="Code"><code>unzip ahgRuntimePlugin-&lt;version&gt;.zip -d plugins/\n'
                       f'unzip {e(p["machine_name"])}-&lt;version&gt;.zip -d plugins/\n'
                       f'php plugins/{e(p["machine_name"])}/bin/install-plugin-schema.php \\\n'
                       '    --database=&lt;database&gt; --user=&lt;user&gt; --password=&lt;password&gt;</code></pre>'
                       '<p>Then enable it in Admin &gt; Plugins, clear the cache and reload PHP.</p>')
        else:
            install = md_html(sec.get('Installation', '')) or f'<p>See the <a href="{REPO}/tree/main/{e(p["machine_name"])}">README on GitHub</a>.</p>'
        demo = DEMO_PAGES.get(p['machine_name'])
        if demo:
            demo_html = f'<p>See it on the live demo (sample data, no sign-in): <a href="{DEMO}{e(demo[0])}">{e(demo[1])}</a>.</p>'
        elif flag and flag['video']:
            demo_html = f'<p>This feature is for signed-in staff, so it is not open on the public demo. <a href="{e(flag["video"])}">Watch the walkthrough</a> instead.</p>'
        else:
            demo_html = '<p>This feature is for signed-in staff, so it is not open on the public demo.</p>'
        body = f"""<main><section><div class="wrap detail"><p class="crumb"><a href="/">Home</a> / <a href="/plugins/">Plugins</a> / {e(name)}</p>
<h1>{e(name)}</h1><p>{e(desc)}</p>{flag_html}
<table>{table}</table>
{extra or readme_summary(p['machine_name'])}
{('<h2>Requirements</h2>' + md_html(req)) if req.strip() else ''}
{('<h2>Known limits</h2>' + md_html(limits)) if limits.strip() else ''}
<h2 id="install">Installation</h2>{install}
<h2>Try it</h2>{demo_html}
<p><a href="{REPO}/tree/main/{e(p['machine_name'])}">Source and README on GitHub</a> &middot; Questions: <a href="mailto:{SUPPORT_EMAIL}">{SUPPORT_EMAIL}</a> or <a href="{WHATSAPP}">WhatsApp</a></p>
</div></section></main>"""
        write(page(
            f'{name}: AtoM plugin from AHG Extensions for AtoM',
            (desc or f'{name} plugin for AtoM 2.10')[:300], f'/plugins/{p["slug"]}.html', body),
            'plugins', p['slug'] + '.html')

    # Retired plugins keep their old address, pointing to where the feature lives now.
    for m, r in sorted(RETIRED.items()):
        target = f'/plugins/{by_machine[r["merged_into"]]["slug"]}.html'
        when = datetime.date.fromisoformat(r['retired']).strftime('%-d %B %Y')
        body = (f'<main><section><div class="wrap detail"><p class="crumb"><a href="/">Home</a> / <a href="/plugins/">Plugins</a> / {e(r["name"])}</p>'
                f'<h1>{e(r["name"])}</h1><p>{e(m)} was retired on {when}. {e(r.get("note", ""))} '
                f'See <a href="{target}">{e(by_machine[r["merged_into"]].get("name") or r["merged_into"])}</a>.</p></div></section></main>')
        write(page(f'{r["name"]}: retired, now part of another plugin', f'{r["name"]} was retired; the feature lives on in another plugin.',
                   f'/plugins/{r["slug"]}.html', body).replace(
                  '<meta charset="utf-8">', f'<meta charset="utf-8"><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url={target}">', 1
              ).replace(f'<link rel="canonical" href="{SITE}/plugins/{r["slug"]}.html">', f'<link rel="canonical" href="{SITE}{target}">', 1),
              'plugins', r['slug'] + '.html')

    # Sitemap and robots. lastmod is the plugins release date, not the build day, so an
    # unchanged release builds byte-identical output.
    lastmod = f'<lastmod>{release_date}</lastmod>' if release_date else ''
    urls = ['/', '/plugins/'] + [f'/plugins/{p["slug"]}.html' for p in plugins]
    write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          + ''.join(f'<url><loc>{SITE}{u}</loc>{lastmod}</url>\n' for u in urls) + '</urlset>\n', 'sitemap.xml')
    write(f'User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n', 'robots.txt')
    problems = check_site(OUT) + (check_external(plugins, bundles, flags) if check_ext else [])
    if problems:
        raise SystemExit('build refused, live site left unchanged:\n  ' + '\n  '.join(problems))
    if new_catalog:
        tmp = CATALOG + '.tmp'
        with open(tmp, 'w', encoding='utf-8') as f:
            f.write(json.dumps(new_catalog, indent=2, ensure_ascii=False) + '\n')
        os.replace(tmp, CATALOG)
        print(f'catalog.json regenerated from {len(plugins)} manifests', file=sys.stderr)
    return len(plugins), features, len(flags)


def _exchange(a, b):
    """Swap two paths in one step (Linux renameat2 RENAME_EXCHANGE). False if the
    kernel or filesystem cannot, so the caller falls back."""
    fn = getattr(ctypes.CDLL(None, use_errno=True), 'renameat2', None)
    if fn is None:
        return False
    return fn(-100, os.fsencode(a), -100, os.fsencode(b), 2) == 0  # AT_FDCWD, RENAME_EXCHANGE


def publish(stage):
    """Put the checked stage live. The live folder is replaced in a single rename
    exchange where the kernel allows it; the previous site is kept beside it as
    <out>.previous for rollback."""
    previous = OUT_FINAL + '.previous'
    if not os.path.lexists(OUT_FINAL):
        os.rename(stage, OUT_FINAL)
        return
    shutil.rmtree(previous, ignore_errors=True)
    if _exchange(stage, OUT_FINAL):
        os.rename(stage, previous)  # stage now holds the old site
        return
    os.rename(OUT_FINAL, previous)
    try:
        os.rename(stage, OUT_FINAL)
    except OSError:
        os.rename(previous, OUT_FINAL)
        raise


def safe_output():
    """AHG_SITE_OUT must stay inside landing/ or the temporary directory."""
    roots = [os.path.realpath(HERE), os.path.realpath(tempfile.gettempdir()), '/tmp']
    if not any(OUT_FINAL.startswith(r + os.sep) for r in roots):
        raise SystemExit(f'build refused: output {OUT_FINAL} is outside {HERE} and the temporary directory')


def main(argv):
    global OUT
    safe_output()
    parent, base = os.path.split(OUT_FINAL)
    os.makedirs(parent, exist_ok=True)
    with open(os.path.join(parent, '.' + base + '.lock'), 'w') as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise SystemExit('build refused: another build of this site is running')
        for stale in glob.glob(os.path.join(parent, '.' + base + '.stage-*')):
            shutil.rmtree(stale, ignore_errors=True)  # left by a killed build
        OUT = tempfile.mkdtemp(prefix='.' + base + '.stage-', dir=parent)
        os.chmod(OUT, 0o755)
        try:
            total, features, caps = build(check_ext='--check-external' in argv,
                                          write_catalog='--write-catalog' in argv)
            publish(OUT)
        finally:
            # Any refusal or error: drop the staging folder; the live site was never touched.
            shutil.rmtree(OUT, ignore_errors=True)
    print(f'built {total} plugin pages ({features} features), {caps} capabilities -> {OUT_FINAL}')


if __name__ == '__main__':
    main(sys.argv[1:])
