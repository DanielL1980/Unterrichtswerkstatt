# PHASE 0.3 – STARTBERICHT: Ruflo-Autostart in interaktiven Cloudsitzungen

Projekt: Unterrichtswerkstatt 3.0 · Datum: 2026-12-15
Auftrag: Drive `00 – Technische Einrichtung/PHASE_0.3_RUFLO_AUTOSTART.md` (beide Punkte von Daniel genehmigt)
Entscheidung: `docs/entscheidungen/ENTSCHEIDUNG-002_RUFLO_AUTOSTART.md`

| Feld | Wert |
|---|---|
| Pull Request | https://github.com/DanielL1980/Unterrichtswerkstatt/pull/2 (nach `main`, **nicht gemerged**) |
| Branch | `claude/phase-0.3-ruflo-autostart` (von `origin/main` `cea8bf7`) |
| Implementierungs-Commit | `48c6942` |
| Cloudumgebung | „Unterrichtswerkstatt“, persönlich, `env_011n8yaNywGaHjev6UxWPsvV` |
| Claude Code / Node / Ruflo | 2.1.348 / v22.23.5 / 3.88.0 (unverändert gepinnt) |

## 1. Status: vorbereitet – aktiviert – nachgewiesen
| Baustein | Vorbereitet | Aktiviert | Nachgewiesen |
|---|---|---|---|
| Lokaler MCP-Start `tools/ruflo-mcp.sh` (kein npx) | ja | im PR-Branch; auf `main` erst nach Merge | ja (Handshake-Tests, headless, neue Sitzung) |
| Setup-Skript Cloudumgebung | ja (`tools/setup.sh`) | **ja** (in Umgebung „Unterrichtswerkstatt“ gespeichert) | ja (neue Sitzung: `node_modules` vor MCP-Start, kein Setup-Fehler) |
| Freigabe `enabledMcpjsonServers: ["claude-flow"]` | ja (`.claude/settings.json`) | im PR-Branch | Server ohne Bestätigung verbunden; **Ursache nicht eindeutig** (s. Abschnitt 4) |
| Kaltstart neue interaktive Cloudsitzung | – | – | **ja** (Abschnitt 5) |

## 2. Analyse des Startpfads (Hypothese 30 s / 39 s geprüft)
- Phase 0.2: `.mcp.json` startete `npx -y ruflo@3.88.0 mcp start`. Ohne `node_modules` lud npx das Paket nach `~/.npm/_npx/57f195a423fb769f` (**1,2 GB**) → Timeout 30 000 ms.
- Nach Container-Neustart mit vorhandenem `node_modules` nutzte npx die lokale `node_modules/.bin/ruflo` (Prozessliste) → verbunden.
- Ergebnis: Ursache war der npx-Download zur Startzeit, nicht `npm ci`. Hypothese im Kern bestätigt (Installationsdauer > Timeout).
- Wrapper ohne Setup (npm ci zur Startzeit): 40,4 s bzw. 26–29 s mit Cache → **kein verlässlicher Start innerhalb 30 s** → Setup-Skript ist erforderlich.

## 3. Geänderte Dateien (Commit `48c6942`)
| Datei | Änderung |
|---|---|
| `.mcp.json` | `command: bash`, `args: ["${CLAUDE_PROJECT_DIR:-.}/tools/ruflo-mcp.sh"]`; env unverändert |
| `.claude/settings.json` | neu: `{"enabledMcpjsonServers": ["claude-flow"]}` |
| `tools/ruflo-mcp.sh` | neu: Start Projekt-`node_modules` → `/opt/uw-ruflo` → `npm ci` unter `flock`; Ausgaben nur stderr |
| `tools/setup.sh` | neu: Setup-Skript der Cloudumgebung |
| `tools/mcp_handshake_test.py` | neu: stdio-Handshake + `task_summary` |
| `docs/entscheidungen/ENTSCHEIDUNG-002_RUFLO_AUTOSTART.md` | neu |
| `CLAUDE.md` | Ergänzung Autostart (bestehende Regeln unverändert) |

### Konfigurationsauszüge
`.mcp.json`
```json
"claude-flow": {
  "command": "bash",
  "args": ["${CLAUDE_PROJECT_DIR:-.}/tools/ruflo-mcp.sh"],
  "env": { "npm_config_update_notifier": "false", "CLAUDE_FLOW_MODE": "v3",
           "CLAUDE_FLOW_TOPOLOGY": "hierarchical", "CLAUDE_FLOW_MAX_AGENTS": "4",
           "CLAUDE_FLOW_MEMORY_BACKEND": "memory" }
}
```
Setup-Skript der Umgebung (identisch mit `tools/setup.sh`)
```bash
#!/bin/bash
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
```
Umgebung: Netzwerk „limited“, Paketregistries erlaubt, MCP-Hosts erlaubt, keine Zusatz-Hosts, keine Variablen, keine Secrets.

## 4. Freigabe `enabledMcpjsonServers` – Prüfergebnis
- Offizielle Doku (code.claude.com/docs/en/mcp, Abschnitt „Project server approvals and workspace trust“): `enabledMcpjsonServers` in eingecheckter `.claude/settings.json` wird **nur in vertrauten Ordnern** angewendet; „A cloned repository can't approve its own servers.“ Wirksam ohne Vertrauen nur: `~/.claude/settings.json` (gilt in allen Ordnern → global, nicht zulässig), Managed Settings, `--settings`.
- `claude mcp get claude-flow` (CLI-Unterbefehl, Ordner nicht vertraut): `⏸ Pending approval` – mit und ohne neue Datei.
- Interaktive Cloudsitzungen starteten `claude-flow` trotzdem ohne Bestätigung – **auch in der Default-Sitzung ohne `.claude/settings.json`** (Phase 0.2). Die Cloudplattform behandelt das Arbeitsverzeichnis offenbar als vertraut. Ob die neue Datei ursächlich ist, ist daher **nicht nachweisbar**; sie ist die unterstützte, projektbegrenzte Form und schadet nicht.
- Nicht verwendet: `enableAllProjectMcpServers`, globale Freigabe, `permissions.allow` für `mcp__claude-flow__*`.

## 5. Testergebnisse
| Test | Ergebnis |
|---|---|
| Frischer Klon, Setup Lauf 1 | `npm ci` 26–27 s, danach MCP-Handshake 0,3 s, 400 Werkzeuge, `task_summary` OK |
| Setup Lauf 2 (Wiederaufnahme) | 0,03 s, „ruflo 3.88.0 bereits vorhanden“, Handshake 0,4 s |
| Fehler gefunden + behoben | Versionsprüfung mit relativem Pfad → unnötige Neuinstallation (31 s); auf `path.resolve` umgestellt, erneut getestet |
| Zwei parallele Starts ohne `node_modules` | genau 1× `npm ci`, zweiter Start wartete auf Lock, beide OK |
| Ohne Repository | Installation in `/opt/uw-ruflo` 45 s; Wrapper startet daraus (Testverzeichnis danach entfernt) |
| Headless Claude Code mit neuem `.mcp.json` | `connected`; task_create/complete/status OK; kein neuer npx-Download |
| **Neue interaktive Cloudsitzung** (`session_01VuTqrKCBvSqBjuz8q2vocJ`, Umgebung „Unterrichtswerkstatt“, Branch `claude/phase-0.3-ruflo-autostart`) | `mcp__claude-flow__*` sofort verfügbar, ohne `npm ci` und ohne Freigabe; `task_create` → `task-1797367683505-wgau6y`, `task_complete` → `completed`, `task_summary` total 1 / completed 1 / failed 0 |
| Belege dieser Sitzung | `ruflo/package.json` 20:47:27, `node_modules` 20:47:56, MCP-Prozess `node …/node_modules/.bin/ruflo mcp start` 20:47:57; `~/.npm/_npx` nicht vorhanden; keine Datei `setup-script-failed` |
| Hinweis (Testartefakt) | Ein Neuklon am selben Pfad mit altem Vertrauensanker in `~/.config/ruflo` erzeugt `policy-anchor-log-missing` (Ruflo-Manipulationsschutz). In frischen Containern nicht relevant. |

Angezeigte Kostenwerte: headless 0,21 USD, neue Cloudsitzung 0,84 USD (bestehende Anmeldung, kein Zusatzdienst).

## 6. Einschränkungen
- Die Nachweissitzung wurde per Werkzeug (`create_session`) gestartet, nicht über die Oberfläche durch Daniel; Sitzungstyp identisch (Claude-Code-Cloudsitzung, Modus `auto`).
- Neue Sitzungen klonen standardmäßig `main`: bis zum Merge gilt dort noch `npx -y ruflo@3.88.0`. Mit dem Setup-Skript ist `node_modules` vorhanden, npx nutzt dann die lokale Version (in Phase 0.2 beobachtet).
- Die neue Umgebung enthält **nicht** die Zusatz-Domains der Default-Umgebung (Gesetzesportale, bundeswehr.de, man.eu usw.); Platzhalter-Hosts sind nur über Settings eintragbar.

## 7. Noch erforderliche Schritte (Daniel)
1. PR #2 prüfen und nach `main` mergen.
2. Neue Sitzungen in der Umgebung **„Unterrichtswerkstatt“** starten (Umgebungsmenü), nicht „Default“.
3. Bei Bedarf in Settings → Environments → „Unterrichtswerkstatt“ die Zusatz-Domains aus „Default“ übernehmen.
