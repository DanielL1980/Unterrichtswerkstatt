# ENTSCHEIDUNG-005 – Vorschau-Ersatzschrift, Titelquellen, Quellenverzeichnis

| Feld | Wert |
|---|---|
| Kennung | ENTSCHEIDUNG-005 |
| Status | **verbindlich** – von Daniel genehmigt |
| Datum | 2026-12-16 |
| Entscheider | Daniel (Projektverantwortlicher) |
| Quelle | Drive: `00 – Technische Einrichtung/PHASE_1.2_AUFTRAG.md` (ID `1UI8F7qE3FEEdYUCpRVidl2_aGI2UJ7UZ`) |
| Bezug | ENTSCHEIDUNG-003 (Titelfolie v1) und -004 (Prüfung v2, Schriften, Quellenfeld) bleiben gültig; Punkt „Vorgehen bei > 3 Quellen“ aus -004 ist hiermit entschieden |

## 1. Ersatzschrift nur in der technischen Vorschau
- **Inter** ist ausschließlich in der technischen Vorschau als Ersatz für **BundesSans Office** zulässig.
- Die PPTX behält ihre Originalschriften (Prüfung v2 meldet jede Schriftänderung).
- Der Ersatz wird in der Vorschau **außerhalb der Folie** gekennzeichnet (Hinweisleiste unter dem Folienbild, `tools/vorschau_rendern.py`).
- Die abschließende Sichtprüfung erfolgt in **PowerPoint** durch Daniel.

## 2. Titelfolie: nur die wichtigsten Grundlagen
- Höchstens **drei kurze Zeilen**, je Quelle ein Absatz; weniger ist zulässig.
- Nur Hauptquellen des Unterrichts; **keine Auffüllung** mit weiteren (Fach-)Quellen, auch nicht bei freiem Platz.
- Bei Platzmangel: eindeutiger **Kurzbeleg** auf dem Titel oder Quelle **nur am Ende** aufführen.
- Schriftgröße, Quellenfeld, Master und Originalgestaltung bleiben unverändert.

## 3. Vollständiges Quellenverzeichnis am Ende
- Jeder Unterricht endet mit einem vollständigen **Quellenverzeichnis**: alle auf dem Titel genannten Grundlagen
  (als Vollbeleg) und sämtliche verwendeten Fachquellen – unabhängig vom Platz auf der Titelfolie.
- Bei Bedarf mehrere Schlussfolien („Quellenverzeichnis (1/2)“, „(2/2)“). Keine Quelle aus Platzgründen weglassen.

## Umsetzung in Erstellung und Prüfung
| Regel | Werkzeug | Fehlerbild |
|---|---|---|
| Gestaltung unverändert, Originalschriften in der PPTX | `tools/pruefe_titelfolie_v2.py` | Schrift/Bild/Layout abweichend |
| ≤ 3 Titelzeilen, kein Überlauf/keine Überdeckung | `tools/pruefe_quellenfeld.py` | vierte Zeile, Überlauf, Überdeckung Leitung/Lkw |
| Titel nur Hauptquellen; Verzeichnis vollständig | `tools/pruefe_quellenverzeichnis.py` + Quellenliste (JSON) | Fachquelle auf Titel, fehlender Eintrag im Verzeichnis |
| Gesamtprüfung | `tools/pruefe_unterricht.py` | Exit ≠ 0 bei jedem Einzelfehler |
| Vorschau mit Kennzeichnung | `tools/vorschau_rendern.py` | – (Kennzeichnung außerhalb der Folie) |

Keine automatische Freigabe: Alle Werkzeuge prüfen Form und Vollständigkeit, nicht die fachliche Richtigkeit.
Die Freigabe der Präsentation bleibt Daniel vorbehalten.
