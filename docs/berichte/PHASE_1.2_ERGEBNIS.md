# PHASE_1.2_ERGEBNIS – ENTSCHEIDUNG-005: Vorschau-Ersatzschrift, Titelquellen, Quellenverzeichnis

Stand: 2026-12-16 · Auftrag: Drive `00 – Technische Einrichtung/PHASE_1.2_AUFTRAG.md` (ID `1UI8F7qE3FEEdYUCpRVidl2_aGI2UJ7UZ`)
Ausgangsstand: PR #3 gemergt (`a0eb3218b866f05db10560c150c09e0533c5d117`); Arbeitsbranch `claude/bold-carson-pwdhqk` neu auf `main` aufgesetzt.
Umsetzungs-Commit: `0d6d9de6342a4511cae8c44f50c038fccb893c44` · Pull Request: [#4](https://github.com/DanielL1980/Unterrichtswerkstatt/pull/4) (offen, kein eigenständiger Merge). Dieser Bericht folgt im nächsten Commit desselben Branches.
Freigegebene Vorlage (SHA256 `6faed122…c4c80ed`) und Altprojekt unverändert.

## 1. Umsetzung je Entscheidungspunkt
| Punkt | Umsetzung | Status |
|---|---|---|
| 1 Inter nur als Vorschau-Ersatz für BundesSans Office, Kennzeichnung außerhalb der Folie | `tools/vorschau_rendern.py`: Hinweisleiste unter jedem Folienbild mit Ersatz laut pdffonts je Seite; unzulässiger Ersatz wird mit „ACHTUNG“ markiert. PPTX-Schrift wird von `pruefe_titelfolie_v2.py` überwacht. | umgesetzt, wirksam getestet |
| 2 Titel: höchstens 3 kurze Hauptquellen, je Quelle ein Absatz, keine Auffüllung | `tools/pruefe_quellenfeld.py` (3-Zeilen-Regel nach Absätzen und Rendering), `tools/pruefe_quellenverzeichnis.py` (nur Hauptquellen aus `quellen.json`) | umgesetzt, wirksam getestet |
| 3 Vollständiges Quellenverzeichnis am Ende, bei Bedarf mehrere Folien | `tools/pruefe_quellenverzeichnis.py` (Schlussfolien „Quellenverzeichnis“, Vollbelege aller Haupt- und Fachquellen, Quellenangaben der Inhaltsfolien belegt) | umgesetzt, wirksam getestet |
| Regeln verbindlich übernehmen | `docs/entscheidungen/ENTSCHEIDUNG-005_…md`, Abschnitt „Unterrichtserstellung und -prüfung“ in `CLAUDE.md`, Gesamtprüfung `tools/pruefe_unterricht.py` | umgesetzt |

## 2. Testergebnisse (Arbeitskopien, `tools/unterricht_testfaelle_v3.py` → `tools/pruefe_unterricht.py`)
| Fall | Erwartung | Ergebnis | auslösende Teilprüfung |
|---|---|---|---|
| B01 eine Hauptquelle | besteht | ✔ besteht | – |
| B02 drei Hauptquellen, sechs Fachquellen, Verzeichnis über 2 Folien | besteht | ✔ besteht | – |
| B03 Fachquellen trotz freiem Platz auf dem Titel | Fehler | ✔ erkannt | Verzeichnisprüfung: „Fachquelle – keine Auffüllung“; Quellenfeld: zu breit |
| B04 überlanger Titeleintrag (Vollbeleg) | Fehler | ✔ erkannt | Quellenfeld: 388,7 pt zu breit, ragt ins Lkw-Bild |
| B05 dieselbe Quelle als Kurzbeleg | besteht | ✔ besteht | – |
| B06 vierte Titelzeile | Fehler | ✔ erkannt | Quellenfeld: 4 Absätze/4 Zeilen; Verzeichnisprüfung: vierte Zeile benannt |
| B07 Überlappung (Umbrüche → 6 Zeilen) | Fehler | ✔ erkannt | Quellenfeld: überdeckt Leitung 7,4 pt |
| B08 Fachquelle fehlt im Schlussverzeichnis | Fehler | ✔ erkannt | Verzeichnisprüfung: „Fachquelle fehlt“ |
| B09 Titelgrundlage fehlt im Schlussverzeichnis | Fehler | ✔ erkannt | Verzeichnisprüfung: „Titelgrundlage fehlt“ |
| B10 PPTX-Schrift Quellenfeld → Inter | Fehler | ✔ erkannt | v2: „Schriftart Inter statt Prata“ |
| B11 PPTX-Schrift Master BundesSans → Inter | Fehler | ✔ erkannt | v2: „Schriftart Inter statt BundesSans Office“ |
| B12 unbelegte Quellenangabe auf Inhaltsfolie | Fehler | ✔ erkannt | Verzeichnisprüfung: „nicht in quellen.json belegt“ |
| B13 Quellenverzeichnis nicht am Ende | Fehler | ✔ erkannt | Verzeichnisprüfung: „nicht am Ende“ |

**13/13 wie erwartet.** Regression Phase 1.1 mit erweiterter Quellenfeldprüfung: **19/19** (`pruefe_titelfolie_v2.py` unverändert weiter genutzt).
Vorschau B02: Folien 1–4 gerendert mit Prata, Raleway, Inter; Kennzeichnung „BundesSans Office → Inter“ auf allen 4 Folien, kein unzulässiger Ersatz.
Details: `TESTPROTOKOLL_PHASE_1.2.md`.

## 3. Drive-Ablage (zurückgelesen, SHA256 identisch)
| Datei | Ordner | Link | SHA256 |
|---|---|---|---|
| ENTSCHEIDUNG-005_VORSCHAU_TITELQUELLEN_QUELLENVERZEICHNIS.md | 00 | https://drive.google.com/file/d/1GHzEvyIbT1h7Zgf7lkpf1cV9y0n6391z/view | `b6a4b835d9f6555e25b7e20141df1db1e0b258b5550681777accd2a5298515e5` |
| TESTPROTOKOLL_PHASE_1.2.md | 09 | https://drive.google.com/file/d/1r343bMcyVT4cbin9OHTcnKH49CdHI6v9/view | `3401348a33e752eb84ef2108883cc1d528ae55182afc287381e072d977f5e623` |
| PHASE_1.2_testergebnis.json | 09 | https://drive.google.com/file/d/1MIL7Ru3SIVnGn1dyt1ceEKmHieDE__TG/view | `7d42b4b49a57439cddb2e7e98a6be58bf3b31bf8b7966ebfd36e7849d2dfd145` |
| PHASE_1.2_Vergleichsvorschau.png | 09 | https://drive.google.com/file/d/1yBqaLq1PX3RWQF4B_PawqHgNgRxr6RZN/view | `c0e54452d94af9f63cbacf811784fab359723dfa28a08c1e66b796e9f08c785a` |
| PHASE_1.2_Arbeitskopie_B02_Sichtpruefung.pptx | 09 | https://drive.google.com/file/d/1KvIYjVLg4jQwjGYMpgmI3i9ySjR6RuFM/view | `dcbbc2527880188f346a9dc5352e330e4d228923ad53950d5c46fd016de7641c` |
| PHASE_1.2_Arbeitskopie_B02_quellen.json | 09 | https://drive.google.com/file/d/1fAaGop-ycPdX6e9psIXXaJ60z9Yz41pJ/view | `335773d0a7ab6c22d953544fde431e2805802f3e75bcfdc63d35672070e3546d` |
| pruefe_quellenverzeichnis.py | 09 | https://drive.google.com/file/d/1KwReXW3RJ13t5sEqG26oqjYhUHE1cP8d/view | `8aa190398e2db5b821c98537f93ed44984677ae3af070b25556ae832ef78e1b2` |
| pruefe_unterricht.py | 09 | https://drive.google.com/file/d/1SEMp_OQYTtAZnP4yJnPvkDreC7SEtHn1/view | `683a42164b163bd734928c8fd83cd71cc5a71f4a253795e1784701dd918f830c` |
| vorschau_rendern.py | 09 | https://drive.google.com/file/d/1WxodEnTegEehBSTARrUcxHPSSHswT3tM/view | `ffa127dd0166ca014b31c2975af159c133d8d378dd24041051ecd3a037f86528` |
| pruefe_quellenfeld_v1.2.py | 09 | https://drive.google.com/file/d/1rciZLQiHb0PvgdJw2PhcFwiYXcnblrHm/view | `22014f829f6f6c5eb80a87c24c55c8a8c14edb3ad8d4cdd86011594722dbea6b` |
| unterricht_testfaelle_v3.py | 09 | https://drive.google.com/file/d/1IkYd4juAePnqM0uD-9_wEr6pdUbt4HpP/view | `3ce511738883374d272e5325c61dee614d73b8850c07f3d9eabb48c2f62b36f9` |
| PHASE_1.2_ERGEBNIS.md (dieser Bericht) | 00 | Link und SHA256 in der PR-#4-Beschreibung | – |

## 4. Ruflo-Aufgaben
| Aufgabe | ID | Status |
|---|---|---|
| ENTSCHEIDUNG-005 und Regeln | `task-1797399173804-lfjg6a` | completed |
| Vorschau-Kennzeichnung | `task-1797399173831-yo0skd` | completed |
| Prüfwerkzeuge Titelquellen/Verzeichnis | `task-1797399173849-j0s8ju` | completed |
| Tests an Arbeitskopien | `task-1797399173865-aa9noc` | completed |
| Übergabe | `task-1797399173881-w5yp9f` | completed nach Rücklesen dieses Berichts |

## 5. Sichtprüfung durch Daniel in PowerPoint (keine Freigabe vorweggenommen)
**Datei:** `PHASE_1.2_Arbeitskopie_B02_Sichtpruefung.pptx` (Drive 09, ID `1KvIYjVLg4jQwjGYMpgmI3i9ySjR6RuFM`) – Testexemplar, kein Unterricht.
| Folie | Prüfkriterien |
|---|---|
| 1 (Titel) | Gestaltung identisch zur Referenz-PDF: Wappen klein/groß, Lkw-Bild, Kopf-/Fußband, Hintergrund, Positionen. Kopfzeile „Kraftfahrausbildungszentrum Potsdam“ in **BundesSans Office** (in der Vorschau nur ersetzt). Quellenfeld: genau 3 Absätze, Einzug am Tabstopp bündig, kein Text außerhalb des Feldhintergrunds, Leitungsangabe frei. Schriftgrößen unverändert. |
| 2 (TEST-Inhaltsfolie) | Nur Funktionsnachweis: Quellenzeile am Folienfuß lesbar und innerhalb der Folie. Gestaltung von Inhaltsfolien ist **nicht** festgelegt. |
| 3 (Quellenverzeichnis 1/2) | 7 Einträge vollständig sichtbar, Umbrüche langer Einträge lesbar, kein Überlauf, Überschrift „(1/2)“. |
| 4 (Quellenverzeichnis 2/2) | 2 Einträge, Überschrift „(2/2)“; zusammen mit Folie 3 alle 3 Vollbelege und 6 Fachquellen. |

## 6. Offene Punkte
1. Sichtprüfung der Arbeitskopie B02 in PowerPoint (Folien 1–4) durch Daniel.
2. Gestaltung von Inhalts- und Schlussfolien verbindlich festlegen – die Testfolien sind nur Platzhalter (Prata/Raleway frei gewählt).
3. Zitierform der Vollbelege (Fassung/Stand, Abrufdatum) festlegen.
4. Überlaufprüfung für Schlussfolien ergänzen, sobald deren Gestaltung feststeht.
5. Der Abgleich Titel ↔ Verzeichnis beruht auf der je Unterricht gepflegten `quellen.json`; ob eine Fachquelle tatsächlich verwendet wurde, prüft das Werkzeug nur über die Quellenangaben auf den Folien.
6. PR #4 prüfen und manuell mergen.
