# PHASE_1.1_ERGEBNIS – Umsetzung der sechs genehmigten Maßnahmen

Stand: 2026-12-15 · Auftrag: Drive `00 – Technische Einrichtung/PHASE_1.1_AUFTRAG.md` (ID `1t7k7fdruxTZ9g6BikkphwqI99M_9ibrB`)
Umgebung: **Unterrichtswerkstatt** (`env_011n8yaNywGaHjev6UxWPsvV`) · Branch `claude/bold-carson-pwdhqk` · PR [#3](https://github.com/DanielL1980/Unterrichtswerkstatt/pull/3) (offen, kein automatischer Merge)
Ausgangsstand: PR #3 offen, Branch = `a31bcf3` → Weiterarbeit auf dem PR-Branch. Umsetzungs-Commit: `32c9a8bc38a2797722108331b799840bc2d8d8ec`; dieser Bericht folgt im nächsten Commit desselben Branches.
Entscheidung: `docs/entscheidungen/ENTSCHEIDUNG-004_FACHQUELLEN_PRUEFUNG_SCHRIFTEN_QUELLENFELD.md`

## Übersicht je Maßnahme
| Nr. | Maßnahme | Umgesetzt | Wirksam getestet | Offen |
|---|---|---|---|---|
| 1 | Host `www.gesetze-im-internet.de` | ✔ | ✔ alle 4 Verordnungsseiten mit Inhalt (sporadische Verbindungsabbrüche der Gegenstelle) | – |
| 2 | Host `www.bundeswehr.de` | ✔ | ✔ Inhalt gelesen | – |
| 3 | Host `www.man.eu` | ✔ | ✔ Inhalt gelesen | – |
| 4 | Erweiterte Titelfolienprüfung v2 | ✔ | ✔ 19/19 Testfälle wie erwartet | – |
| 5 | Originalschriften für die Vorschau | ✔ Prata, Raleway | ✔ Textbereich-Abweichung 9,47 % → 1,18 % | BundesSans Office: Rechte nicht belegt |
| 6 | Quellenfeld je Quelle ein Absatz | ✔ | ✔ 6 Varianten gerendert und vermessen | Vorgehen bei > 3 Quellen (Entscheidung Daniel) |

## 1–3 Fachquellen
**Ist-Stand vorher** (`get_environment`): limited, Paketregister ✔, MCP ✔, `allowed_hosts: []`, Setup-Skript vorhanden.
**Änderung** (`update_environment`, von Daniel im Dialog bestätigt): nur `add_allowed_hosts` = die drei Hosts.
**Rückgelesen:** limited, Paketregister ✔, MCP ✔, `allowed_hosts` = genau die drei Hosts, Setup-Skript unverändert. Keine Wildcards.
Wirksam in **dieser** Sitzung (ca. 20 s nach Änderung) – kein Sitzungswechsel nötig.

| URL | Ergebnis | Weiterleitung | Seitentitel / Inhalt |
|---|---|---|---|
| https://www.gesetze-im-internet.de/stvo_2013/ | HTTP/2 200, 15 458 B (nach 3 Verbindungsabbrüchen „Connection reset by peer“ der Gegenstelle, ~13 s) | keine | „StVO 2013 - nichtamtliches Inhaltsverzeichnis“ – Anlagen 1–4 gelistet |
| https://www.gesetze-im-internet.de/stvzo_2012/ | HTTP/2 200, 38 280 B | keine | „StVZO - nichtamtliches Inhaltsverzeichnis“ – bis Anlage XXIX/Muster |
| https://www.gesetze-im-internet.de/fev_2010/ | HTTP/2 200, 34 400 B (1 Abbruch vorher) | keine | „FeV - nichtamtliches Inhaltsverzeichnis“ – bis Anlage 18 |
| https://www.gesetze-im-internet.de/fahrschausbo_2012/ | HTTP/2 200, 10 698 B | keine | „FahrschAusbO 2012 - nichtamtliches Inhaltsverzeichnis“ – bis Anlage 7 |
| https://www.bundeswehr.de/ | 301 → 200, 51 451 B (gzip) | → `/de/` | „Bundeswehr: Offizielle Website des deutschen Militärs“ |
| https://www.man.eu/ | 302 → 301 → 200, 511 519 B | → `/global/en/` → `/global/en/homepage.html` | „MAN Trucks, Buses, Vans and Services \| MAN“ |

Unterscheidung: keine Proxy-Sperre mehr (Tunnel „200 Connection Established“), keine leeren Antworten, kein Timeout.
Die Abbrüche bei gesetze-im-internet.de kamen von der Gegenstelle nach aufgebautem Tunnel (curl 35) und traten nur sporadisch auf → Abrufe mit Wiederholung.

## 4 Erweiterte Prüfung der Titelgestaltung
- Ausgangsstand `pruefe_titelfolie.py` (Drive 09, `1QSa5w-4lKDid8NPESCeWLDdRD3vjzSVS`) **unverändert**; PPTX und PDF in Ordner 06 unverändert.
- Neu, separat versioniert: `tools/pruefe_titelfolie_v2.py` (siehe ENTSCHEIDUNG-004 für Prüfumfang).
- Tests an Kopien (`tools/titelfolie_testfaelle_v2.py`), vorher = v1, nachher = v2:

| Fall | v1 | v2 | v2-Meldung (gekürzt) |
|---|---|---|---|
| F01 Original | ✔ 0 | ✔ 0 | Gestaltung stimmt |
| F02 XML-Neuspeicherung, neue IDs/Namen | ✔ 0 | ✔ 0 | Gestaltung stimmt |
| F03 erlaubter Textwechsel (alle 5 Felder) | ✔ 0 | ✔ 0 | Gestaltung stimmt |
| F04 Masterwappen fehlt (T4) | ✘ 0 | ✔ 1 | Master: Wappen klein fehlt |
| F05 Lkw-Foto fehlt | ✔ 1 | ✔ 1 | Lkw-Bild fehlt |
| F06 Lkw verschoben | ✔ 1 | ✔ 1 | Lkw-Bild verschoben (x 8372403 → 8072403) |
| F07 Layout gewechselt | ✘ 0 | ✔ 1 | anderes/verändertes Layout; Hintergrund und Fußband (Layout) fehlen |
| F08 Layout-Hintergrund verschoben | ✘ 0 | ✔ 1 | Layouts verändert; Hintergrund (Layout) verschoben |
| F09 Lkw-Bild ausgetauscht | ✔ 1 | ✔ 1 | Lkw-Bild ausgetauscht (SHA256) |
| F10 Schriftart | ✘ 0 | ✔ 1 | Schriftart Arial statt Prata |
| F11 Schriftgröße | ✘ 0 | ✔ 1 | Größe 2800 statt 3200 |
| F12 Schriftfarbe | ✘ 0 | ✔ 1 | Farbe FFFFFF statt F2E782 |
| F13 großes Wappen fehlt | ✔ 1 | ✔ 1 | Wappen groß fehlt |
| Q1–Q6 Quellenvarianten | ✔ 0 | ✔ 0 | Gestaltung stimmt (Platz prüft `pruefe_quellenfeld.py`) |

Ergebnis: v2 19/19 wie erwartet; v1 übersah 6 Fehlerfälle (F04, F07, F08, F10, F11, F12). Volltabelle: `TESTPROTOKOLL_PHASE_1.1.md`.

## 5 Originalschriften
| Schrift | in PPTX eingebettet | Renderer nutzt Einbettung? | Bereitstellung | Rechte |
|---|---|---|---|---|
| Prata 2.000 | ja (EOT, fsType 0) | **nein** (LibreOffice 24.2 ignoriert eingebettete EOT) | Google Fonts, gleiche Version 2.000, SHA256 gepinnt | SIL OFL 1.1 (Name-Tabelle) ✔ |
| Raleway 4.026 Regular/Bold | ja (EOT, fsType 0) | nein | Google Fonts, gleiche Version 4.026 | SIL OFL 1.1 ✔ |
| BundesSans Office | ja (EOT MTX-komprimiert, fsType 0x0100) | nein | **nicht bereitgestellt** | **nicht belegt** – keine frei zugängliche Quelle; Einbettung belegt kein Installationsrecht |
| Calibri (eingebettet, ungenutzt auf Folie 1) | ja (fsType 8) | – | nicht nötig | – |

- Bereitstellung: `tools/schriften_bereitstellen.sh` (benutzerlokal `~/.local/share/fonts/uw`, keine Systeminstallation, keine Schriftdateien im Repository).
- Tatsächliche Schriftverwendung (pdffonts): Referenz-PDF = BundesSansOffice, Prata-Regular, Raleway-Bold, Raleway-Regular.
  Vorschau vorher = Inter-Regular, Inter-Bold (alles Ersatz). Nachher = Prata-Regular, Raleway-Bold, Raleway-Regular, **Inter-Regular (Ersatz nur für BundesSans Office, Kopfzeile „Kraftfahrausbildungszentrum Potsdam“)**.
- Pixelabweichung zur Referenz-PDF (60 dpi, Schwelle 40): gesamt 3,55 % → 0,65 %; Textbereich 9,47 % → 1,18 %; Kopfzeile 1,35 % → 1,35 % (BundesSans-Ersatz).
- Typografie der freigegebenen Folie unverändert.

## 6 Quellenfeld
- **Berichtigung zu PHASE_1_BESTAND.md, Abweichung 5:** Die Referenz setzt jede Quelle bereits in einen eigenen Absatz (Tabstopp 914 400 EMU). Die dort beschriebene Ein-Zeilen-Darstellung entstand durch meinen damaligen Test T2, nicht durch die Vorlage.
- Arbeitskopien: je Quelle ein Absatz, Absatz-/Laufformat aus der Referenz übernommen, Position unverändert (v2 bestätigt).
- Messung (`tools/pruefe_quellenfeld.py`, LibreOffice-Rendering, Feld unten 322,7 pt, Leitung oben 367,7 pt, Feld rechts 546,7 pt, Lkw links 659,2 pt):

| Variante | Zeilen | Befund |
|---|---|---|
| Q1 Referenzquellen (3) | 3 | passt |
| Q2 kurz (1) | 1 | passt |
| Q3 mittel (4) | 4 | **Platzmangel:** 17,3 pt unter das Feld |
| Q5 fünf kurz (5) | 5 | **Platzmangel:** 34,9 pt unter das Feld, Leitung noch frei |
| Q6 drei lange (3) | 3 | **Platzmangel:** 186,8 pt breiter als Feld, ragt 74,3 pt ins Lkw-Bild |
| Q4 sechs lange (6) | 6 | **Platzmangel:** 52,4 pt unter Feld, überdeckt Leitung (7,4 pt), ragt 112,3 pt ins Lkw-Bild |

- Keine Quelle entfernt, keine Schrift verkleinert. Ursache Breite: `wrap="none"` im Quellenfeld der Vorlage.

## Drive-Ablage (zurückgelesen, SHA256 identisch)
| Datei | Ordner | Link | SHA256 |
|---|---|---|---|
| ENTSCHEIDUNG-004_…md | 00 | https://drive.google.com/file/d/1o4q6Sj2lP4s6sCRY_JuTtWhJUg6m7zAW/view | `a630d610319bab8d9383536b3cddb2e5769a4933c797b970495678cfa4663e2c` |
| TESTPROTOKOLL_PHASE_1.1.md | 09 | https://drive.google.com/file/d/15fpi81dvSOl_sKRkSg369rljxRBKmi6I/view | `57fd9e5b63760f47700a0f18c036b0f38ef10359482d842988daaa8aa00b019b` |
| pruefe_titelfolie_v2.py | 09 | https://drive.google.com/file/d/18Oo5ZtDS0G3E04MzNTKBH_J1fgbik-Ya/view | `65caa1a8f1c060cbec5cba268208014ac0fe3877d737f8ed64878c6698eb46b7` |
| pruefe_quellenfeld.py | 09 | https://drive.google.com/file/d/1jadWkCucj13dJJQf7hMOTDafcualo1qY/view | `6cc4a89c99e18c40f78f11a518efd26600d44aa7163a6258e614a9308d0fb794` |
| titelfolie_testfaelle_v2.py | 09 | https://drive.google.com/file/d/1wZyVcIUXsDzZ8rlgxIcdJa6PyBwZDaw2/view | `aa1cd431e268ed827a794e419d13c44f841f275e0c2c1551b6475c9c5aceee57` |
| schriften_bereitstellen.sh | 09 | https://drive.google.com/file/d/1VKt3XRVfZ-hO1obh8XMGbkEqVWknLfjz/view | `0219194550baeb9b60a333d936f56fbdb538a864e6ab14535b39cfd957a9e8f6` |
| PHASE_1.1_testergebnis.json | 09 | https://drive.google.com/file/d/1YaV_tC2sIbBFinNuK2w02pr4E7RNHRFP/view | `0c397dd2b3b181d554fd76aab349172e388be0fa8505384134596316a25ac338` |
| PHASE_1.1_Vergleichsvorschau.png | 09 | https://drive.google.com/file/d/16MAbdsO9SEBLgN_WcmWp7SSg1TuCd1hY/view | `97380dd34075f26d22d051c7ce0dffb415d16f13bba2e03fa8e9517388812611` |
| PHASE_1.1_ERGEBNIS.md (dieser Bericht) | 00 | Link und SHA256 in der PR-#3-Beschreibung (eigene Prüfsumme nicht in sich selbst darstellbar) | – |

## Ruflo-Aufgaben
| Aufgabe | ID | Status |
|---|---|---|
| M1–3 Hosts, Rücklesen, 6 URLs | `task-1797368864786-vjskrb` | completed |
| M4 Prüfung v2 | `task-1797368864805-zzcz8x` | completed |
| M5 Originalschriften | `task-1797368864821-9gv74k` | completed (BundesSans offen) |
| M6 Quellenfeld | `task-1797368864836-jnervu` | completed |
| Übergabe | `task-1797368864849-sg6121` | in_progress bei Berichtserstellung; Abschluss nach Drive-Rücklesen |

Keine Unterrichtsdateien, Testkopien oder Schriftdateien im Repository. Altprojekt nicht berührt. Abgeschlossene Agententests nicht wiederholt.

## Verbleibende Schritte (Daniel)
1. BundesSans Office: Nutzungsrecht und zulässige Bezugsquelle für die Vorschau klären – oder Ersatzschrift für die Vorschau akzeptieren.
2. Regel für Quellen über 3 Zeilen bzw. über Feldbreite festlegen (kürzen, zusammenfassen, auf Folie 2 verweisen).
3. PR #3 prüfen und manuell mergen.
