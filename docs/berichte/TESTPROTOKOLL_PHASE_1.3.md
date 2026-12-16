# Testprotokoll Phase 1.3 – Muster-PPTX im verbindlichen Titelmaster

Stand 16.12.2026 · Ruflo P1.3-D `task-1797401547896-uuv1op` · Referenz: 01_Verbindliche_Titelfolie (SHA256 `6faed122…80ed`)
Prüfling: `MUSTER_Phase1.3_Inhalts_und_Schlussfolien.pptx`, SHA256 `f7e4998948d606e25049a5edcefde717c36ff68e56b8bcceab61921f0527abef`, 7 Folien.
Erzeugt mit `tools/muster_phase13.py` (Eingaben: Referenz, Foto MIL-0002).

## 1. Gesamtprüfung `tools/pruefe_unterricht.py` – Exit 0
- gestaltung_v2: Gestaltung stimmt (Format, Master, Layouts, Bilder, Positionen, wirksame Schrift).
- quellenfeld: 1 Zeile, Unterkante 287,3 pt < Feld 322,7 pt; rechts 474,3 pt < 546,7 pt; Leitung (367,7) und Lkw (659,2) frei.
- quellenverzeichnis: Titel nur Hauptquelle „StVO § 12 (Halten und Parken)“; Verzeichnis Folien 6–7 vollständig.

## 2. Masterbindung `tools/pruefe_masterbindung.py` (neu) – Exit 0, 0 Befunde
| Folie | Layout | Layout = Referenz | Weißanteil Inhaltsbereich | kleinste Schrift | Animation |
|---|---|---|---|---|---|
| 1 Titel | Slide master 1 | ja | 1,11 % (Lkw-Bild, Referenz) | 13,33 pt | – |
| 2 Gliederung | Slide master 1 | ja | 0,01 % | 22 pt | – |
| 3 Textfolie | Slide master 1 | ja | 0,02 % | 12 pt | – |
| 4 Bild-Text | Slide master 1 | ja | 0,01 % | 11 pt | – |
| 5 Fallbeispiel | Slide master 1 | ja | 0,08 % | 12 pt | Klick 1 Frage, Klick 2 Antwort (Verblassen) |
| 6 Quellenverzeichnis (1/2) | Slide master 1 | ja | 0,00 % | 16 pt | – |
| 7 Quellenverzeichnis (2/2) | Slide master 1 | ja | 0,01 % | 16 pt | – |
Master/Layouts des Pakets = Referenz (1 Master, 2 Layouts, Bilder per SHA256). Keine Form in Kopf-/Fußband (Folien 2–7),
keine weiße Füllung, kein Textüberlauf (pdftotext-Wortboxen), keine Überlappungen.

## 3. Negativtests des neuen Prüfwerkzeugs
| Test | Manipulation | Ergebnis |
|---|---|---|
| N1 | Folie 3: weißes Textfeld im Kopfband, 8 pt | Exit 1: M3 Kopfband, M4 weiße Füllung, L1 8 pt < 10 pt, L3 Überlappungen |
| N2 | Folie 4: weißes Rechteck 5,0 × 3,0 Mio. EMU | Exit 1: M4 weiße Füllung, M4 21,1 % weiße Pixel, L3 Überlappungen |
Grenze: Ein nur weißes Textfeld wird von LibreOffice auf Texthöhe verkleinert gerendert; erkannt wird es über die Füllungsprüfung.

## 4. Animation (native PowerPoint-Effekte)
Folie 5: `p:timing` Hauptsequenz, zwei `clickEffect`, presetClass `entr`, presetID 10 (Verblassen, 500 ms),
Ziele „Frage (Klick 1)“ und „Antwort (Klick 2)“, `bldP` je Form. Nach Speichern gelesen: erhalten; nach Rundlauf
LibreOffice pptx → pptx gelesen: ebenfalls erhalten. **Keine Wiedergabeprüfung** – statische Vorschau belegt keine Wiedergabe.
Test durch Daniel in PowerPoint: Folie 5, Bildschirmpräsentation: zuerst nur Überschrift und Fall; Klick 1 Frage; Klick 2 Antwort; Klick 3 Folie 6.

## 5. Vorschau
`tools/vorschau_rendern.py`, 7 PNG, Kennzeichnung außerhalb der Folie; Ersatz nur BundesSans Office → Inter (Masterschrift im Kopfband).
Prata/Raleway eingebettet bzw. lokal vorhanden. Vorschau-PDF SHA256 `d56b8e0e…46d5`.

## 6. Verworfener Entwurf
Erster Entwurf auf Basis „Master PPT_Vorlage KfAusbZ PDM.pptx“ (zweiter Master, Skalierung 4/3) nach Klarstellung
vom 16.12.2026 verworfen, nicht abgelegt, Werkzeug `master_import.py` entfernt.

## 7. Nachtrag 16.12.2026 – Prüfung A2 (ENTSCHEIDUNG-006)
`pruefe_masterbindung.py` um A2 erweitert (Frage und Antwort auf einer Folie: Antwort mit eigenem Klick-Eingangseffekt).
| Fall | Datei | Ergebnis |
|---|---|---|
| Muster Phase 1.3 (Fall → Klick 1 Frage → Klick 2 Antwort) | unverändert | Exit 0 |
| V1 getrennte Frage-/Lösungsfolie | Antwort auf eigene Folie 6 | Exit 0 |
| V2 Frage von Anfang an sichtbar, Antwort Klick 1 | Effekt der Frage entfernt | Exit 0 |
| N3 Antwort ohne Animation | Timing entfernt | Exit 1: A2 von Anfang an sichtbar |
| N4 Antwort „mit vorherigem“ im Klick der Frage | nodeType withEffect | Exit 1: A2 automatisch |
| N5 Antwort „nach vorherigem“ | nodeType afterEffect | Exit 1: A2 automatisch |
Keine Folie des Musters umgebaut. Wiedergabe in PowerPoint weiterhin durch Daniel zu testen.
