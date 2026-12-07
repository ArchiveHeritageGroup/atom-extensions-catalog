#!/usr/bin/env bash
set -euo pipefail

# Rewrite links to the four root documents after the docs reorganisation.
# Usage:
#   bin/docs-links-rewrite.sh --dry-run     (default: prints the changes, writes nothing)
#   bin/docs-links-rewrite.sh --apply
#
# Works from any working directory (the repository is found from this script's
# location, worktrees included). For each regular Markdown file under docs/:
#   - a link (NAME.md) or (NAME.md#anchor) is left alone when it already resolves
#     from that file's own folder;
#   - otherwise it is rewritten to the path of the moved document RELATIVE TO
#     THAT FILE'S FOLDER (so nested pages get ../technical/... and so on), and only
#     when the moved document exists.
# Symlinked files and folders are never followed or rewritten.

DRY_RUN=1
while [[ $# -gt 0 ]]; do
  case "$1" in
    --apply) DRY_RUN=0; shift ;;
    --dry-run) DRY_RUN=1; shift ;;
    *) echo "Unknown arg: $1" >&2; exit 2 ;;
  esac
done

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(git -C "$SCRIPT_DIR/.." rev-parse --show-toplevel 2>/dev/null)" || { echo "ERROR: not inside a git checkout" >&2; exit 1; }
cd "$ROOT"

if [[ ! -d docs || -L docs ]]; then
  echo "ERROR: docs/ not found (or is a symlink)." >&2
  exit 1
fi

DRY_RUN="$DRY_RUN" python3 - <<'PY'
import os, re, subprocess, sys

dry = os.environ["DRY_RUN"] == "1"
root = os.getcwd()
MOVED = {
    "ARCHITECTURE.md": "docs/technical/ARCHITECTURE.md",
    "INSTALLATION.md": "docs/install/INSTALLATION.md",
    "MEETING-NOTES.md": "docs/reference/MEETING-NOTES.md",
    "ROADMAP.md": "docs/reference/ROADMAP.md",
}
link = re.compile(r"\((%s)(#[^)\s]*)?\)" % "|".join(re.escape(k) for k in MOVED))

changed_files = 0
for dirpath, dirnames, filenames in os.walk("docs", followlinks=False):
    # never descend into symlinked folders
    dirnames[:] = sorted(d for d in dirnames if not os.path.islink(os.path.join(dirpath, d)))
    for name in sorted(filenames):
        if not name.endswith(".md"):
            continue
        path = os.path.join(dirpath, name)
        if os.path.islink(path) or not os.path.isfile(path):
            continue
        here = os.path.dirname(path)
        text = open(path, encoding="utf-8").read()

        def sub(m):
            target, anchor = m.group(1), m.group(2) or ""
            if os.path.isfile(os.path.join(here, target)):
                return m.group(0)          # already resolves from this folder
            moved = MOVED[target]
            if not os.path.isfile(moved):
                return m.group(0)          # nothing to point at
            rel = os.path.relpath(moved, here)
            print(("[DRY] " if dry else "") + "%s: (%s%s) -> (%s%s)" % (path, target, anchor, rel, anchor))
            return "(%s%s)" % (rel, anchor)

        new = link.sub(sub, text)
        if new != text:
            changed_files += 1
            if not dry:
                with open(path, "w", encoding="utf-8") as fh:
                    fh.write(new)
                subprocess.run(["git", "add", "--", path], check=False)

if dry:
    print("DRY RUN complete (%d file(s) would change). Re-run with: bin/docs-links-rewrite.sh --apply" % changed_files)
else:
    print("Apply complete (%d file(s) changed)." % changed_files)
PY
