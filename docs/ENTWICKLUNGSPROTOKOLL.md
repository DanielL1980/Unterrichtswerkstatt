# Entwicklungsprotokoll

## 2026-12-15 – Phase 0: Technische Bestandsaufnahme
**Ausgeführt:**
- `git status`, `git ls-remote`, `gh api repos/<repo>` → Zugriff und Push-Rechte bestätigt
- `uname`, `/etc/os-release`, `nproc`, `free`, `df` → Laufzeitumgebung
- `node -v`, `npm -v`, `python3 --version`, `git --version`, `soffice --version`
- `claude --version`; Subagenten-Typen aus Sitzungskonfiguration
- `npm view ruflo`, `npm view @claude-flow/cli`, README über raw.githubusercontent.com
- `curl` auf ausgewählte Hosts → Netzwerkfreigaben
- Google-Drive-Konnektor: `list_recent_files` (1 Eintrag, Metadaten)
- Umgebungskonfiguration über `get_environment` gelesen

**Nicht ausgeführt (Vorgabe):** Ruflo-Installation, kostenpflichtige Dienste, Änderung von Umgebungseinstellungen.

**Datenschutz:** Keine Zugangsdaten, Tokens oder personenbezogenen Drive-Inhalte protokolliert.

**Ergebnis:** siehe `TECHNISCHER_STATUS.md`, offene Punkte in `OFFENE_AUFGABEN.md`.

## 2026-12-15 – Phase 0.1: Agenten- und Infrastrukturtest
**Ausgeführt:**
- 3 native Subagenten (A: PPTX-Erstellung, B: visuelle QS, C: Regel-Persistenz) parallel gestartet, alle abgeschlossen.
- Aussage von Agent B zu python-pptx durch Gegenprüfung widerlegt.
- Ruflo 3.88.0: Metadaten, Signaturen, `postinstall.cjs` geprüft; isolierte Installation im Scratchpad; `init` mit allen globalen Optionen deaktiviert; Swarm/Agent/Task/Doctor/MCP getestet.
- Google Drive: Ordner + Unterordner angelegt, 3-Folien-PPTX hochgeladen, rückgelesen, SHA256 identisch.
- `TEST-ENTSCHEIDUNG-001` angelegt.

**Nicht ausgeführt:** globale Installation, API-Aufrufe mit Kosten, Freischaltung blockierter Hosts, Ruflo-Integration in Claude Code.

Details: `AGENTENTEST_PHASE_0_1.md`.
- PHASE_0.1_ABSCHLUSSBERICHT.md in Drive abgelegt (ID 188pxYVlM-I51c3rIlJ3nufQixODaHaql), SHA256 rückgelesen identisch; Übergaberegel in CLAUDE.md.

## 2026-12-15 – Phase 0.1 (korrigiert): Ruflo-Integration
- Auftrag `PHASE_0.1_PRUEFUNG_UND_AUFTRAG.md` aus Drive gelesen. ENTSCHEIDUNG-001: Ruflo verbindlich.
- Ruflo 3.88.0 projektlokal per `package.json`/`package-lock.json`, MCP-Server in `.mcp.json`.
- Echter Koordinationstest: 5 headless Claude-Code-Läufe mit Ruflo-MCP (Koordinator, Ersteller, Prüfer ×3). 29 Ruflo-Werkzeugaufrufe. Ruflo-Aufgaben: 2 completed, 2 failed (Schreibrecht des Prüfers fehlte; per `task_retry` wiederholt).
- Ergebnisdatei und Prüfbericht (BESTANDEN) in `docs/berichte/phase_0.1_ruflo/`.
- Angezeigter Kostenwert der Läufe gesamt ≈ 2,08 USD (inkl. Vorab-Test 0,19 USD); Abrechnung über die bestehende Claude-Code-Anmeldung, kein zusätzlicher Dienst.
- Blockiert durch Sicherheitsprüfung: automatische MCP-Freigabe und SessionStart-Hook.
- Prüfskripte nach `tools/` übernommen und getestet.
- PHASE_0.1_RUFLO.md in Drive abgelegt (ID 1CXtvREoQs_z1xZtwsUAW__EDRgBKXZ5y), rückgelesen identisch; PR #1 erstellt.

## 2026-12-15 – Ruflo-Nachweise nach Drive übertragen
- Auftrag `RUFLO_NACHWEISE.md`: 4 Nachweisdateien aus Commit 28ad1d2 nach Drive, Rücklesen SHA256 identisch, keine Zugangsdaten. Zählweise 26 vs. 29 erläutert in `docs/berichte/RUFLO_NACHWEISE_UEBERTRAGUNG.md`.

## 2026-12-15 – Phase 1: Bestandsaufnahme
- Auftrag `PHASE_1_AUFTRAG.md` aus Drive. origin/main `06216d7` (PR 2) geprüft, Ruflo 3.88.0 automatisch bereitgestellt, `task_summary` ohne Dialog.
- Netzwerk: gesetze-im-internet.de, bundeswehr.de, man.eu per Proxy gesperrt.
- Titelfolie, PDF, Prüfprogramm: SHA256 bestätigt; Tests T1–T4, Gegenprobe Master-Wappen nicht erkannt.
- ENTSCHEIDUNG-003 (Gestaltung Titelfolie v1), `tools/titelfolie_gegenpruefung.py`, Bericht `docs/berichte/PHASE_1_BESTAND.md`.

## 2026-12-15 – Phase 1.1: sechs genehmigte Maßnahmen
- Auftrag `PHASE_1.1_AUFTRAG.md`. Hosts gesetze-im-internet.de, bundeswehr.de, man.eu in Umgebung „Unterrichtswerkstatt“ ergänzt; alle 6 URLs mit Inhalt gelesen.
- `tools/pruefe_titelfolie_v2.py`, `tools/pruefe_quellenfeld.py`, `tools/titelfolie_testfaelle_v2.py`, `tools/schriften_bereitstellen.sh`.
- Prata/Raleway (OFL) für die Vorschau; BundesSans Office ohne belegte Rechte → Ersatzschrift.
- ENTSCHEIDUNG-004, `docs/berichte/TESTPROTOKOLL_PHASE_1.1.md`, `docs/berichte/PHASE_1.1_ERGEBNIS.md`.

## 2026-12-16 – Phase 1.2: ENTSCHEIDUNG-005
- PR #3 gemergt (`a0eb321`); Arbeitsbranch auf main neu aufgesetzt.
- ENTSCHEIDUNG-005; Regeln in CLAUDE.md. Neue Werkzeuge: `pruefe_quellenverzeichnis.py`, `pruefe_unterricht.py`, `vorschau_rendern.py`, `unterricht_testfaelle_v3.py`; `pruefe_quellenfeld.py` mit 3-Zeilen-Regel.
- Tests 13/13 wie erwartet, Regression Phase 1.1 19/19. Bericht `docs/berichte/PHASE_1.2_ERGEBNIS.md`.

## 2026-12-16 – Phase 1.3: Muster-PPTX im Titelmaster
- Masterbindung und Arbeitsregel in CLAUDE.md (`72884cb`); PDM-Entwurf verworfen.
- Neue Werkzeuge: `muster_phase13.py`, `pruefe_masterbindung.py` (Negativtests N1/N2 wie erwartet).
- Muster 7 Folien: pruefe_unterricht Exit 0, pruefe_masterbindung Exit 0. Bericht `docs/berichte/PHASE_1.3_ERGEBNIS.md`.

## 2026-12-16 – Phase 1.4: ENTSCHEIDUNG-006 und Drive-API-Client
- ENTSCHEIDUNG-006 (Frage und Antwort) in CLAUDE.md und Prüfung A2 (`a17b2fa`, PR #5).
- Drive-API-Client separat ab main: Branch `claude/drive-api-phase14`, PR #6; 10/10 simuliert; Live-Abnahme offen (Anmeldung fehlt).
