# ENTSCHEIDUNG-004 – Fachquellen-Zugriff, erweiterte Titelfolienprüfung, Schriften, Quellenfeld

| Feld | Wert |
|---|---|
| Kennung | ENTSCHEIDUNG-004 |
| Status | **verbindlich** – alle sechs Maßnahmen von Daniel ausdrücklich genehmigt |
| Datum | 2026-12-15 |
| Entscheider | Daniel (Projektverantwortlicher) |
| Quelle | Drive: `00 – Technische Einrichtung/PHASE_1.1_AUFTRAG.md` (ID `1t7k7fdruxTZ9g6BikkphwqI99M_9ibrB`) |
| Bezug | ENTSCHEIDUNG-001/-002 unverändert; ENTSCHEIDUNG-003 (Titelfolie v1) bleibt gültig und wird um die Prüfung v2 ergänzt |

## Maßnahmen 1–3 – Fachquellen
Nur in der Cloudumgebung **Unterrichtswerkstatt** (`env_011n8yaNywGaHjev6UxWPsvV`) zusätzlich erlaubt:
`www.gesetze-im-internet.de`, `www.bundeswehr.de`, `www.man.eu`.
Modus „limited“, Paketregister/MCP-Freigaben und Setup-Skript unverändert. Keine Wildcards, keine weiteren Domains.

## Maßnahme 4 – Erweiterte Gestaltungsprüfung
- Ausgangsstand bleibt: `pruefe_titelfolie.py` (Drive 09, ID `1QSa5w-4lKDid8NPESCeWLDdRD3vjzSVS`, SHA256 `f24d8649…d689d4944`) – unverändert.
- Erweiterung separat versioniert: `tools/pruefe_titelfolie_v2.py` (Version 2), in die Qualitätssicherung (Drive 09) aufgenommen.
- Prüfumfang v2: Format; genutzter Master, alle Layouts des Masters, genutztes Layout; alle Bilder nach Inhalt (SHA256),
  Position, Zuschnitt – beide Wappen, Lkw, Kopf-/Fußband, Hintergrund; Hintergründe; Formen/Füllungen/Textrahmen;
  Textfeldpositionen; wirksame Schrift (Schriftart, Größe, Farbe über Theme/clrMap, fett/kursiv/unterstrichen).
- Nicht als Fehler: geänderter Text, andere Lauf-/Absatzaufteilung, XML-Neuspeicherung, neue interne IDs/Namen.
- Freigabe einer Titelfolie: v2 Exit 0 **und** `tools/pruefe_quellenfeld.py` Exit 0.

## Maßnahme 5 – Originalschriften für die Vorschau
| Schrift | Quelle | Lizenz | Status |
|---|---|---|---|
| Prata 2.000 | Google Fonts (fonts.gstatic.com), SHA256 gepinnt | SIL OFL 1.1 | bereitgestellt (`tools/schriften_bereitstellen.sh`, benutzerlokal) |
| Raleway 4.026 Regular/Bold | Google Fonts, SHA256 gepinnt | SIL OFL 1.1 | bereitgestellt |
| BundesSans Office | keine frei zugängliche Quelle | Nutzungsrecht nicht belegt | **nicht bereitgestellt** – Vorschau mit Ersatzschrift (Inter) |
Eingebettete Schriften der Folie werden nicht extrahiert oder installiert (Einbettung belegt kein Installationsrecht).
Typografie der freigegebenen Folie bleibt unverändert. Schriftdateien werden nicht ins Repository übernommen.

## Maßnahme 6 – Quellenfeld
- Jede Quelle steht in einem eigenen PowerPoint-Absatz (wie in der Referenz); Absatz-/Laufformat aus der Referenz, Position unverändert.
- Kapazität laut Messung: 3 Zeilen im Feld. Ab der 4. Zeile Überlauf unter das Feld, ab der 6. Zeile Überdeckung der Leitung;
  Zeilen breiter als das Feld (wrap = none) ragen ins Lkw-Bild.
- Bei Platzmangel: gezielter Befund durch `pruefe_quellenfeld.py`; keine Quelle stillschweigend entfernen, keine Schriftverkleinerung.
  Lösung (Kürzen, Aufteilen) entscheidet der Ersteller bzw. Daniel.
