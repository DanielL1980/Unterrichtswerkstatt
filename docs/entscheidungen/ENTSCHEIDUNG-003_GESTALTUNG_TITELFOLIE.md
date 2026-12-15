# ENTSCHEIDUNG-003 – Verbindliche Gestaltung der Titelfolie (Version 1)

| Feld | Wert |
|---|---|
| Kennung | ENTSCHEIDUNG-003 |
| Version | 1 |
| Status | **verbindlich** (von Daniel bestätigte Gestaltung) |
| Datum | 2026-12-15 |
| Entscheider | Daniel (Projektverantwortlicher) |
| Quelle | Drive: `00 – Technische Einrichtung/PHASE_1_AUFTRAG.md` (ID `1pIbtmN87Yd85FPZaZRqbgjC7_D67ql9x`) |
| Bezug | ENTSCHEIDUNG-001, ENTSCHEIDUNG-002 bleiben unverändert gültig |

## Referenzdateien (nur in Drive, nicht im Repository)
| Rolle | Datei | Drive-Ordner | Datei-ID | Größe (Byte) | SHA256 |
|---|---|---|---|---|---|
| Verbindliche Einzelfolie | `01_Verbindliche_Titelfolie_KfAusbZ_Potsdam.pptx` | 06 (`1YoUXkcjY0YhdIK_y6p6RaK-3czRfvp66`) | `1dxopyHNACK6gh76xnm2_ZqMZqgMefhKl` | 5 940 715 | `6faed122c2abb8f517d7315035f1cf924c1b129c1d32569c9d850fccaf4c80ed` |
| Referenz-PDF | `02_Referenz_Titelfolie_KfAusbZ_Potsdam.pdf` | 06 (`1YoUXkcjY0YhdIK_y6p6RaK-3czRfvp66`) | `1enRjyvuR1v_FfilT-4zfB4L57KnByRUh` | 1 241 860 | `92cac58009f6cd320441b16352e31b4237769fe9135bccfa590bd079b6b3e266` |
| Prüfprogramm | `pruefe_titelfolie.py` | 09 – Qualitätssicherung (`1L_DdoqlET6oLqrNzifMecpmb3fYEAT7S`) | `1QSa5w-4lKDid8NPESCeWLDdRD3vjzSVS` | 2 302 | `f24d8649ac9d9a3f49d8c28fbee1a7fcf6dde470f315922ae9175d3d689d4944` |

Alle drei SHA256-Werte am 2026-12-15 nach Download aus Drive nachgerechnet: identisch mit den Vorgaben.

## Festgelegte Gestaltung
- Format 16:9 (12 192 000 × 6 858 000 EMU), 1 Master, Layouts „Slide master 1“ und „Titelfolie“.
- **Unveränderlich:** Master, Titelfolie, Wappen (Master oben links, `Grafik 9`; großes Wappen auf Folie 1, `Grafik 7`),
  Lkw-Bild (`Image 0`), Hintergrund, Schriftbild (Prata, Raleway, BundesSans Office) und alle Positionen/Größen.
- **Je Unterricht anzupassen (nur Text):** Thema (`Text 0`), Untertitel (`Text 3`), Klasse und Dauer (`Text 1`),
  Quellen (`Textfeld 8`), Leitung (`Textfeld 9`).
- Kein Austausch des Masters oder der Titelfolie.

## Prüfung
- `pruefe_titelfolie.py Unterricht.pptx Referenz.pptx` prüft Folienformat, Bilder (Hash + Position) und Textfeldpositionen von Folie 1.
- **Bekannte Grenze (Phase 1):** Master und Layouts werden nicht geprüft; ein entferntes Master-Wappen wird nicht erkannt.
  Ergänzend Sichtvergleich mit Referenz-PDF bzw. Zusatzprüfung bis Daniel über eine Erweiterung entscheidet.

## Änderungen
Neue Version nur mit neuer Datei-ID/Prüfsumme und ausdrücklicher Entscheidung Daniels.
