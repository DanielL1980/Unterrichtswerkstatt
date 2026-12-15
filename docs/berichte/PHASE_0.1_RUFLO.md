# PHASE 0.1 – RUFLO

Datum: 2026-12-15 · Unterrichtswerkstatt 3.0

## Kurzbericht
- **Pull Request:** https://github.com/DanielL1980/Unterrichtswerkstatt/pull/1 (offen, kein Merge)
- **Branch:** `claude/funny-heisenberg-q3tu92`
- **Commit:** `28ad1d24baae872e046fa5264c7a7cb1bceb0a3f` (Remote-Stand geprüft; `b9a7c1e` enthalten)
- **Prüfergebnis:** Ruflo-koordinierter Test mit zwei Rollen **erfolgreich**; Prüfbericht-Urteil **BESTANDEN**.
- **Nächster Schritt für Daniel:** PR #1 prüfen und nach `main` mergen. Danach neue Sitzung für den Nachweis aus frischem Checkout.

## Ruflo-Status
- Verbindlich gemäß ENTSCHEIDUNG-001.
- Ruflo 3.88.0 projektlokal: `package.json`/`package-lock.json` (exakt gepinnt), MCP-Server `claude-flow` in `.mcp.json`.
- Keine globalen Änderungen, keine Hooks, keine Rechteausweitung, keine Zugangsdaten im Repository.

## Tatsächliche Testergebnisse
Ausführung: 5 headless Claude-Code-Läufe (`claude -p --mcp-config .mcp.json --strict-mcp-config`), Ruflo-Zustand dateibasiert in `.claude-flow/` geteilt.

| Lauf | Rolle | Ruflo-Werkzeuge | Ergebnis |
|---|---|---|---|
| 1 | Koordinator | swarm_init, agent_spawn ×2, task_create ×2, task_list | Swarm `swarm-1797329162410-yhr4vk`, Agenten `ersteller`/`pruefer`, Aufgaben angelegt |
| 2 | ersteller | task_list, task_update, task_complete | `task-1797329166754-t9d3uu` **completed**, PPTX 3 Folien, 29 951 B, SHA256 `94da1e07…4005` |
| 3 | pruefer | task_list ×2, task_status ×2, task_update | `task-1797329168102-9edaw2` **failed** – Schreibrecht für Bericht fehlte |
| 4 | pruefer | task_retry, task_status ×3, task_update | `task-1797329279963-7dr54c` **failed** – gleiche Ursache |
| 5 | pruefer | task_retry, task_status ×3, task_update, task_complete, task_summary | `task-1797329344071-opf2h0` **completed**, Urteil BESTANDEN |

- Ruflo-Werkzeugaufrufe gesamt: 29. `task_summary`: total 4, completed 2, failed 2.
- Der Prüfer las Pfad/SHA256 aus dem Ruflo-Ergebnis des Erstellers und prüfte unabhängig (Größe, SHA256, 3 Folien, Texte, Ränder, PDF 3 Seiten).
- Eigene Gegenprüfung: SHA256 Datei `94da1e075328ff90b09d848cf9c02e76b9769bfc318f77d17652618a0e5c4005`; `tools/pptx_qs_check.py` → keine Befunde.
- Angezeigter Kostenwert: ≈ 2,08 USD (6 Läufe inkl. Vorab-Test), über bestehende Claude-Code-Anmeldung.
- `agent_execute` nicht genutzt (benötigt Anthropic-API-Schlüssel).

## Offene Punkte
- Interaktive Cloud-Sitzung: MCP-Server `claude-flow` muss nach `npm ci` einmal bestätigt werden. Automatische Freigabe (`enabledMcpjsonServers`) und SessionStart-Hook mit `npm ci` wurden von der Sicherheitsprüfung blockiert → Entscheidung Daniel.
- Nachweis aus frischem Checkout erst nach Merge in `main` möglich.
- `npm audit signatures` blockiert (Host `tuf-repo-cdn.sigstore.dev`).
- Test lief headless; ein Test in einer interaktiven Sitzung mit bestätigtem MCP-Server steht aus.
- Fehlende Skripte: keine. Agent-A-Testskripte nicht übernommen (nur Machbarkeitstest).

## Dateiliste (Commit 28ad1d2, Änderungen gegenüber main)
- A	.gitignore
- A	.mcp.json
- A	CLAUDE.md
- A	docs/AGENTENTEST_PHASE_0_1.md
- A	docs/ENTWICKLUNGSPROTOKOLL.md
- A	docs/OFFENE_AUFGABEN.md
- A	docs/RUFLO_INTEGRATION.md
- A	docs/TECHNISCHER_STATUS.md
- A	docs/berichte/PHASE_0.1_ABSCHLUSSBERICHT.md
- A	docs/berichte/phase_0.1_ruflo/PRUEFBERICHT.md
- A	docs/berichte/phase_0.1_ruflo/WERKZEUGAUFRUFE.md
- A	docs/berichte/phase_0.1_ruflo/ruflo_task_store_export.json
- A	docs/berichte/phase_0.1_ruflo/ruflo_testpraesentation.pptx
- A	docs/entscheidungen/ENTSCHEIDUNG-001_RUFLO_VERBINDLICH.md
- A	docs/entscheidungen/TEST-ENTSCHEIDUNG-001.md
- A	package-lock.json
- A	package.json
- A	tools/claude_stream_toolcalls.py
- A	tools/pptx_qs_check.py

## Wortlaut der Übergaberegel (CLAUDE.md)
> ## Verbindliche Übergaberegel (gilt für alle Projektphasen)
> 1. Alle Abschlussberichte, Testergebnisse, Fehlerberichte und technischen Entscheidungen
>    werden **zusätzlich zu GitHub** als lesbare Markdown-Dateien (`.md`, ohne Konvertierung
>    in Google-Docs) in Google Drive abgelegt.
> 2. Aktueller Drive-Zielordner: `Unterrichtswerkstatt 3.0 / 00 – Technische Einrichtung`
>    (Ordner-ID `1JPjlPG9_w-efvrUA6SuQi5xqky3RDami`).
> 3. Nach jedem Schreibvorgang (Git und Drive) die tatsächliche Existenz und Lesbarkeit
>    prüfen (Rücklesen, Größe/SHA256 vergleichen).
> 4. Der Benutzer übernimmt keinen manuellen Dokumententransport zwischen KI-Systemen.
> 5. Bei erfolgreicher Ablage meldet Claude dem Benutzer ausschließlich:
>    „Übergabe an ChatGPT bereit.“
> 6. Bei Fehlern wird die konkrete Blockade benannt.
> 
