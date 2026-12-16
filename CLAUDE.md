# CLAUDE.md – Unterrichtswerkstatt 3.0

## Verbindliche Übergaberegel (gilt für alle Projektphasen)
1. Alle Abschlussberichte, Testergebnisse, Fehlerberichte und technischen Entscheidungen
   werden **zusätzlich zu GitHub** als lesbare Markdown-Dateien (`.md`, ohne Konvertierung
   in Google-Docs) in Google Drive abgelegt.
2. Aktueller Drive-Zielordner: `Unterrichtswerkstatt 3.0 / 00 – Technische Einrichtung`
   (Ordner-ID `1JPjlPG9_w-efvrUA6SuQi5xqky3RDami`).
3. Nach jedem Schreibvorgang (Git und Drive) die tatsächliche Existenz und Lesbarkeit
   prüfen (Rücklesen, Größe/SHA256 vergleichen).
4. Der Benutzer übernimmt keinen manuellen Dokumententransport zwischen KI-Systemen.
5. Bei erfolgreicher Ablage meldet Claude dem Benutzer ausschließlich:
   „Übergabe an ChatGPT bereit.“
6. Bei Fehlern wird die konkrete Blockade benannt.

## Agentensystem: Ruflo (verbindlich, siehe docs/entscheidungen/ENTSCHEIDUNG-001_RUFLO_VERBINDLICH.md)
- Ruflo 3.88.0 ist das verbindliche Agentensystem. Keine Umstellung auf ein anderes Agentensystem
  und keine Architekturänderung ohne Daniels ausdrückliche Entscheidung.
- Einbindung: MCP-Server `claude-flow` aus `.mcp.json`; Werkzeuge `mcp__claude-flow__*`.
- Neue Sitzung: zuerst `npm ci` (installiert Ruflo projektlokal), dann den Projekt-MCP-Server
  `claude-flow` bestätigen. Headless-Alternative: `claude -p ... --mcp-config .mcp.json --strict-mcp-config`.
- Koordination über Ruflo-Aufgaben: `task_create` → `task_update` (in_progress) → `task_complete`;
  Fehlschläge als `failed` markieren und mit `task_retry` wiederholen.
- Ruflo-Laufzeitdaten (`.claude-flow/`, `.swarm/`) nicht committen.
- Autostart (ENTSCHEIDUNG-002): Cloudumgebung „Unterrichtswerkstatt“ stellt Ruflo per Setup-Skript
  (`tools/setup.sh`) vor dem MCP-Start bereit; `claude-flow` startet lokal über `tools/ruflo-mcp.sh`;
  Freigabe nur `enabledMcpjsonServers: ["claude-flow"]` in `.claude/settings.json`.
  Keine pauschale Werkzeugfreigabe, kein `enableAllProjectMcpServers`.

## Entscheidungen
- Alle verbindlichen Entscheidungen liegen in `docs/entscheidungen/` und sind zu beachten.

## Unterrichtserstellung und -prüfung (ENTSCHEIDUNG-003/-004/-005, verbindlich)
- Verbindliche Titelfolie (Drive 06) unverändert verwenden; nur Thema, Untertitel, Klasse/Dauer, Titelquellen, Leitung anpassen.
- Titelquellen: höchstens 3 kurze Zeilen, je Quelle ein Absatz, nur Hauptquellen, keine Auffüllung;
  bei Platzmangel Kurzbeleg oder Quelle nur im Schlussverzeichnis. Schriftgröße/Feld/Master nie ändern.
- Jeder Unterricht endet mit vollständigem „Quellenverzeichnis“ (Titelgrundlagen als Vollbeleg + alle Fachquellen),
  bei Bedarf mehrere Schlussfolien. Keine Quelle aus Platzgründen weglassen.
- Quellenliste je Unterricht als JSON (Hauptquellen mit Kurz-/Vollbeleg, Fachquellen) führen.
- Vor Übergabe: `python3 tools/pruefe_unterricht.py Unterricht.pptx quellen.json Referenz.pptx` → Exit 0 erforderlich.
- Vorschau nur mit `tools/vorschau_rendern.py` (Ersatzschrift Inter für BundesSans Office außerhalb der Folie gekennzeichnet).
- Keine Freigabe vorwegnehmen: Sichtprüfung in PowerPoint und Freigabe durch Daniel.

## Masterstandard auf allen Folien (Daniel, 16.12.2026 – verbindlich, auch für Folgeaufträge)
Quelle: Drive 00 `PHASE_1.3_AUFTRAG.md` und `ARBEITSREGEL_SITZUNGEN_UND_UEBERGABEN.md`; Ablage `docs/entscheidungen/ARBEITSREGEL_SITZUNGEN_UND_UEBERGABEN.md`.
- Maßgeblich für **sämtliche Folien** ist der Master von `01_Verbindliche_Titelfolie_KfAusbZ_Potsdam.pptx` (06, ID `1dxopyHNACK6gh76xnm2_ZqMZqgMefhKl`).
  Master, Layouts, Hintergrund, Wappen, Kopf-/Fußbereich, Typografie, Grundstruktur nicht ändern oder verdecken.
  Titelspezifische Elemente bleiben auf dem Titel.
- „Master PPT_Vorlage KfAusbZ PDM.pptx“ (beide Kopien) ist als Gestaltungsgrundlage **ausgeschlossen**.
  Keine weißen Ersatzhintergründe, keine alten Designvarianten.
- Die 20 Musterunterrichte nur für: Folienreihenfolge (Abfolge im Unterricht), Einzelbilder mit Herkunftsnachweis,
  grobe Ideen für Lernerfolgskontrollen, Klickfolgen. Keine Folien, Layouts, Designs, Texte oder Prüfaufgaben importieren.
- Vor Übergabe: Master und Layoutzuordnung jeder Folie mit der Referenz vergleichen; Rendering auf verdeckte
  Masterelemente und weiße Ersatzflächen prüfen (`tools/pruefe_masterbindung.py`).

- Lernerfolgskontrollen (ENTSCHEIDUNG-006): Frage und Lösung auf getrennten Folien **oder** gemeinsam auf einer Folie.
  Gemeinsam: Antwort zunächst verborgen, eigener Klick mit nativer Eingangsanimation (Frage sichtbar oder vorher eingeblendet),
  keine automatische Vorwegnahme. Prüfung A2 in `tools/pruefe_masterbindung.py`. Keine Folie allein wegen der Variante umbauen.

## Sitzungen, Kontext und Übergaben (Arbeitsregel ab Phase 1.3)
- Nach gemergtem Arbeitspaket neue Sitzung; bei laufender Arbeit in der Sitzung bleiben; nach Unterbrechung zuerst
  letzten gesicherten Stand prüfen (Arbeitsbranch, nie ungeprüft auf main neu beginnen).
- Beim Start nur aktuellen Auftrag, letzten Kurzstand und benötigte Entscheidungen laden.
- Durchgeführte Analysen dauerhaft in `docs/berichte/` ablegen und wiederverwenden; keine wiederholten Vollanalysen.
  Ruflo bleibt verbindlich, Agenten nur aufgabenbezogen; große Ausgaben in Dateien.
- Kurzstand (≤ 10 Zeilen: Phase/Status, Branch/Commit, Entscheidungen, Erledigt, Dateien/Links, Fehler/Zugriff,
  nächster Schritt, Daniels Prüfauftrag) am Berichtsende bzw. vor Unterbrechung in `docs/KURZSTAND.md`.
  „Gesichert“ nur nach Rücklesen auf GitHub oder in Drive.

## Ablage im Repository
- Berichte: `docs/berichte/`
- Eigene Prüfskripte: `tools/`
- Entscheidungen: `docs/entscheidungen/`
- Status/Protokoll/Aufgaben: `docs/TECHNISCHER_STATUS.md`, `docs/ENTWICKLUNGSPROTOKOLL.md`, `docs/OFFENE_AUFGABEN.md`

## Allgemeine Regeln
- Keine fingierten Testergebnisse. Keine Zugangsdaten protokollieren.
- Keine bestehenden Dateien überschreiben ohne Auftrag.
- Keine kostenpflichtigen Dienste aktivieren, keine Netzwerksperren umgehen.
