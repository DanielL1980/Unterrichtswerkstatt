# TESTPROTOKOLL Phase 1.1 – Titelfolienprüfung v1/v2 und Quellenfeld

Stand: 2026-12-15 · Werkzeug: `tools/titelfolie_testfaelle_v2.py` (SHA256 `aa1cd431e268ed827a794e419d13c44f841f275e0c2c1551b6475c9c5aceee57`)
Renderer: LibreOffice 24.2.7.2 mit Prata/Raleway (OFL), BundesSans Office ersetzt durch Inter.

| Prüfgegenstand | SHA256 |
|---|---|
| Referenz-PPTX (unverändert) | `6faed122c2abb8f517d7315035f1cf924c1b129c1d32569c9d850fccaf4c80ed` |
| Prüfprogramm v1 (`pruefe_titelfolie.py`, unverändert) | `f24d8649ac9d9a3f49d8c28fbee1a7fcf6dde470f315922ae9175d3d689d4944` |
| Prüfprogramm v2 (`tools/pruefe_titelfolie_v2.py`) | `65caa1a8f1c060cbec5cba268208014ac0fe3877d737f8ed64878c6698eb46b7` |

## Vorher (v1) / Nachher (v2)

| Fall | Erwartung | v1 Exit | v2 Exit | v2 wie erwartet | v2-Meldung |
|---|---|---|---|---|---|
| F01_original | besteht | 0 | 0 | ✔ | Gestaltung stimmt (Format, Master, Layouts, Bilder, Positionen, wirksame Schrift). Inhalte und Angaben fachlich gesondert prüfen. |
| F02_neuspeicherung_neue_ids | besteht | 0 | 0 | ✔ | Gestaltung stimmt (Format, Master, Layouts, Bilder, Positionen, wirksame Schrift). Inhalte und Angaben fachlich gesondert prüfen. |
| F03_erlaubter_textwechsel | besteht | 0 | 0 | ✔ | Gestaltung stimmt (Format, Master, Layouts, Bilder, Positionen, wirksame Schrift). Inhalte und Angaben fachlich gesondert prüfen. |
| F04_masterwappen_fehlt | Fehler | 0 | 1 | ✔ | ABWEICHUNG (1):  - Master: Wappen klein (Master) fehlt |
| F05_lkw_fehlt | Fehler | 1 | 1 | ✔ | ABWEICHUNG (1):  - Folie 1: Lkw-Bild (Folie 1) fehlt |
| F06_lkw_verschoben | Fehler | 1 | 1 | ✔ | ABWEICHUNG (1):  - Folie 1: Lkw-Bild (Folie 1) verschoben/skaliert (8372403, 962449, 3768436, 5652655) → (8072403, 962449, 3768436, 5652655) |
| F07_layout_gewechselt | Fehler | 0 | 1 | ✔ | ABWEICHUNG (4):  - Folie 1 nutzt ein anderes oder verändertes Layout  - genutztes Layout: Hintergrund (Layout) fehlt  - genutztes Layout: Fußband (Layout) fehlt  - genutztes Layout: Formen/Textrahmen verändert |
| F08_layout_hintergrund_verschoben | Fehler | 0 | 1 | ✔ | ABWEICHUNG (3):  - Layouts des Masters verändert (Bilder, Formen, Platzhalter oder Hintergrund)  - Folie 1 nutzt ein anderes oder verändertes Layout  - genutztes Layout: Hintergrund (Layout) verschoben/skaliert (0, 909221, 12192000, 5948779) → (0, 1109221, 12192000, 5948779) |
| F09_lkw_bild_ausgetauscht | Fehler | 1 | 1 | ✔ | ABWEICHUNG (1):  - Folie 1: Lkw-Bild (Folie 1) ausgetauscht (Bildinhalt SHA256 7751f8aad2b0… statt b824ffe807ff…) |
| F10_schriftart | Fehler | 0 | 1 | ✔ | ABWEICHUNG (1):  - Folie 1 „Text 0“: Schrift abweichend – Schriftart Arial statt Prata |
| F11_schriftgroesse | Fehler | 0 | 1 | ✔ | ABWEICHUNG (1):  - Folie 1 „Text 0“: Schrift abweichend – Größe 2800 statt 3200 |
| F12_schriftfarbe | Fehler | 0 | 1 | ✔ | ABWEICHUNG (1):  - Folie 1 „Text 0“: Schrift abweichend – Farbe FFFFFF statt F2E782 |
| F13_wappen_gross_fehlt | Fehler | 1 | 1 | ✔ | ABWEICHUNG (1):  - Folie 1: Wappen groß (Folie 1) fehlt |
| Q1_referenz_3 | besteht | 0 | 0 | ✔ | Gestaltung stimmt (Format, Master, Layouts, Bilder, Positionen, wirksame Schrift). Inhalte und Angaben fachlich gesondert prüfen. |
| Q2_kurz_1 | besteht | 0 | 0 | ✔ | Gestaltung stimmt (Format, Master, Layouts, Bilder, Positionen, wirksame Schrift). Inhalte und Angaben fachlich gesondert prüfen. |
| Q3_mittel_4 | besteht | 0 | 0 | ✔ | Gestaltung stimmt (Format, Master, Layouts, Bilder, Positionen, wirksame Schrift). Inhalte und Angaben fachlich gesondert prüfen. |
| Q5_fuenf_kurz | besteht | 0 | 0 | ✔ | Gestaltung stimmt (Format, Master, Layouts, Bilder, Positionen, wirksame Schrift). Inhalte und Angaben fachlich gesondert prüfen. |
| Q6_drei_lang | besteht | 0 | 0 | ✔ | Gestaltung stimmt (Format, Master, Layouts, Bilder, Positionen, wirksame Schrift). Inhalte und Angaben fachlich gesondert prüfen. |
| Q4_lang_6 | besteht | 0 | 0 | ✔ | Gestaltung stimmt (Format, Master, Layouts, Bilder, Positionen, wirksame Schrift). Inhalte und Angaben fachlich gesondert prüfen. |

**Ergebnis:** v2 19/19 wie erwartet. v1 übersieht 6 Fehlerfälle: F04_masterwappen_fehlt, F07_layout_gewechselt, F08_layout_hintergrund_verschoben, F10_schriftart, F11_schriftgroesse, F12_schriftfarbe.

## Quellenfeld (`tools/pruefe_quellenfeld.py`)

| Fall | Exit | Befund |
|---|---|---|
| F01_original | 0 | Quellenfeld passt. {'zeilen': 3, 'unterkante': 322.4, 'rechts': 519.3, 'feld_unten': 322.7, 'feld_rechts': 546.7, 'leitung_oben': 367.7, 'lkw_links': 659.2} |
| F03_erlaubter_textwechsel | 0 | Quellenfeld passt. {'zeilen': 3, 'unterkante': 322.4, 'rechts': 383.4, 'feld_unten': 322.7, 'feld_rechts': 546.7, 'leitung_oben': 367.7, 'lkw_links': 659.2} |
| Q1_referenz_3 | 0 | Quellenfeld passt. {'zeilen': 3, 'unterkante': 322.4, 'rechts': 519.4, 'feld_unten': 322.7, 'feld_rechts': 546.7, 'leitung_oben': 367.7, 'lkw_links': 659.2} |
| Q2_kurz_1 | 0 | Quellenfeld passt. {'zeilen': 1, 'unterkante': 287.3, 'rechts': 344.3, 'feld_unten': 322.7, 'feld_rechts': 546.7, 'leitung_oben': 367.7, 'lkw_links': 659.2} |
| Q3_mittel_4 | 1 | PLATZMANGEL: Quellen laufen 17.3 pt unter das Quellenfeld hinaus {'zeilen': 4, 'unterkante': 340.0, 'rechts': 406.9, 'feld_unten': 322.7, 'feld_rechts': 546.7, 'leitung_oben': 367.7, 'lkw_links': 659.2} |
| Q5_fuenf_kurz | 1 | PLATZMANGEL: Quellen laufen 34.9 pt unter das Quellenfeld hinaus {'zeilen': 5, 'unterkante': 357.6, 'rechts': 406.9, 'feld_unten': 322.7, 'feld_rechts': 546.7, 'leitung_oben': 367.7, 'lkw_links': 659.2} |
| Q6_drei_lang | 1 | PLATZMANGEL: Quellenzeile 186.8 pt breiter als das Feld; Quellenzeile ragt 74.3 pt in das Lkw-Bild {'zeilen': 3, 'unterkante': 322.4, 'rechts': 733.5, 'feld_unten': 322.7, 'feld_rechts': 546.7, 'leitung_oben': 367.7, 'lkw_links': 659.2} |
| Q4_lang_6 | 1 | PLATZMANGEL: Quellen laufen 52.4 pt unter das Quellenfeld hinaus; Quellen überdecken die Leitungsangabe (7.4 pt); Quellenzeile 224.8 pt breiter als das Feld; Quellenzeile ragt 112.3 pt in das Lkw-Bild {'zeilen': 6, 'unterkante': 375.1, 'rechts': 771.5, 'feld_unten': 322.7, 'feld_rechts': 546.7, 'leitung_oben': 367.7, 'lkw_links': 659.2} |

Referenz-PDF gemessen: {'quellen_unterkante_pt': 322.4, 'quellen_rechts_pt': 519.5, 'feld_unterkante_pt': 322.7, 'feld_rechts_pt': 546.7, 'leitung_oberkante_pt': 370.8, 'lkw_links_pt': 659.2, 'ueberlauf_unten': False, 'ueberlauf_rechts': False, 'ueberdeckt_leitung': False, 'reicht_in_lkw': False, 'zeilen': 3}

Alle Testkopien liegen nur in der Sitzung (Scratchpad), nicht im Repository. Testwerte mit „TEST“ gekennzeichnet.
Datei-SHA256 je Testkopie: siehe `ergebnis.json` (Drive 09).
