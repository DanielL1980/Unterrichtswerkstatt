# Technischer Status – Unterrichtswerkstatt 3.0

Stand: 2026-12-15 · Phase 0 – Technische Bestandsaufnahme
Alle Angaben stammen aus tatsächlich ausgeführten Befehlen in dieser Cloud-Sitzung.

## 1. Repository-Zugriff und Schreibfähigkeit
| Prüfung | Ergebnis |
|---|---|
| `git ls-remote origin` | OK – Branch `main` (Initial commit `e27b599`) |
| GitHub-API Rechte (`gh api repos/...`) | pull, push, maintain, admin = true; Repo privat |
| Arbeitsbranch | `claude/funny-heisenberg-q3tu92` |
| Schreibtest | Commit + Push dieses Dokuments (siehe ENTWICKLUNGSPROTOKOLL.md) |

## 2. Cloud-Laufzeitumgebung
- Betriebssystem: Ubuntu 24.04.5 LTS, Kernel 6.18 (x86_64), VM
- CPU: 4 Kerne · RAM: 15 GiB · Datenträger: festes Kontingent pro Sitzung
- Umgebung: „Default“ (persönlich), Netzwerk „limited“, kein Setup-Skript, keine Umgebungsvariablen, keine Netzwerk-Secrets
- Claude Code CLI: 2.1.347

## 3. Werkzeuge
| Werkzeug | Version |
|---|---|
| Node.js | v22.23.5 |
| npm | 10.9.9 |
| Python | 3.13.18 |
| Git | 2.43.0 |
| LibreOffice (`soffice`) | 24.2.7.2 |
| Chromium + Playwright | vorinstalliert (lt. Umgebungsbeschreibung, nicht separat getestet) |

## 4. Native Claude-Code-Subagenten
Verfügbar (Agent-Tool): `general-purpose`, `Explore`, `Plan`, `claude`, `claude-code-guide`, `web-fetch`, `statusline-setup`, `fork`.
Nicht ausgeführt (kein Auftrag zum Starten von Subagenten).

## 5. Ruflo-Kompatibilität (ohne Installation)
| Kriterium | Befund |
|---|---|
| npm-Paket `ruflo` | Version 3.88.0, MIT, Abhängigkeit `@claude-flow/cli` 3.88.0 |
| Anforderung Node | `>=20.0.0` → erfüllt (v22) |
| Anforderung Claude Code (Plugin-Weg) | `>=2.1.287` lt. README → erfüllt (2.1.347) |
| npm-Registry erreichbar | ja |
| README via raw.githubusercontent.com | erreichbar |
| GitHub-API für `ruvnet/ruflo` | **gesperrt** (Repo nicht im Sitzungsumfang) |
| Install-Wege lt. README | `npx ruflo@latest init` (schreibt Agents, Hooks, Memory, MCP-Server ins Projekt) oder Claude-Code-Plugins |

Bewertung: technisch kompatibel. Umfangreicher Abhängigkeitsbaum (u. a. express, agentic-flow, sql.js). Auswirkung auf Projektdateien/Hooks vor Installation prüfen.

## 6. Netzwerkzugriff (getestet)
| Ziel | Ergebnis |
|---|---|
| api.github.com, registry.npmjs.org, pypi.org, raw.githubusercontent.com | erreichbar |
| www.googleapis.com | erreichbar |
| www.google.com, drive.google.com, example.com | vom Proxy blockiert (403) |
| www.gesetze-im-internet.de | freigegeben, Test ergab Timeout (000) – Ursache nicht geklärt |
Freigegebene Zusatz-Domains: gesetze-im-internet.de, recht.bund.de, verwaltungsvorschriften-im-internet.de, bundesgerichtshof.de, bverwg.de, bast.de, dvr.de, dguv.de, kba.de, bundeswehr.de, man.eu, wikimedia.org, landesrecht-bw.de.

## 7. Google-Drive-Konnektor
- MCP-Konnektor `Google_Drive` in dieser Sitzung verfügbar.
- Lesetest (`list_recent_files`, 1 Datei, ohne Inhalt): **erfolgreich**.
- Hinweis: Konnektor darf i. d. R. nur selbst erstellte Dateien ändern.
- Weitere verbundene Konnektoren: Gmail, Google Calendar, Home Assistant, Claude Docs, claude-artifacts. Design-Plugins (Figma, Notion, Slack u. a.) scheitern am Proxy.

## 8. Persistenz zwischen Cloud-Sitzungen
| Bleibt erhalten | Geht verloren |
|---|---|
| Nach GitHub gepushte Commits/Branches | Nicht gepushte Dateien im Container |
| Umgebungseinstellungen (Netzwerk, Variablen, Setup-Skript) | Global installierte Pakete (npm -g, pip) |
| Konnektoren auf Kontoebene | `~/.claude` im Container, Caches, Scratchpad |
| Im Repo eingecheckte `.claude/`-Dateien, `CLAUDE.md` | Laufende Prozesse |
Grundlage: Beschreibung der Cloud-Umgebung (Container ephemer, Repo wird frisch geklont). Nicht durch Sitzungswechsel praktisch verifiziert.
