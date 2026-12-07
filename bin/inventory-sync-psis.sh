#!/usr/bin/env bash
set -euo pipefail

# Collect a REDACTED, READ-ONLY inventory of an AtoM (Symfony) instance such as PSIS.
#
# Usage:
#   bin/inventory-sync-psis.sh --archive-root /usr/share/nginx/archive --out /var/lib/ahg-inventory
#   bin/inventory-sync-psis.sh --archive-root ... --out ... --apply
# Optional plugin list from the database (read-only account required):
#   bin/inventory-sync-psis.sh --archive-root ... --out ... --apply \
#     --mysql-defaults /path/to/readonly.cnf --db archive
#
# --out (or INVENTORY_OUT_DIR) must be a private directory: paths inside this
# repository (docs/ included) or under a web root are refused. Output lands in
# <out>/psis/<timestamp>/ with a manifest.json; <out>/psis/latest only moves when
# every collector succeeded.
#
# Default is DRY RUN: it prints the plan and writes nothing, not even directories.
#
# Read-only by construction: no sudo, no Symfony task is executed (so the AtoM
# cache is never written or cleared), no nginx -T or vhost copy, no process
# arguments. Symfony tasks are listed from their class files; the Symfony
# version is read from the vendored source. The database step refuses to run
# unless the account in --mysql-defaults holds only SELECT/USAGE/SHOW VIEW grants.

ARCHIVE_ROOT=""
APPLY=0
MYSQL_DEFAULTS=""
DB_NAME=""
OUT_ARG="${INVENTORY_OUT_DIR:-}"

need() { [[ $# -ge 2 ]] || { echo "$1 needs a value" >&2; exit 2; }; }
while [[ $# -gt 0 ]]; do
  case "$1" in
    --archive-root) need "$@"; ARCHIVE_ROOT="$2"; shift 2 ;;
    --out) need "$@"; OUT_ARG="$2"; shift 2 ;;
    --apply) APPLY=1; shift ;;
    --dry-run) APPLY=0; shift ;;
    --mysql-defaults) need "$@"; MYSQL_DEFAULTS="$2"; shift 2 ;;
    --db) need "$@"; DB_NAME="$2"; shift 2 ;;
    *) echo "Unknown arg: $1" >&2; exit 2 ;;
  esac
done

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
# shellcheck source=bin/inventory-lib.sh
source "$ROOT/bin/inventory-lib.sh"

[[ -n "$ARCHIVE_ROOT" ]] || inv_die "--archive-root is required (e.g. /usr/share/nginx/archive)"
[[ -d "$ARCHIVE_ROOT" ]] || inv_die "archive root not found: $ARCHIVE_ROOT"
ARCHIVE_ROOT="$(cd -- "$ARCHIVE_ROOT" && pwd -P)"
[[ -f "$ARCHIVE_ROOT/symfony" ]] || inv_die "Symfony CLI not found: $ARCHIVE_ROOT/symfony"

if [[ -n "$DB_NAME" || -n "$MYSQL_DEFAULTS" ]]; then
  [[ -n "$DB_NAME" && -n "$MYSQL_DEFAULTS" ]] || inv_die "--db and --mysql-defaults go together"
  [[ "$DB_NAME" =~ ^[A-Za-z0-9_]{1,64}$ ]] || inv_die "invalid database name: $DB_NAME"
  [[ -f "$MYSQL_DEFAULTS" && -r "$MYSQL_DEFAULTS" ]] || inv_die "mysql defaults file not readable: $MYSQL_DEFAULTS"
fi

OUT_BASE="$(refuse_unsafe_out "$ROOT" "$OUT_ARG")/psis"
TS="$(date -u +"%Y%m%dT%H%M%SZ")"
OUT="$OUT_BASE/$TS"

echo "psis inventory sync:"
echo "  archive-root: $ARCHIVE_ROOT"
echo "  output:       $OUT"
echo "  mode:         $([[ "$APPLY" -eq 1 ]] && echo APPLY || echo DRY)"
echo "  timestamp:    $TS"

if [[ "$APPLY" -eq 1 ]]; then
  umask 077
  mkdir -p -- "$OUT_BASE"
  mkdir -- "$OUT" || inv_die "output folder already exists: $OUT (one run per timestamp)"
fi

# --- collectors --------------------------------------------------------------

php_version() { php -r 'echo PHP_VERSION, "\n";'; }
os_release() { grep -E '^(NAME|VERSION_ID)=' /etc/os-release; }
kernel() { uname -sr; }

symfony_version() {
  grep -oE "SYMFONY_VERSION', '[^']+'" "$1/vendor/symfony/lib/autoload/sfCoreAutoload.class.php" | cut -d"'" -f3
}

# Top-level entries of the archive root: type and name only (no owners, sizes or link targets).
root_entries() { find "$1" -mindepth 1 -maxdepth 1 -printf '%y %f\n' | LC_ALL=C sort -k2; }

# Relative paths of marker and config FILES (names only, contents never read).
heratio_markers() { (cd -- "$1" && find . -maxdepth 2 -type f -name '.heratio_enabled' -printf '%P\n' | LC_ALL=C sort); }
config_file_names() {
  (cd -- "$1" && find . -maxdepth 3 -type f \( -name 'settings.yml' -o -name 'databases.yml' -o -name 'app.yml' \) -printf '%P\n' | LC_ALL=C sort)
}

# Symfony task names from class files, without running Symfony.
task_classes() {
  (cd -- "$1" && { find lib/task plugins/*/lib/task -name '*Task.class.php' -printf '%f\n' 2>/dev/null || true; } \
    | sed 's/\.class\.php$//' | LC_ALL=C sort -u)
}

# AHG nginx snippets shipped in the framework checkout (public in git; no host vhosts).
framework_nginx_names() { (cd -- "$1/atom-framework/config/nginx" && find . -maxdepth 1 -type f -name '*.conf' -printf '%f\n' | LC_ALL=C sort); }

# Refuses unless the account holds read-only grants only.
mysql_readonly_check() {
  local grants
  grants="$(mysql --defaults-extra-file="$1" --batch --skip-column-names -e 'SHOW GRANTS FOR CURRENT_USER()')" || return 1
  if printf '%s\n' "$grants" | sed -E 's/^GRANT (.*) ON .*/\1/' | tr ',' '\n' | sed 's/^ *//; s/ *$//' \
       | grep -vqE '^(SELECT|USAGE|SHOW VIEW)$'; then
    echo "account in the mysql defaults file is not read-only" >&2
    return 1
  fi
}

atom_plugins() {
  mysql --defaults-extra-file="$1" --batch --database="$2" -e \
    'SELECT name, class_name, version, is_enabled, is_core, is_locked, load_order FROM atom_plugin ORDER BY is_enabled DESC, name ASC'
}

# --- run ---------------------------------------------------------------------

capture "$OUT/php-version.txt" -- php_version
capture "$OUT/os.txt" -- os_release
capture "$OUT/kernel.txt" -- kernel
capture "$OUT/symfony-version.txt" -- symfony_version "$ARCHIVE_ROOT"
capture "$OUT/archive-root-entries.txt" -- root_entries "$ARCHIVE_ROOT"
capture "$OUT/heratio-enabled-markers.txt" --allow-empty -- heratio_markers "$ARCHIVE_ROOT"
capture "$OUT/symfony-config-files.txt" -- config_file_names "$ARCHIVE_ROOT"
capture "$OUT/symfony-task-classes.txt" -- task_classes "$ARCHIVE_ROOT"

if [[ -d "$ARCHIVE_ROOT/atom-framework/config/nginx" ]]; then
  capture "$OUT/framework-nginx-snippets.txt" -- framework_nginx_names "$ARCHIVE_ROOT"
fi

if [[ -n "$DB_NAME" ]]; then
  if [[ "$APPLY" -eq 1 ]]; then
    if mysql_readonly_check "$MYSQL_DEFAULTS"; then
      capture "$OUT/atom_plugin.tsv" -- atom_plugins "$MYSQL_DEFAULTS" "$DB_NAME"
    else
      mark_failed "$OUT/atom_plugin.tsv" "database account is not read-only or not reachable"
    fi
  else
    echo "[DRY] check grants, then: $(inv_show mysql --defaults-extra-file="$MYSQL_DEFAULTS" --batch --database="$DB_NAME" -e 'SELECT ... FROM atom_plugin') > $OUT/atom_plugin.tsv"
  fi
else
  not_applicable "$OUT/atom_plugin.tsv" "provide --mysql-defaults (read-only account) and --db"
fi

write_manifest "$OUT" psis "$ARCHIVE_ROOT"
advance_latest "$OUT_BASE" "$TS"

echo "Done. succeeded=$INV_SUCCESSES failed=$INV_FAILURES"
[[ "$APPLY" -ne 1 || "$INV_FAILURES" -eq 0 ]]
