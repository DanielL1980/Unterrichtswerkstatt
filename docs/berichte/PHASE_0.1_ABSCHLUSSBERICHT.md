# PHASE 0.1 – ABSCHLUSSBERICHT

Projekt: Unterrichtswerkstatt 3.0
Datum: 2026-12-15
Repository: DanielL1980/Unterrichtswerkstatt, Branch `claude/funny-heisenberg-q3tu92`
Ergebnis-Commit Phase 0.1: `b9a7c1e`
Drive-Ablage: Unterrichtswerkstatt 3.0 / 00 – Technische Einrichtung

## Zusammenfassung
- 3 native Subagenten ausgeführt, alle abgeschlossen (je ≈ 67–70 k Tokens).
- Ruflo 3.88.0 geprüft und isoliert installiert; keine echte Agentenausführung ohne Claude-Code-Integration. Native Subagenten bevorzugt.
- Google Drive: Ordnerstruktur angelegt, PPTX-Rundlauf bitidentisch (SHA256).
- TEST-ENTSCHEIDUNG-001 im Repository versioniert.

## Verbleibende Probleme
- Neue Cloud-Sitzungen klonen `main`; Branch-Inhalte (inkl. CLAUDE.md) erst nach Merge automatisch verfügbar.
- `npm audit signatures` blockiert (Host `tuf-repo-cdn.sigstore.dev` gesperrt).
- Ruflo-Test innerhalb Claude Code nicht durchgeführt; Ruflo-Tokenverbrauch nicht gemessen.
- Microsoft-Schriften fehlen (Ersatz durch Carlito/Liberation).
- Wiederauffinden von TEST-ENTSCHEIDUNG-001 in unabhängiger Sitzung noch nicht verifiziert.

---

Arbeitsdateien lagen im Sitzungs-Scratchpad (nicht persistent, nicht im Repo).

## 1. Native Subagenten
Drei `general-purpose`-Subagenten parallel im Hintergrund gestartet.

| Agent | Thema | Tokens | Tool-Aufrufe | Dauer |
|---|---|---|---|---|
| A | PPTX-Erstellung | 67 010 | 5 | 32,7 s |
| B | Visuelle PPTX-QS | 68 067 | 5 | 41,2 s |
| C | Persistenz von Regeln | 70 249 | 7 | 32,8 s |

### Agent A – Ergebnisse
- python-pptx 1.0.2 global vorhanden (inkl. lxml, Pillow); pptxgenjs 4.0.1 lokal installierbar (npm audit: 2× high in `image-size`, nur bei nicht vertrauenswürdigen Bildern relevant).
- Je eine Test-PPTX erzeugt (py 33 KB, js 45 KB), Konvertierung `soffice --headless` → PDF erfolgreich, Umlaute korrekt.
- Schriftersatz: Calibri → Carlito, Arial → Liberation Sans. Microsoft-Schriften fehlen.
- Empfehlung: python-pptx. Ungetestet: echte Master-Vorlage, Tabellen/Bilder/Animationen.

### Agent B – Ergebnisse
- Kette PPTX → PDF (soffice) → PNG (pdftoppm) funktioniert; Folien-PNG mit dem Read-Tool visuell beurteilbar.
- Prüfskript fand alle 4 absichtlich eingebauten Fehler: Randüberschreitung, Überlappung, Schrift < 18 pt, Kontrast 1,67:1 (< 4,5:1).
- Grenzen: Überlappung nur per Bounding-Box (Fehlalarme), Kontrast nur gegen Weiß, LibreOffice ≠ PowerPoint.
- **Korrektur durch Hauptsitzung:** Agent B meldete python-pptx als „fehlend“ und installierte es lokal. Gegenprüfung (`python3 -c "import pptx"`, `pip show`) bestätigt: python-pptx 1.0.2 ist global vorhanden. Aussage von Agent B war falsch.

### Agent C – Ergebnisse
- `~/.claude` wird beim Containerstart neu aufgebaut (Zeitstempel), nicht durch zweite Sitzung verifiziert.
- Kontoweite Skills/Plugins werden synchronisiert (`~/.claude/skills/synced`, `plugins/synced`).
- Persistenz nur über gepushte Git-Inhalte; neue Sitzungen klonen `main`.
- Empfehlung: `CLAUDE.md` + `docs/entscheidungen/` (ADR) im Repo, Merge nach `main`. Setup-Skript nur für Werkzeuge, Drive nicht für Regeln.

## 2. Ruflo 3.88.0
### Herkunft
| Kriterium | Befund |
|---|---|
| Herausgeber npm | `ruvnet` (einziger Maintainer, auch Publisher) |
| Repository | github.com/ruvnet/ruflo, Lizenz MIT |
| Veröffentlicht | 2026-12-14 |
| Signatur / Provenance | Registry-Signatur + SLSA-Provenance-Attestation vorhanden |
| `npm audit signatures` | **nicht abschließbar** – Host `tuf-repo-cdn.sigstore.dev` vom Proxy blockiert |
| `npm audit` | 0 bekannte Schwachstellen |

### Abhängigkeiten
- `ruflo` (3 Dateien, 55 KB) ist ein Wrapper um `@claude-flow/cli` 3.88.0 (33 direkte + 16 optionale Abhängigkeiten).
- Installation: 625 Pakete, **1,5 GB** `node_modules`, 41 s.
- Install-Skript: nur `@claude-flow/cli` → `postinstall.cjs`; manuell gelesen: patcht lokal `agentdb`-Dateien, kein Netzwerk, kein Prozessstart.

### Testinstallation (isoliert)
- Ort: Scratchpad-Verzeichnis, `npm install --save-exact ruflo@3.88.0`. Keine globale Installation, Repo unberührt.
- `ruflo init` würde standardmäßig `~/.claude/CLAUDE.md` ergänzen und Claude-Code-Plugins installieren. Daher ausgeführt mit `--minimal --no-global --no-mods --no-plugin-install --no-signup --no-telemetry-prompt` und umgelenktem `HOME`.
- Erzeugt im Testprojekt: `CLAUDE.md`, `.mcp.json`, `.claude/settings.json` (Hooks, Permissions), 6 Skills, `.claude-flow/`.

### Koordinationstest
| Schritt | Ergebnis |
|---|---|
| `swarm init --topology hierarchical --max-agents 3` | OK |
| `agent spawn` researcher/reviewer/coder | OK, Status `idle` |
| `task create` | angelegt, bleibt `pending`, 0 % |
| `swarm status` | 0 Tasks, 0 Nachrichten (inkonsistent zu `task list`) |
| `doctor` | 27 bestanden, 9 Warnungen |
| MCP-Server (`ruflo mcp start`, JSON-RPC `tools/list`) | 400 Werkzeuge, Schemata ≈ 316 KB |

Befund: Die CLI verwaltet Agenten und Aufgaben nur als Metadaten. Tatsächliche Arbeit
leistet Ruflo nur über Claude Code (MCP + Hooks) bzw. ein LLM. Ein Test innerhalb von
Claude Code hätte einen Neustart der Sitzung mit Ruflo-Konfiguration erfordert und
wurde **nicht durchgeführt**. Kein API-Schlüssel gesetzt, keine kostenpflichtigen Aufrufe.

## 3. Vergleich Ruflo ↔ native Subagenten
| Kriterium | Native Subagenten | Ruflo 3.88.0 |
|---|---|---|
| Funktion (getestet) | 3 Agenten haben real gearbeitet, Dateien erzeugt, Berichte geliefert | Agenten/Tasks angelegt, keine Ausführung ohne Claude-Code-Integration |
| Zuverlässigkeit | 3/3 abgeschlossen; 1 sachlicher Fehler (Agent B) | Statusanzeigen widersprüchlich (`task list` vs. `swarm status`) |
| Tokenverbrauch | ≈ 67–70 k je Agent (gemessen) | nicht gemessen; 400 MCP-Werkzeuge ≈ 316 KB Schema (grobe Schätzung ≈ 80 k Tokens, falls vollständig geladen – nicht verifiziert) |
| Einrichtung | keine | 1,5 GB, 625 Pakete, Eingriffe in `CLAUDE.md`, `.claude/settings.json`, `.mcp.json`, Hooks |
| Risiko | gering | hoher Abhängigkeitsumfang, Standard-`init` schreibt global |

Bewertung: Für dieses Projekt sind native Subagenten derzeit ausreichend. Ruflo bietet
keinen nachgewiesenen Mehrwert in dieser Umgebung.

## 4. Google Drive
| Schritt | Ergebnis |
|---|---|
| Suche nach bestehendem Ordner „Unterrichtswerkstatt“ | keiner vorhanden |
| Ordner `Unterrichtswerkstatt 3.0` (Hauptverzeichnis) | angelegt – https://drive.google.com/drive/folders/1xq1amssecoPDT0rcQHGfUO0_xdufTIbe |
| Unterordner `00 – Technische Einrichtung` | angelegt – https://drive.google.com/drive/folders/1JPjlPG9_w-efvrUA6SuQi5xqky3RDami |
| Test-PPTX (3 Folien, python-pptx) | hochgeladen ohne Konvertierung – https://drive.google.com/file/d/1Z7gDZNBRgyua-m01Y8apjd053yOS0MI9/view |
| Größe lokal / Drive / Download | 30 105 / 30 105 / 30 105 Bytes |
| SHA256 lokal | `efc55312bc9eefc75dba59586c87bce0c55762f0f665536a3938727ea046f3a7` |
| SHA256 Download | identisch, `cmp` ohne Abweichung, 3 Folien lesbar |

Bestehende Drive-Inhalte wurden nicht verändert.

## 5. Dauerhafte Speicherung
`docs/entscheidungen/TEST-ENTSCHEIDUNG-001.md` angelegt. Wiederauffinden in neuer Sitzung: noch offen (siehe OFFENE_AUFGABEN.md).
