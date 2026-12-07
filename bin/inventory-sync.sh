#!/usr/bin/env bash
set -euo pipefail

# Collect a REDACTED runtime inventory of atom-framework for documentation grounding.
#
# Usage:
#   bin/inventory-sync.sh --framework /usr/share/nginx/archive/atom-framework --out /var/lib/ahg-inventory
#   bin/inventory-sync.sh --framework ... --out ... --apply
#
# --out (or INVENTORY_OUT_DIR) must be a private directory: paths inside this
# repository (docs/ included) or under a web root are refused. Output lands in
# <out>/framework/<timestamp>/ with a manifest.json; <out>/framework/latest only
# moves when every collector succeeded.
#
# Default is DRY RUN: it prints the plan and writes nothing, not even directories.
#
# What is collected: versions, package names, route and schedule lists (when the
# framework has an artisan entry point), CONFIG KEYS (never values), ENV KEYS
# (never values), process COUNTS and service unit names (never process
# arguments), migration file names. Run it as an ordinary user; it never uses sudo.

FRAMEWORK=""
APPLY=0
OUT_ARG="${INVENTORY_OUT_DIR:-}"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --framework) [[ $# -ge 2 ]] || { echo "--framework needs a value" >&2; exit 2; }; FRAMEWORK="$2"; shift 2 ;;
    --out) [[ $# -ge 2 ]] || { echo "--out needs a value" >&2; exit 2; }; OUT_ARG="$2"; shift 2 ;;
    --apply) APPLY=1; shift ;;
    --dry-run) APPLY=0; shift ;;
    *) echo "Unknown arg: $1" >&2; exit 2 ;;
  esac
done

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
# shellcheck source=bin/inventory-lib.sh
source "$ROOT/bin/inventory-lib.sh"

[[ -n "$FRAMEWORK" ]] || inv_die "--framework <path-to-atom-framework> is required"
[[ -d "$FRAMEWORK" ]] || inv_die "framework path not found: $FRAMEWORK"
FRAMEWORK="$(cd -- "$FRAMEWORK" && pwd -P)"
[[ -f "$FRAMEWORK/composer.json" ]] || inv_die "not an atom-framework checkout (no composer.json): $FRAMEWORK"

OUT_BASE="$(refuse_unsafe_out "$ROOT" "$OUT_ARG")/framework"
TS="$(date -u +"%Y%m%dT%H%M%SZ")"
OUT="$OUT_BASE/$TS"

echo "Inventory sync:"
echo "  framework: $FRAMEWORK"
echo "  output:    $OUT"
echo "  mode:      $([[ "$APPLY" -eq 1 ]] && echo APPLY || echo DRY)"
echo "  timestamp: $TS"

if [[ "$APPLY" -eq 1 ]]; then
  umask 077
  mkdir -p -- "$OUT_BASE"
  mkdir -- "$OUT" || inv_die "output folder already exists: $OUT (one run per timestamp)"
fi

# --- collectors (functions so pipes stay inside one argument vector) ---------

php_version() { php -r 'echo PHP_VERSION, "\n";'; }

json_field() { python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))[sys.argv[2]])' "$1" "$2"; }

composer_packages() {
  python3 -c '
import json, sys
lock = json.load(open(sys.argv[1]))
print(json.dumps(sorted([{"name": p["name"], "version": p.get("version")} for p in lock.get("packages", [])], key=lambda p: p["name"]), indent=1))
' "$1"
}

# Keys of a .env-style file. Values (including quoted and multi-line ones) are never printed.
env_keys() {
  python3 -c '
import re, sys
seen = []
for line in open(sys.argv[1], errors="replace"):
    m = re.match(r"\s*(?:export\s+)?([A-Za-z_][A-Za-z0-9_]*)\s*=", line)
    if m and m.group(1) not in seen:
        seen.append(m.group(1))
print("\n".join(seen))
' "$1"
}

# Config KEYS only: boots the app and flattens config(<name>) to dotted key names.
config_keys() {
  php -r '
require "vendor/autoload.php";
$app = require "bootstrap/app.php";
$app->make(Illuminate\Contracts\Console\Kernel::class)->bootstrap();
echo json_encode(array_keys(Illuminate\Support\Arr::dot((array) config($argv[1])))), "\n";
' -- "$1"
}

timers() { systemctl list-timers --all --no-legend --plain | awk '{print $(NF-1), $NF}'; }

queue_counts() {
  local p n
  for p in 'queue:work' 'horizon' 'supervisord'; do
    n="$(pgrep -c -f -- "$p" || true)"
    printf '%s %s\n' "$p" "${n:-0}"
  done
}

service_names() { systemctl list-units --type=service --no-legend --plain | awk '{print $1}' | grep -E 'queue|horizon|supervisor' || true; }

file_names() { find "$1" -maxdepth 1 -type f -printf '%f\n' | LC_ALL=C sort; }

# --- run ---------------------------------------------------------------------

capture "$OUT/php-version.txt" -- php_version
capture "$OUT/framework-version.txt" -- json_field "$FRAMEWORK/version.json" version
if [[ -f "$FRAMEWORK/composer.lock" ]]; then
  capture "$OUT/composer-packages.json" -- composer_packages "$FRAMEWORK/composer.lock"
fi

if [[ -f "$FRAMEWORK/artisan" && -f "$FRAMEWORK/bootstrap/app.php" ]]; then
  capture "$OUT/route-list.json" --cwd "$FRAMEWORK" -- php artisan route:list --json
  capture "$OUT/schedule-list.txt" --cwd "$FRAMEWORK" -- php artisan schedule:list
  for cfg in app auth cache database queue logging filesystems; do
    capture "$OUT/config-keys-$cfg.json" --cwd "$FRAMEWORK" -- config_keys "$cfg"
  done
else
  not_applicable "$OUT/artisan" "no artisan entry point in $FRAMEWORK (routes, schedule and config keys not collected)"
fi

if [[ -f "$FRAMEWORK/.env.example" ]]; then
  capture "$OUT/env-keys.txt" -- env_keys "$FRAMEWORK/.env.example"
elif [[ -f "$FRAMEWORK/.env" ]]; then
  capture "$OUT/env-keys.txt" -- env_keys "$FRAMEWORK/.env"
else
  not_applicable "$OUT/env-keys.txt" "no .env.example or .env"
fi

if command -v systemctl >/dev/null 2>&1; then
  capture "$OUT/systemd-timers.txt" -- timers
  capture "$OUT/queue-services.txt" --allow-empty -- service_names
else
  not_applicable "$OUT/systemd" "systemctl not available"
fi
capture "$OUT/queue-process-counts.txt" -- queue_counts

if [[ -d "$FRAMEWORK/database/migrations" ]]; then
  capture "$OUT/migrations.txt" -- file_names "$FRAMEWORK/database/migrations"
fi

write_manifest "$OUT" framework "$FRAMEWORK"
advance_latest "$OUT_BASE" "$TS"

echo "Done. succeeded=$INV_SUCCESSES failed=$INV_FAILURES"
[[ "$APPLY" -ne 1 || "$INV_FAILURES" -eq 0 ]]
