#!/usr/bin/env bash
set -euo pipefail

# Organise atom-extensions-catalog docs into a consistent IA under /docs.
# Usage:
#   bin/docs-reorg.sh --dry-run        (default: prints the plan, changes nothing)
#   bin/docs-reorg.sh --apply
#   bin/docs-reorg.sh --apply --redirects   (also write "moved" stubs at the old root paths)
#
# Works from any working directory and in git worktrees (the repository is found
# from this script's location). Idempotent and conservative:
#   - a root document is moved only when its destination does not exist yet;
#     an existing destination is reported as a CONFLICT and nothing is moved;
#   - symlinks are never moved, followed or rewritten;
#   - section READMEs are created only when missing; existing (authored) READMEs
#     are never overwritten. The page index is kept between
#     <!-- auto-index:start --> and <!-- auto-index:end --> markers and only
#     refreshed in READMEs that carry those markers.
#   - redirect stubs are OFF by default (keeps the repository root clean).
# Exit status 3 when conflicts were found.

DRY_RUN=1
WRITE_REDIRECTS=0

while [[ $# -gt 0 ]]; do
  case "$1" in
    --apply) DRY_RUN=0; shift ;;
    --dry-run) DRY_RUN=1; shift ;;
    --redirects) WRITE_REDIRECTS=1; shift ;;
    --no-redirects) WRITE_REDIRECTS=0; shift ;;
    *) echo "Unknown arg: $1" >&2; exit 2 ;;
  esac
done

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(git -C "$SCRIPT_DIR/.." rev-parse --show-toplevel 2>/dev/null)" || { echo "ERROR: not inside a git checkout" >&2; exit 1; }
cd "$ROOT"

CONFLICTS=0
MOVED=()

mkdirp() {
  local d
  for d in "$@"; do
    [[ -d "$d" ]] && continue
    if [[ "$DRY_RUN" -eq 1 ]]; then echo "[DRY] mkdir -p $d"; else mkdir -p -- "$d"; fi
  done
}

gitmv() {
  local src="$1" dst="$2"
  [[ "$src" == "$dst" ]] && return 0
  [[ -e "$src" || -L "$src" ]] || return 0
  if [[ -L "$src" ]]; then
    echo "SKIP symlink (not moved): $src"
    return 0
  fi
  if [[ -e "$dst" || -L "$dst" ]]; then
    if grep -qF -- "This document moved to: [$dst]($dst)" "$src"; then
      echo "ALREADY MOVED: $src is a redirect stub for $dst"
      return 0
    fi
    echo "CONFLICT: $src -> $dst (destination exists; nothing moved, resolve by hand)"
    CONFLICTS=$((CONFLICTS + 1))
    return 0
  fi
  mkdirp "$(dirname -- "$dst")"
  if [[ "$DRY_RUN" -eq 1 ]]; then
    echo "[DRY] git mv $src -> $dst"
  else
    git mv -- "$src" "$dst"
  fi
  MOVED+=("$src|$dst")
}

# create_if_missing PATH CONTENT : never overwrites an existing file
create_if_missing() {
  local path="$1" content="$2"
  if [[ -e "$path" || -L "$path" ]]; then
    echo "KEEP existing $path"
    return 0
  fi
  mkdirp "$(dirname -- "$path")"
  if [[ "$DRY_RUN" -eq 1 ]]; then
    echo "[DRY] create $path"
  else
    printf "%s\n" "$content" > "$path"
  fi
}

SECTIONS=(getting-started install user-manual technical developer operations reference adr)

# --- Target IA ---
mkdirp docs/getting-started docs/install docs/user-manual docs/technical \
       docs/developer docs/operations docs/reference docs/adr

# --- Move root-level MD files into docs/ buckets (keep root README.md) ---
gitmv "ARCHITECTURE.md"   "docs/technical/ARCHITECTURE.md"
gitmv "INSTALLATION.md"   "docs/install/INSTALLATION.md"
gitmv "MEETING-NOTES.md"  "docs/reference/MEETING-NOTES.md"
gitmv "ROADMAP.md"        "docs/reference/ROADMAP.md"

# Other root *.md files go to reference, except repository-level documents.
shopt -s nullglob
for f in *.md; do
  case "$f" in
    README.md|LICENSING.md|CONTRIBUTING.md|SECURITY.md|CHANGES*.md) continue ;;
    ARCHITECTURE.md|INSTALLATION.md|MEETING-NOTES.md|ROADMAP.md) continue ;;
  esac
  gitmv "$f" "docs/reference/$f"
done
shopt -u nullglob

# --- Optional redirect stubs, only for files moved in this run ---
if [[ "$WRITE_REDIRECTS" -eq 1 ]]; then
  for m in ${MOVED[@]+"${MOVED[@]}"}; do
    src="${m%%|*}"; dst="${m#*|}"
    [[ "$src" == */* ]] && continue   # root files only
    create_if_missing "$src" "# ${src%.md} (moved)

This document moved to: [$dst]($dst)"
    if [[ "$DRY_RUN" -eq 0 && -f "$src" ]]; then git add -- "$src"; fi
  done
fi

# --- Landing and section READMEs: created only when missing ---
create_if_missing "docs/README.md" "# Documentation

This folder contains documentation for the **AHG Extensions Catalog** and related guidance.

## Sections

- [Getting Started](getting-started/README.md)
- [Installation](install/README.md)
- [User Manual](user-manual/README.md)
- [Technical](technical/README.md)
- [Developer](developer/README.md)
- [Operations](operations/README.md)
- [Reference](reference/README.md)
- [ADRs](adr/README.md)"

declare -A TITLES=(
  [getting-started]="Getting Started|Start here for high-level orientation and quickstart material."
  [install]="Installation|Installation, setup, upgrades and deployment notes."
  [user-manual]="User Manual|Task-based guidance for end users (workflows, screens, roles)."
  [technical]="Technical Manual|Architecture, internals and implementation notes."
  [developer]="Developer|Contribution, SDKs, extension development and integration notes."
  [operations]="Operations|Monitoring, backups, maintenance, cron/scheduler, and runbooks."
  [reference]="Reference|Static reference docs, meeting notes, roadmaps, compatibility matrices, etc."
  [adr]="Architecture Decision Records|Design decisions captured as ADRs."
)
for s in "${SECTIONS[@]}"; do
  t="${TITLES[$s]}"
  create_if_missing "docs/$s/README.md" "# ${t%%|*}

${t#*|}

<!-- auto-index:start -->
<!-- auto-index:end -->"
done

# --- Page index between markers (regular files only, no symlinks) ---
index_section() {
  local sec="$1" readme="docs/$1/README.md" list="" f rel
  if [[ ! -f "$readme" || -L "$readme" ]]; then
    [[ "$DRY_RUN" -eq 1 ]] && echo "[DRY] would index $readme after creating it"
    return 0
  fi
  if ! grep -q '<!-- auto-index:start -->' "$readme"; then
    echo "KEEP $readme (no auto-index markers; authored content left alone)"
    return 0
  fi
  while IFS= read -r -d '' f; do
    rel="${f#docs/"$sec"/}"
    [[ "$rel" == "README.md" ]] && continue
    list+="- [${rel}](./${rel})"$'\n'
  done < <(find "docs/$sec" -maxdepth 2 -type f -name "*.md" -print0 2>/dev/null | sort -z)

  if [[ "$DRY_RUN" -eq 1 ]]; then
    echo "[DRY] refresh page index in $readme ($(printf '%s' "$list" | grep -c . || true) page(s))"
  else
    LIST="$list" perl -0777 -i -pe 's/(<!-- auto-index:start -->\n).*?(<!-- auto-index:end -->)/$1$ENV{LIST}$2/s' "$readme"
  fi
}

for s in "${SECTIONS[@]}"; do
  index_section "$s"
done

if [[ "$CONFLICTS" -gt 0 ]]; then
  echo "$CONFLICTS conflict(s): nothing was moved for those paths. Resolve them by hand."
fi
if [[ "$DRY_RUN" -eq 1 ]]; then
  echo "DRY RUN complete. Re-run with: bin/docs-reorg.sh --apply"
else
  echo "Apply complete. Review git status, then commit."
fi
[[ "$CONFLICTS" -eq 0 ]] || exit 3
