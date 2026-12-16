#!/usr/bin/env bash
# Stellt die frei lizenzierten Originalschriften der Titelfolie NUR für die Rendervorschau bereit
# (benutzerlokal ~/.local/share/fonts/uw, keine Systeminstallation, keine Schriftdateien im Repository).
#   Prata 2.000, Raleway 4.026 (Regular/Bold) – SIL Open Font License 1.1, Quelle: Google Fonts (fonts.gstatic.com)
#   BundesSans Office – NICHT enthalten: keine frei zugängliche Quelle, Nutzungsrecht nicht belegt.
# Jede Datei wird per SHA256 geprüft; bei Abweichung Abbruch ohne Installation.
set -euo pipefail
DEST="${UW_FONT_DIR:-$HOME/.local/share/fonts/uw}"
TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT
fetch() { # name url sha256
  curl -fsS --max-time 30 -o "$TMP/$1" "$2"
  echo "$3  $TMP/$1" | sha256sum -c --quiet - || { echo "SHA256-Abweichung: $1" >&2; exit 1; }
}
fetch Prata-Regular.ttf   https://fonts.gstatic.com/s/prata/v22/6xKhdSpbNNCT-vWI.ttf \
  6bab61b8b8df3f5a24df69c742f6495060b36aec686f37e534ff91a3bffe40ad
fetch Raleway-Regular.ttf https://fonts.gstatic.com/s/raleway/v37/1Ptxg8zYS_SKggPN4iEgvnHyvveLxVvaooCP.ttf \
  943300b002516feaf028c27aceaa2f473f2e1c0229ed913652a406d43277d9ba
fetch Raleway-Bold.ttf    https://fonts.gstatic.com/s/raleway/v37/1Ptxg8zYS_SKggPN4iEgvnHyvveLxVs9pYCP.ttf \
  6cd34aa42be80b5ae85cc8c816f241d46a6d77a3a3277a6a20962b134b567cea
mkdir -p "$DEST"
cp "$TMP"/*.ttf "$DEST"/
fc-cache -f "$DEST" >/dev/null
fc-list | grep -E 'Prata|Raleway' | sed "s#^#[schriften] #"
echo "[schriften] BundesSans Office: nicht bereitgestellt (Rechte nicht belegt) – Vorschau nutzt Ersatzschrift." >&2
