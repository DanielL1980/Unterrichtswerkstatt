# PHASE_1_BESTAND – Unterrichtswerkstatt 3.0, Phase 1 (erster Arbeitsauftrag)

Stand: 2026-12-15 · Auftrag: Drive `00 – Technische Einrichtung/PHASE_1_AUFTRAG.md` (ID `1pIbtmN87Yd85FPZaZRqbgjC7_D67ql9x`)
Umgebung: Cloudumgebung **Unterrichtswerkstatt** (`env_011n8yaNywGaHjev6UxWPsvV`), frische Sitzung, Netzwerk „limited“, keine Zusatz-Hosts.
Arbeitsbranch: `claude/bold-carson-pwdhqk` · Pull Request: [#3](https://github.com/DanielL1980/Unterrichtswerkstatt/pull/3) (ohne automatischen Merge)
Gesamtergebnis: **Teilblockade** – Auftrag 1 und 3 erfüllt, Auftrag 2 durch Proxy-Sperre blockiert.

## 1. origin/main und PR 2
| Prüfpunkt | Befund |
|---|---|
| origin/main | `06216d7861f95253ada86793b058c7c3edf64e65` – „Merge pull request #2 … phase-0.3-ruflo-autostart“ (Merge-Commit, kein Squash) |
| Inhalt PR 2 (Diff `cea8bf7..06216d7`) | 8 Dateien, +269/−2: `.claude/settings.json`, `.mcp.json`, `CLAUDE.md`, `PHASE_0.3_STARTBERICHT.md`, `ENTSCHEIDUNG-002_RUFLO_AUTOSTART.md`, `tools/mcp_handshake_test.py`, `tools/ruflo-mcp.sh`, `tools/setup.sh` – inhaltlich vorhanden |
| Ruflo-Version | `ruflo v3.88.0` (`node_modules/.bin/ruflo --version`; MCP `system_status`: 3.88.0) |
| Startskript | `.mcp.json` → `bash ${CLAUDE_PROJECT_DIR}/tools/ruflo-mcp.sh` → `node_modules/.bin/ruflo mcp start` (Prozess lief, PID 695) |
| Projektbezogene Freigabe | `.claude/settings.json`: `"enabledMcpjsonServers": ["claude-flow"]` – keine globale Freigabe, kein `enableAllProjectMcpServers` |
| Bereitstellung | `node_modules/ruflo` um 20:58:26 UTC vor Sitzungsbeginn durch Setup-Skript angelegt; `/opt/uw-ruflo` nicht benötigt |
| Interaktiver Aufruf `task_summary` | Erfolgreich ohne Bestätigungsdialog. Hinweis: Sitzung lief im Auto-Modus; ob im Standardmodus ein Werkzeugdialog erscheint, ist damit nicht belegt. Kein Dialog zur Server-Freigabe. |
| Manuelle Installation | **nicht erforderlich**, nicht durchgeführt |

## 2. Erreichbarkeit amtlicher und externer Seiten
Je ein lesender `curl -L`-Abruf (Timeout 20 s), Netzwerkeinstellungen unverändert.
| URL | Status | Weiterleitung | Seitentitel | Ursache |
|---|---|---|---|---|
| https://www.gesetze-im-internet.de/stvo_2013/ | kein HTTP-Status (CONNECT 403) | – | – | **Proxy-Sperre** (`connect_rejected`), 0,29 s |
| https://www.gesetze-im-internet.de/stvzo_2012/ | dto. | – | – | **Proxy-Sperre**, 0,28 s |
| https://www.gesetze-im-internet.de/fev_2010/ | dto. | – | – | **Proxy-Sperre**, 0,28 s |
| https://www.gesetze-im-internet.de/fahrschausbo_2012/ | dto. | – | – | **Proxy-Sperre**, 0,28 s |
| https://www.bundeswehr.de/ | dto. | – | – | **Proxy-Sperre**, 0,28 s |
| https://www.man.eu/ | dto. | – | – | **Proxy-Sperre**, 0,30 s |

- Kein Timeout, kein lesbarer Inhalt. Antwort kam vom Agenten-Proxy („this session's network settings don't allow this host“).
- **Fehlende Domains:** `www.gesetze-im-internet.de`, `www.bundeswehr.de`, `www.man.eu`.
- Der Proxy schlug die Freigabe per `update_environment` vor – laut Auftrag nicht ausgeführt. Keine Umgehung (kein Fremdabruf).

## 3. Bestandsaufnahme und Gegenprüfung der Gestaltung
### 3.1 Erreichbarkeit und Prüfsummen (alle Dateien erreichbar)
| Datei | Datei-ID | SHA256 (nachgerechnet) | Vorgabe |
|---|---|---|---|
| `01_Verbindliche_Titelfolie_KfAusbZ_Potsdam.pptx` (Ordner 06) | `1dxopyHNACK6gh76xnm2_ZqMZqgMefhKl` | `6faed122…c4c80ed` | ✔ identisch |
| `02_Referenz_Titelfolie_KfAusbZ_Potsdam.pdf` (Ordner 06) | `1enRjyvuR1v_FfilT-4zfB4L57KnByRUh` | `92cac580…b6b3e266` | ✔ identisch |
| `pruefe_titelfolie.py` (Ordner 09) | `1QSa5w-4lKDid8NPESCeWLDdRD3vjzSVS` | `f24d8649…d689d4944` | ✔ identisch |

### 3.2 Inventar Titelfolie
- 1 Folie, 16:9, 1 Master, Layouts „Slide master 1“ (genutzt) und „Titelfolie“.
- Master: Kopfband (`Grafik 8`), **Wappen klein oben links** (`Grafik 9`, PNG 2000×2000), Hintergrund (`Grafik 10`), Fußband (`Grafik 12`), Text „Kraftfahrausbildungszentrum Potsdam“ (BundesSans Office 14 pt, weiß).
- Folie 1: **Lkw-Bild** (`Image 0`, JPEG 1440×2160), **großes Wappen mit Spiegelung** (`Grafik 7`, PNG 382×910),
  Thema `Text 0` (Prata 32 pt fett, #F2E782), Untertitel `Text 3` (Raleway 14,67 pt), Klasse/Dauer `Text 1` (Prata 13,33 pt),
  Quellen `Textfeld 8` (Prata 14,67 pt, Tabulatoren), Leitung `Textfeld 9` (Prata 14,67 pt).

### 3.3 Tests an Kopien (Werkzeug `tools/titelfolie_gegenpruefung.py`, Prüfprogramm unverändert aus Drive)
| Fall | Änderung | Exit | Ausgabe Prüfprogramm | Bewertung |
|---|---|---|---|---|
| T1 | Bytekopie, unverändert (SHA identisch Referenz) | 0 | „Struktur stimmt …“ | ✔ erwartet |
| T2 | nur Texte: Thema, Untertitel, Klasse/Dauer, Quellen, Leitung (Testwerte) – nur `slide1.xml` geändert, Master/Layouts/Medien byte-identisch | 0 | „Struktur stimmt …“ | ✔ erwartet |
| T3 | **Gegenprobe:** Lkw-Bild auf Folie 1 entfernt | 1 | „Abweichung auf Folie 1 – Bilder oder Bildpositionen“ | ✔ erkannt |
| T4 | **Zusatz-Gegenprobe:** Wappen im Master entfernt | 0 | „Struktur stimmt …“ | ✘ **nicht erkannt** |

### 3.4 Vergleich gerenderte Vorschau (LibreOffice → PNG, 60 dpi) gegen Referenz-PDF
| Fall | Pixel mit Abweichung > 40 | Sichtbefund |
|---|---|---|
| T0/T1 Referenz | 3,55 % | Layout, Bilder, Positionen deckungsgleich; Schrift abweichend (Ersatzschrift) |
| T2 angepasst | 3,60 % | nur Texte geändert, Gestaltung erhalten |
| T3 ohne Lkw | 24,39 % | Lkw-Bild fehlt sichtbar |
| T4 ohne Wappen | 3,92 % | kleines Wappen oben links fehlt sichtbar |

Grundabweichung 3,55 %: Schriften **Prata, Raleway, BundesSans Office** im Container nicht installiert → Ersatzschrift in der Vorschau. Kein Fehler der Vorlage.

### 3.5 Entscheidung
`docs/entscheidungen/ENTSCHEIDUNG-003_GESTALTUNG_TITELFOLIE.md` (Version 1) mit Datei-IDs und Prüfsummen. Master und Titelfolie nicht ausgetauscht. Keine Unterrichtsdatei und keine Testkopie im Repository; keine vollständige Präsentation erzeugt.

## 4. Ruflo-Aufgaben
| Aufgabe | ID | Status |
|---|---|---|
| P1-A1 origin/main, PR 2, task_summary | `task-1797368357040-qpwix1` | completed |
| P1-A2 Netzwerkprüfung | `task-1797368357061-kqdlo5` | **failed** (Proxy-Sperre; kein `task_retry`, da ohne Netzwerkänderung nicht lösbar) |
| P1-A3 Bestand/Gegenprüfung Gestaltung | `task-1797368357076-9v4pdz` | completed |
| P1-A3.1 Kopietests T1/T2 | `task-1797368417362-q9sfik` | completed |
| P1-A3.2 Gegenprobe T3/T4 | `task-1797368417380-q19rlw` | completed (mit Befund T4) |
| P1-A3.3 Render-Vergleich | `task-1797368417400-ylyf8p` | completed |
| P1-A4 Branch, PR, Drive-Bericht | `task-1797368357091-vfq8hl` | in_progress bei Berichtserstellung; Abschluss nach Drive-Rücklesen |

Abgeschlossene Agententests aus Phase 0.1 nicht wiederholt.

## 5. Abweichungen
1. Auftrag 2 nicht ausführbar: drei Domains per Proxy gesperrt.
2. Prüfprogramm erkennt Änderungen an Master/Layouts nicht (T4).
3. Prüfprogramm prüft keine Schriftarten/-größen/-farben, nur Positionen von Textfeldern.
4. Projektschriften fehlen im Container → Vorschau nur eingeschränkt aussagekräftig beim Schriftbild.
5. Quellen-Feld nutzt Tabulator-Umbruch; abweichende Quellenzahl/-länge kann den Zeilenumbruch verändern (T2: zwei Quellen in einer Zeile).
6. `task_summary` ohne Dialog im Auto-Modus – Standardmodus nicht separat belegt.

## 6. Erforderliche Schritte (Entscheidung Daniel)
1. Hosts `www.gesetze-im-internet.de`, `www.bundeswehr.de`, `www.man.eu` in der Umgebung „Unterrichtswerkstatt“ freigeben – oder Gesetzestexte als Dateien in Ordner 05 ablegen.
2. Prüfprogramm erweitern: Hash von `slideMaster*.xml`, `slideLayout*.xml` und Master-Medien gegen Referenz; optional Schriftname/-größe je Textfeld.
3. Schriftdateien Prata, Raleway, BundesSans Office (Lizenz prüfen) für Rendervorschau bereitstellen.
4. Regel für Quellenfeld festlegen (je Quelle eigener Absatz oder fester Tabulator-Umbruch).
5. PR prüfen und manuell mergen.
