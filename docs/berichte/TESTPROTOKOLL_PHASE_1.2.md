# TESTPROTOKOLL Phase 1.2 – Titelquellen, Quellenverzeichnis, Vorschau-Kennzeichnung

Stand: 2026-12-16 · Grundlage ENTSCHEIDUNG-005 · Renderer LibreOffice 24.2.7.2, Prata/Raleway (OFL), BundesSans Office → Inter (nur Vorschau)

| Werkzeug | SHA256 |
|---|---|
| `tools/pruefe_quellenfeld.py` | `22014f829f6f6c5eb80a87c24c55c8a8c14edb3ad8d4cdd86011594722dbea6b` |
| `tools/pruefe_quellenverzeichnis.py` | `8aa190398e2db5b821c98537f93ed44984677ae3af070b25556ae832ef78e1b2` |
| `tools/pruefe_unterricht.py` | `683a42164b163bd734928c8fd83cd71cc5a71f4a253795e1784701dd918f830c` |
| `tools/vorschau_rendern.py` | `ffa127dd0166ca014b31c2975af159c133d8d378dd24041051ecd3a037f86528` |
| `tools/unterricht_testfaelle_v3.py` | `3ce511738883374d272e5325c61dee614d73b8850c07f3d9eabb48c2f62b36f9` |
| `tools/pruefe_titelfolie_v2.py` | `65caa1a8f1c060cbec5cba268208014ac0fe3877d737f8ed64878c6698eb46b7` |
| Referenz-PPTX (unverändert) | `6faed122c2abb8f517d7315035f1cf924c1b129c1d32569c9d850fccaf4c80ed` |

## Arbeitskopien (`tools/unterricht_testfaelle_v3.py` → `tools/pruefe_unterricht.py`)

| Fall | Erwartung | Gesamt-Exit | wie erwartet | v2 | Quellenfeld | Verzeichnis | Befund (fehlschlagende Teilprüfung) |
|---|---|---|---|---|---|---|---|
| B01_eine_hauptquelle | besteht | 0 | ✔ | 0 | 0 | 0 | – |
| B02_drei_haupt_sechs_fach_2_schlussfolien | besteht | 0 | ✔ | 0 | 0 | 0 | – |
| B03_fachquellen_trotz_freiem_platz | Fehler | 1 | ✔ | 0 | 1 | 1 | PLATZMANGEL: Quellenzeile 226.0 pt breiter als das Feld; Quellenzeile ragt 113.5 pt in das Lkw-Bild {'zeilen': 3, 'unterkante': 322.4, 'rechts': 772.7, 'feld_unten': 322.7, 'feld_rechts': 546.7, 'leitung_oben': 367.7, 'lkw_links': 659.2, 'absaetze': 3} / QUELLENBEFUND (2):  - Titelfolie: „TEST-Fachquelle 1: Herstellerunterlage Druckluftbremsanlage, Kapitel 1“ ist eine Fachquelle – keine Auffüllung des Titels  - Titelfolie: „TEST-Fachquelle 2: Herstellerunterlage Druckluftbremsanlage, Kapitel 2“ ist eine Fachquelle – keine Auffüllung des Titels |
| B04_ueberlanger_titeleintrag | Fehler | 1 | ✔ | 0 | 1 | 0 | PLATZMANGEL: Quellenzeile 388.7 pt breiter als das Feld; Quellenzeile ragt 276.2 pt in das Lkw-Bild {'zeilen': 2, 'unterkante': 304.8, 'rechts': 935.4, 'feld_unten': 322.7, 'feld_rechts': 546.7, 'leitung_oben': 367.7, 'lkw_links': 659.2, 'absaetze': 2} |
| B05_ueberlang_als_kurzbeleg | besteht | 0 | ✔ | 0 | 0 | 0 | – |
| B06_vierte_titelzeile | Fehler | 1 | ✔ | 0 | 1 | 1 | PLATZMANGEL: 4 Titelquellen-Absätze – höchstens 3 zulässig; 4 gerenderte Titelzeilen – höchstens 3 zulässig; Quellen laufen 17.3 pt unter das Quellenfeld hinaus {'zeilen': 4, 'unterkante': 340.0, 'rechts': 448.5, 'feld_unten': 322.7, 'feld_rechts': 546.7, 'leitung_oben': 367.7, 'lkw_links': 659.2, 'absaetze': 4} / QUELLENBEFUND (1):  - Titelfolie: 4 Titelquellen – höchstens 3 (vierte Zeile: „TEST FeV Anlage 7“) |
| B07_ueberlappung_umbrueche | Fehler | 1 | ✔ | 0 | 1 | 1 | PLATZMANGEL: 6 gerenderte Titelzeilen – höchstens 3 zulässig; Quellen laufen 52.4 pt unter das Quellenfeld hinaus; Quellen überdecken die Leitungsangabe (7.4 pt) {'zeilen': 6, 'unterkante': 375.1, 'rechts': 448.5, 'feld_unten': 322.7, 'feld_rechts': 546.7, 'leitung_oben': 367.7, 'lkw_links': 659.2, 'absaetze': 3} / QUELLENBEFUND (3):  - Titelfolie: „TEST StVZO § 41	  TEST Zusatzzeile“ ist keine Hauptquelle aus quellen.json  - Titelfolie: „TEST AusbProg KfGA 01.3	  TEST Zusatzzeile“ ist keine Hauptquelle aus quellen.json  - Titelfolie: „TEST Textvorlage StVR	  TEST Zusatzzeile“ ist keine Hauptquelle aus quellen.json |
| B08_fachquelle_fehlt_im_verzeichnis | Fehler | 1 | ✔ | 0 | 0 | 1 | QUELLENBEFUND (1):  - Quellenverzeichnis: Fachquelle fehlt – „TEST-Fachquelle 3: Herstellerunterlage Druckluftbremsanlage, Kapitel 3“ |
| B09_titelgrundlage_fehlt_im_verzeichnis | Fehler | 1 | ✔ | 0 | 0 | 1 | QUELLENBEFUND (1):  - Quellenverzeichnis: Titelgrundlage fehlt – „TEST-Vollbeleg: Ausbildungsprogramm Kraftfahrgrundausbildung (AusbProg KfGA), 01 30 02 / 01.3“ |
| B10_pptx_schrift_quellenfeld_inter | Fehler | 1 | ✔ | 1 | 0 | 0 | ABWEICHUNG (1):  - Folie 1 „Textfeld 8“: Schrift abweichend – Schriftart Inter statt Prata |
| B11_pptx_schrift_master_inter | Fehler | 1 | ✔ | 1 | 0 | 0 | ABWEICHUNG (1):  - Master „Textfeld 10“: Schrift abweichend – Schriftart Inter statt BundesSans Office |
| B12_unbelegte_quelle_auf_inhaltsfolie | Fehler | 1 | ✔ | 0 | 0 | 1 | QUELLENBEFUND (1):  - Folie 2: Quellenangabe „TEST unbelegte Herstellerangabe“ nicht in quellen.json belegt |
| B13_verzeichnis_nicht_am_ende | Fehler | 1 | ✔ | 0 | 0 | 1 | QUELLENBEFUND (3):  - Kein Quellenverzeichnis als Schlussfolie(n)  - Quellenverzeichnis-Folie(n) [2] stehen nicht am Ende  - Quellenverzeichnis: Titelgrundlage fehlt – „TEST-Vollbeleg: Straßenverkehrs-Zulassungs-Ordnung (StVZO), § 41 Bremsen und Unterlegkeile“ |

**Ergebnis:** 13/13 wie erwartet; jeder Fehlerfall wird von der zuständigen Teilprüfung gezielt gemeldet.

## Regression Phase 1.1 (`tools/titelfolie_testfaelle_v2.py`, Quellenfeldprüfung mit 3-Zeilen-Regel)

v2 wie erwartet: 19/19. Quellenfeld:

- F01_original: Exit 0 – Quellenfeld passt.
- F03_erlaubter_textwechsel: Exit 0 – Quellenfeld passt.
- Q1_referenz_3: Exit 0 – Quellenfeld passt.
- Q2_kurz_1: Exit 0 – Quellenfeld passt.
- Q3_mittel_4: Exit 1 – PLATZMANGEL: 4 Titelquellen-Absätze – höchstens 3 zulässig; 4 gerenderte Titelzeilen – höchstens 3 zulässig; Quellen laufen 17.3 pt unter das Quellenfeld hinaus
- Q5_fuenf_kurz: Exit 1 – PLATZMANGEL: 5 Titelquellen-Absätze – höchstens 3 zulässig; 5 gerenderte Titelzeilen – höchstens 3 zulässig; Quellen laufen 34.9 pt unter das Quellenfeld hinaus
- Q6_drei_lang: Exit 1 – PLATZMANGEL: Quellenzeile 186.8 pt breiter als das Feld; Quellenzeile ragt 74.3 pt in das Lkw-Bild
- Q4_lang_6: Exit 1 – PLATZMANGEL: 6 Titelquellen-Absätze – höchstens 3 zulässig; 6 gerenderte Titelzeilen – höchstens 3 zulässig; Quellen laufen 52.4 pt unter das Quellenfeld hinaus; Quellen überdecken die Leitungsangabe (7.4 pt); Quellenzeile 224.8 pt breiter als das Feld; Quellenzeile ragt 112.3 pt in das Lkw-Bild

## Vorschau-Kennzeichnung (`tools/vorschau_rendern.py`, Arbeitskopie B02)

PPTX-Schriften: BundesSans Office, Prata, Raleway, Times New Roman · nicht installiert: BundesSans Office, Times New Roman · Ersatz laut fc-match: {'BundesSans Office': 'Inter', 'Times New Roman': 'Liberation Serif'}

- Folie 1: gerendert Inter, Prata, Raleway; gekennzeichneter Ersatz [['BundesSans Office', 'Inter']]; unzulässig keiner
- Folie 2: gerendert Inter, Prata, Raleway; gekennzeichneter Ersatz [['BundesSans Office', 'Inter']]; unzulässig keiner
- Folie 3: gerendert Inter, Prata, Raleway; gekennzeichneter Ersatz [['BundesSans Office', 'Inter']]; unzulässig keiner
- Folie 4: gerendert Inter, Prata, Raleway; gekennzeichneter Ersatz [['BundesSans Office', 'Inter']]; unzulässig keiner

Times New Roman ist in der Vorlage referenziert, wird auf keiner Folie gerendert und daher nicht gekennzeichnet.
Arbeitskopien nur im Scratchpad bzw. als Sichtprüfungsexemplar in Drive 09; nicht im Repository. Inhalte als TEST gekennzeichnet.
