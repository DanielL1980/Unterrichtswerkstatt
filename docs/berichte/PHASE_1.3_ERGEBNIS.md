# Phase 1.3 – Ergebnis: Muster-PPTX im verbindlichen Titelmaster

Stand 16.12.2026 · Ruflo-Aufgaben P1.3-A bis P1.3-E · Branch `claude/bold-carson-pwdhqk`
Grundlagen: `PHASE_1.3_AUFTRAG.md` (Drive 00, Fassung 06:22, SHA256 `d07143af…7752`),
`ARBEITSREGEL_SITZUNGEN_UND_UEBERGABEN.md` (SHA256 `aec1f95b…a1f`), ENTSCHEIDUNG-003/-004/-005, Masterstandard V1.2.

**Status: Muster erstellt, geprüft, abgelegt. Keine Freigabe vorweggenommen – Sichtprüfung und Entscheidung durch Daniel.**

## 1. Direkte Links
| Ablage | Datei | Link |
|---|---|---|
| 01 Meine Prüfaufträge | MUSTER_Phase1.3_Inhalts_und_Schlussfolien.pptx (SHA256 `f7e49989…abef`) | https://drive.google.com/file/d/1nJGxJ4bm4iVm4IKiMi_120NB9o4zNfqi/view |
| 01 | PHASE_1.3_MUSTER_Vorschau.pdf (Ersatzschrift Inter gekennzeichnet) | https://drive.google.com/file/d/1d5FFmgBbeltG1WaSMSiZmH0P7d_ZQxEP/view |
| 09 Nachweise | TESTPROTOKOLL_PHASE_1.3.md | https://drive.google.com/file/d/1XFt1yslMBWsbvJkRXdbvpFmjnri1sClh/view |
| 09 | PHASE_1.3_ANALYSE_MUSTERUNTERRICHTE.md | https://drive.google.com/file/d/1ZWxDHufrv3LSWBiyaLjLyNcyIOywsEbg/view |
| 09 | PHASE_1.3_quellen.json | https://drive.google.com/file/d/1DUco8W7gOUJWmF7drjMouVUmR8Htno4h/view |
| 09 | PHASE_1.3_muster_aufbau.json | https://drive.google.com/file/d/1E12YENl_BWRol_yxyNngEud-FdMtx_qa/view |
| 09 | PHASE_1.3_pruef_unterricht.txt | https://drive.google.com/file/d/1Ip1JlelmxLFL-Hm_MIlwyYc5aVVRHLsw/view |
| 09 | PHASE_1.3_pruef_masterbindung.txt | https://drive.google.com/file/d/1UIaJ6ZD3Rufxndu0TVkBgmMItGqqOjMK/view |
| 09 | PHASE_1.3_Nachweis_StVO_12_abgerufen_2026-12-16.html | https://drive.google.com/file/d/1Pp68YKWsH9Siy27IeadCTUmN01gxuHyt/view |

Alle Dateien nach Upload heruntergeladen, SHA256 identisch mit lokaler Datei. `pruefe_unterricht.py` auf heruntergeladener PPTX: bestanden.

## 2. Aufbau, Masterkonformität und Prüffragen je Folie
Alle Folien: Master und Layout „Slide master 1“ der Referenz (01_Verbindliche_Titelfolie, unverändert), keine Form in
Kopf-/Fußband, keine weiße Füllung, kein Überlauf, keine Überlappung (Werkzeug `tools/pruefe_masterbindung.py`, Exit 0).

| Folie | Inhalt | Master/Layout | Prüffrage an Daniel |
|---|---|---|---|
| 1 Titel | Originaltitelfolie; Thema „Ruhender Verkehr“, Untertitel als MUSTER gekennzeichnet, Quelle „StVO § 12 (Halten und Parken)“ | Titelfolie unverändert, nur Platzhaltertexte | Titelquelle als Kurzbeleg in dieser Form akzeptabel? |
| 2 Gliederung | 01–04 (Prata 32 gold), Punkte Raleway 22 | Slide master 1 = Referenz | Gliederung als wiederkehrender „Fahrplan“ gewünscht? |
| 3 Textfolie | Wortlaut § 12 Abs. 1/2 StVO, 20 pt | = Referenz | 20 pt ausreichend lesbar (Richtwert V1.2: 22–28 pt)? |
| 4 Bild-Text | § 12 Abs. 3a links (18 pt), Foto rechts, Bildnachweis 11 pt | = Referenz | Anordnung Bild rechts/Text links und Bildnachweis unter dem Bild so festlegen? |
| 5 Fallbeispiel | Fall (Testinhalt), Frage Klick 1, Antwort Klick 2 | = Referenz | Klickfolge wie erwartet (siehe 4.)? Goldrahmen für Frage/Antwort passend? |
| 6 Quellenverzeichnis (1/2) | [1] StVO § 12 Vollbeleg | = Referenz | Gruppierung „Titelgrundlage und Fachquelle“ sinnvoll? |
| 7 Quellenverzeichnis (2/2) | [2] Foto, [3] Gestaltung (Fortsetzung) | = Referenz | Seitenwechsel mit „(Fortsetzung)“ und 16 pt lesbar? |

Inhalte: Rechtstexte nur aus § 12 StVO (gesetze-im-internet.de, abgerufen 16.12.2026, Nachweis in 09).
Fallbeispiel und Dauer sind als Testinhalt/Testwert gekennzeichnet.

## 3. Bildkarte
| Feld | Angabe |
|---|---|
| Datei | `wls_multi2_gtf.png`, SHA256 `66d1b727…f0ff0` (= Medienregister MIL-0002, Drive `1ves9A91P7jbtfchrjW5fgubBBfRHJnJl`), 1200 × 607 px |
| Folie | 4 |
| Motiv | Militärisches Lkw-Fahrzeug, reales Foto, keine Personen; Fahrzeugtyp nicht belegt |
| Urheber/Nachweis | Fabien Tremoulinas, CC0 1.0 (Wikimedia Commons) laut Medienregister |
| Verwendbarkeit | laut Register CC0; **Lizenz nicht erneut geprüft** (Commons-Abruf in dieser Umgebung nicht möglich) – Bestätigung offen |

## 4. Animationstest für Daniel
Folie 5 in der Bildschirmpräsentation: zuerst nur Überschrift und Fall → **Klick 1** Frage („Hält oder parkt er?“) blendet ein →
**Klick 2** Antwort blendet ein → **Klick 3** Folie 6. Effekt: Eingang „Verblassen“, 500 ms, Auslöser „Beim Klicken“.
Effekte in gespeicherter Datei und nach Rundlauf nachgewiesen; Wiedergabe in PowerPoint nicht geprüft.

## 5. Musterunterrichte – geprüft und verwendet
| Muster | Prüfumfang | Verwendet (nur Idee) | Wo |
|---|---|---|---|
| GS-02 | vollständig (PPTX) | Klickfolge Frage → Antwort (dort Folien 14/15) | Folie 5 |
| GS 10 | nur Text (> 10 MB) | Einstieg, Gliederung als Fahrplan; Inhalte wegen Fehlern gegenüber § 12 StVO **nicht** übernommen | Folie 2 |
| ZS C 6.1 | nur Text (> 10 MB) | Fallbeispiel als Lernerfolgskontrolle | Folie 5 |
| GS 05 | nur Text (> 10 MB) | nichts übernommen | – |
Keine Folien, Layouts, Designs, Texte oder Prüfaufgaben importiert. Details: `PHASE_1.3_ANALYSE_MUSTERUNTERRICHTE.md`.

## 6. Zugriffslücken
- GS 10, GS 05, ZS C 6.1, Potsdam Dark.potx über 10-MB-Grenze des Drive-Werkzeugs: nur Text bzw. gar nicht ladbar; Bilder darin nicht prüfbar.
- Wikimedia Commons: Abruf abgelehnt; Lizenz MIL-0002 nur laut Register.
- Keine Wiedergabeprüfung der Animation möglich (keine PowerPoint-Instanz).

## 7. Offene Entscheidungen (Daniel)
1. Zitierform der Vollbelege (Reihenfolge, Fassung, Abrufdatum).
2. Fließtextgrößen 20/18 pt gegenüber Richtwert 22–28 pt.
3. Elementanordnung (Bild-Text, Frage/Antwort-Rahmen) – nur Vorschlag.
4. Gliederung als wiederkehrender Fahrplan.
5. Gruppierung und Seitenumbruch im Quellenverzeichnis.
6. Kennzeichnung/Einstufung im Fußbereich – im Titelmaster nicht vorhanden, nicht ergänzt.
7. Bestätigung der Bildrechte MIL-0002.

## 8. Verworfener Entwurf
Erster Entwurf auf Basis der PDM-Vorlage nach verbindlicher Ergänzung vom 16.12.2026 verworfen, nicht abgelegt.

## 9. Git-Stand
Basis main `573da71` (PR #4) · `72884cb` CLAUDE.md, Arbeitsregel, Analyse · Folgecommit: Werkzeuge `muster_phase13.py`,
`pruefe_masterbindung.py`, Testprotokoll, dieser Bericht, Statusdateien. PR #5 offen, **kein Merge**.

## Kurzstand
1. Phase 1.3 Musterpräsentation – abgeschlossen, wartet auf Sichtprüfung/Entscheidung.
2. Branch `claude/bold-carson-pwdhqk`, Commits `72884cb`, `321616f`, PR #5 offen (kein Merge).
3. Gültig: ENTSCHEIDUNG-003/-004/-005, Masterstandard V1.2, Masterbindung Titelfolie (CLAUDE.md); PDM ausgeschlossen.
4. Erledigt/geprüft: Muster 7 Folien, pruefe_unterricht Exit 0, pruefe_masterbindung Exit 0, Negativtests, Animation in Datei.
5. Dateien: Drive 01 Muster-PPTX + Vorschau, 09 Nachweise, 00 dieser Bericht (Links oben).
6. Offen: Dateien > 10 MB nicht ladbar; Commons-Lizenz ungeprüft; keine Wiedergabeprüfung.
7. Nächster Schritt: Daniels Entscheidungen (Abschnitt 7) umsetzen.
8. Daniels Prüfauftrag: Muster-PPTX, Folie 5 Animation, Folien 1–7 Sichtprüfung und Prüffragen Abschnitt 2.
