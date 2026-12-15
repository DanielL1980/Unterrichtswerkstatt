# CLAUDE.md – Unterrichtswerkstatt 3.0

## Verbindliche Übergaberegel (gilt für alle Projektphasen)
1. Alle Abschlussberichte, Testergebnisse, Fehlerberichte und technischen Entscheidungen
   werden **zusätzlich zu GitHub** als lesbare Markdown-Dateien (`.md`, ohne Konvertierung
   in Google-Docs) in Google Drive abgelegt.
2. Aktueller Drive-Zielordner: `Unterrichtswerkstatt 3.0 / 00 – Technische Einrichtung`
   (Ordner-ID `1JPjlPG9_w-efvrUA6SuQi5xqky3RDami`).
3. Nach jedem Schreibvorgang (Git und Drive) die tatsächliche Existenz und Lesbarkeit
   prüfen (Rücklesen, Größe/SHA256 vergleichen).
4. Der Benutzer übernimmt keinen manuellen Dokumententransport zwischen KI-Systemen.
5. Bei erfolgreicher Ablage meldet Claude dem Benutzer ausschließlich:
   „Übergabe an ChatGPT bereit.“
6. Bei Fehlern wird die konkrete Blockade benannt.

## Agentensystem: Ruflo (verbindlich, siehe docs/entscheidungen/ENTSCHEIDUNG-001_RUFLO_VERBINDLICH.md)
- Ruflo 3.88.0 ist das verbindliche Agentensystem. Keine Umstellung auf ein anderes Agentensystem
  und keine Architekturänderung ohne Daniels ausdrückliche Entscheidung.
- Einbindung: MCP-Server `claude-flow` aus `.mcp.json`; Werkzeuge `mcp__claude-flow__*`.
- Neue Sitzung: zuerst `npm ci` (installiert Ruflo projektlokal), dann den Projekt-MCP-Server
  `claude-flow` bestätigen. Headless-Alternative: `claude -p ... --mcp-config .mcp.json --strict-mcp-config`.
- Koordination über Ruflo-Aufgaben: `task_create` → `task_update` (in_progress) → `task_complete`;
  Fehlschläge als `failed` markieren und mit `task_retry` wiederholen.
- Ruflo-Laufzeitdaten (`.claude-flow/`, `.swarm/`) nicht committen.
- Autostart (ENTSCHEIDUNG-002): Cloudumgebung „Unterrichtswerkstatt“ stellt Ruflo per Setup-Skript
  (`tools/setup.sh`) vor dem MCP-Start bereit; `claude-flow` startet lokal über `tools/ruflo-mcp.sh`;
  Freigabe nur `enabledMcpjsonServers: ["claude-flow"]` in `.claude/settings.json`.
  Keine pauschale Werkzeugfreigabe, kein `enableAllProjectMcpServers`.

## Entscheidungen
- Alle verbindlichen Entscheidungen liegen in `docs/entscheidungen/` und sind zu beachten.

## Ablage im Repository
- Berichte: `docs/berichte/`
- Eigene Prüfskripte: `tools/`
- Entscheidungen: `docs/entscheidungen/`
- Status/Protokoll/Aufgaben: `docs/TECHNISCHER_STATUS.md`, `docs/ENTWICKLUNGSPROTOKOLL.md`, `docs/OFFENE_AUFGABEN.md`

## Allgemeine Regeln
- Keine fingierten Testergebnisse. Keine Zugangsdaten protokollieren.
- Keine bestehenden Dateien überschreiben ohne Auftrag.
- Keine kostenpflichtigen Dienste aktivieren, keine Netzwerksperren umgehen.
