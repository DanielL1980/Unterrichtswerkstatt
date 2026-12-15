#!/usr/bin/env bash
# Startet den Ruflo-MCP-Server (claude-flow) reproduzierbar lokal – ohne npx-Download.
# Reihenfolge:
#   1. projektlokal: node_modules/ruflo (aus package-lock.json, Version 3.88.0)
#   2. vorbereitete Umgebung: $UW_RUFLO_DIR (Standard /opt/uw-ruflo), Version 3.88.0
#   3. Fallback: npm ci aus der Lockdatei, serialisiert per flock (keine parallelen Läufe)
# stdout ist der MCP-Protokollkanal: alle Meldungen gehen nach stderr.
set -euo pipefail

RUFLO_VERSION="3.88.0"
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
ALT_DIR="${UW_RUFLO_DIR:-/opt/uw-ruflo}"
LOCK="/tmp/uw-ruflo-npm.lock"   # gleicher Lock wie tools/setup.sh

log() { echo "[ruflo-mcp] $*" >&2; }

version_ok() { # $1 = Verzeichnis mit node_modules
  [ -x "$1/node_modules/.bin/ruflo" ] &&
    [ "$(node -p "require(require('path').resolve('$1/node_modules/ruflo/package.json')).version" 2>/dev/null)" = "$RUFLO_VERSION" ]
}

start() { # $1 = Verzeichnis mit node_modules
  log "Start ruflo $RUFLO_VERSION aus $1"
  cd "$ROOT"
  exec "$1/node_modules/.bin/ruflo" mcp start
}

version_ok "$ROOT" && start "$ROOT"
version_ok "$ALT_DIR" && start "$ALT_DIR"

log "ruflo $RUFLO_VERSION nicht vorbereitet – npm ci aus package-lock.json"
exec 9>"$LOCK"
flock 9
if ! version_ok "$ROOT"; then
  (cd "$ROOT" && npm ci --no-audit --no-fund --prefer-offline) 1>&2
fi
flock -u 9
version_ok "$ROOT" || { log "Bereitstellung fehlgeschlagen"; exit 1; }
start "$ROOT"
