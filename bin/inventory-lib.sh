#!/usr/bin/env bash
# Shared helpers for bin/inventory-sync.sh and bin/inventory-sync-psis.sh.
# Sourced, not run. Every command is passed as an argument vector: nothing here
# re-parses a string through a shell.
#
# Rules this file enforces:
#   - output goes to a private directory OUTSIDE this repository and outside
#     any web root (refuse_unsafe_out);
#   - a dry run prints the plan and writes nothing (no mkdir either);
#   - a collector's output is published only when the command succeeded and,
#     for .json, parses as JSON; otherwise a <name>.FAILED marker records the
#     exit status (never the error text, which can carry paths or secrets);
#   - the "latest" pointer only advances when every collector succeeded.

# Directories that are, or may be, served over HTTP. Extend with INVENTORY_WEB_ROOTS (colon separated).
INV_WEB_ROOTS="/usr/share/nginx:/var/www:/srv:/var/lib/nginx/html${INVENTORY_WEB_ROOTS:+:$INVENTORY_WEB_ROOTS}"

INV_FAILURES=0
INV_SUCCESSES=0

inv_die() { echo "ERROR: $*" >&2; exit 1; }

# refuse_unsafe_out REPO_ROOT OUT_DIR -> prints the resolved absolute OUT_DIR
refuse_unsafe_out() {
  local repo="$1" out="$2" r root
  [[ -n "$out" ]] || inv_die "no output directory: pass --out DIR or set INVENTORY_OUT_DIR (a private directory, not under docs/ or a web root)"
  [[ "$out" == /* ]] || inv_die "output directory must be an absolute path: $out"
  r="$(realpath -m -- "$out")"
  repo="$(realpath -m -- "$repo")"
  if [[ "$r" == "$repo" || "$r" == "$repo"/* ]]; then
    inv_die "refusing output inside the catalogue repository ($r): inventories must never be published with the docs"
  fi
  local IFS=':'
  for root in $INV_WEB_ROOTS; do
    [[ -n "$root" ]] || continue
    root="$(realpath -m -- "$root")"
    if [[ "$r" == "$root" || "$r" == "$root"/* ]]; then
      inv_die "refusing output under web root $root ($r)"
    fi
  done
  printf '%s\n' "$r"
}

# inv_show ARGV... : print a command as a re-usable, quoted argument vector
inv_show() { local a out=""; for a in "$@"; do out+=" $(printf '%q' "$a")"; done; printf '%s\n' "${out# }"; }

# capture DEST_FILE [--cwd DIR] [--allow-empty] -- CMD ARGS...
# Runs CMD with stdout to a temporary file; publishes it to DEST_FILE only on success.
# Empty output counts as a failure unless --allow-empty is given.
capture() {
  local dest="$1"; shift
  local cwd="." allow_empty=0
  while [[ $# -gt 0 && "$1" != "--" ]]; do
    case "$1" in
      --cwd) cwd="$2"; shift 2 ;;
      --allow-empty) allow_empty=1; shift ;;
      *) inv_die "capture: unknown option $1" ;;
    esac
  done
  [[ "${1:-}" == "--" ]] && shift
  if [[ "$APPLY" -ne 1 ]]; then
    echo "[DRY] (cd $(printf '%q' "$cwd") && $(inv_show "$@")) > $(printf '%q' "$dest")"
    return 0
  fi
  local tmp rc=0
  tmp="$(mktemp "${dest}.partial.XXXXXX")"
  ( cd -- "$cwd" && "$@" ) >"$tmp" 2>/dev/null || rc=$?
  if [[ "$rc" -eq 0 && "$allow_empty" -eq 0 && ! -s "$tmp" ]]; then rc=65; fi
  if [[ "$rc" -eq 0 && "$dest" == *.json ]]; then
    python3 -c 'import json,sys; json.load(open(sys.argv[1]))' "$tmp" 2>/dev/null || rc=66
  fi
  if [[ "$rc" -eq 0 ]]; then
    mv -f -- "$tmp" "$dest"
    INV_SUCCESSES=$((INV_SUCCESSES + 1))
  else
    rm -f -- "$tmp"
    mark_failed "$dest" "exit status $rc"
  fi
}

# mark_failed DEST_FILE REASON : writes DEST_FILE.FAILED (reason is a fixed, non-sensitive string)
mark_failed() {
  INV_FAILURES=$((INV_FAILURES + 1))
  if [[ "$APPLY" -eq 1 ]]; then
    printf 'collector failed: %s\nat: %s\n' "$2" "$(date -u +%Y-%m-%dT%H:%M:%SZ)" > "$1.FAILED"
  fi
  echo "  FAILED: $(basename -- "$1") ($2)" >&2
}

# not_applicable DEST_FILE REASON : records a skipped collector without counting it as a failure
not_applicable() {
  if [[ "$APPLY" -eq 1 ]]; then
    printf 'not collected: %s\n' "$2" > "$1.SKIPPED"
  else
    echo "[DRY] skip $(basename -- "$1"): $2"
  fi
}

# write_manifest DIR KIND SOURCE : small provenance record next to the outputs
write_manifest() {
  [[ "$APPLY" -eq 1 ]] || return 0
  python3 - "$1" "$2" "$3" "$INV_SUCCESSES" "$INV_FAILURES" <<'PY'
import json, os, socket, sys, datetime
d, kind, src, ok, failed = sys.argv[1:6]
files = sorted(f for f in os.listdir(d) if f != "manifest.json")
json.dump({
    "schema": "ahg-inventory/1",
    "kind": kind,
    "source": src,
    "host": socket.gethostname(),
    "collected_at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    "succeeded": int(ok),
    "failed": int(failed),
    "files": files,
    "redaction": "keys and names only; no config values, environment values or process arguments",
}, open(os.path.join(d, "manifest.json"), "w"), indent=2)
PY
}

# advance_latest BASE TS : point BASE/latest at TS only when nothing failed
advance_latest() {
  [[ "$APPLY" -eq 1 ]] || return 0
  if [[ "$INV_FAILURES" -eq 0 ]]; then
    ln -sfn -- "$2" "$1/latest"
    echo "Updated: $1/latest -> $2"
  else
    echo "Not advancing $1/latest: $INV_FAILURES collector(s) failed (see *.FAILED in $1/$2)." >&2
  fi
}
