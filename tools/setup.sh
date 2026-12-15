#!/bin/bash
# Setup-Skript der Cloudumgebung „Unterrichtswerkstatt“ (läuft als root vor Claude-Start).
# Stellt Ruflo 3.88.0 vor dem MCP-Start bereit. Keine globalen Pakete, keine Schlüssel.
set -euo pipefail
V=3.88.0
R=Unterrichtswerkstatt
exec 9>/tmp/uw-ruflo-npm.lock
flock 9
ok() { [ "$(node -p "require(require('path').resolve('$1/node_modules/ruflo/package.json')).version" 2>/dev/null)" = "$V" ]; }
if [ -f "$R/package-lock.json" ]; then
  if ok "$R"; then echo "ruflo $V bereits vorhanden"; else
    (cd "$R" && npm ci --no-audit --no-fund --prefer-offline); fi
else
  echo "Repository fehlt – isolierte Bereitstellung in /opt/uw-ruflo"
  mkdir -p /opt/uw-ruflo
  if ! ok /opt/uw-ruflo; then
    cd /opt/uw-ruflo
    [ -f package.json ] || echo '{"private":true}' > package.json
    npm install --no-audit --no-fund --save-exact "ruflo@$V"
  fi
fi
