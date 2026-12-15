# Offene Aufgaben

## Blockaden / Klärungsbedarf
- [ ] GitHub-API für `ruvnet/ruflo` gesperrt – bei Bedarf Repo über `add_repo` (read) anbinden.
- [ ] Phase 1: `www.gesetze-im-internet.de`, `www.bundeswehr.de`, `www.man.eu` per Proxy gesperrt (CONNECT 403) – Freigabe Daniel.
- [ ] Design-Plugins (Figma, Notion, Slack, Asana, Linear, Atlassian, Intercom) scheitern am Proxy – nur freigeben, falls benötigt.
- [ ] Persistenz zwischen Sitzungen praktisch verifizieren (neue Sitzung starten, Branch/Settings prüfen).

## Aus Phase 0.1
- [ ] TEST-ENTSCHEIDUNG-001 in neuer, unabhängiger Cloud-Sitzung wiederfinden (Prüfanweisung in der Datei).
- [ ] Merge des Arbeitsbranches nach `main` entscheiden – neue Sitzungen klonen nur `main`.
- [ ] `npm audit signatures` für Ruflo nicht abschließbar (Host `tuf-repo-cdn.sigstore.dev` blockiert).
- [x] Ruflo-Test innerhalb Claude Code durchgeführt (headless, MCP) – siehe docs/berichte/phase_0.1_ruflo/.
- [x] Kosten Ruflo-Testläufe gemessen (Anzeige ≈ 2,08 USD gesamt, 5+1 Läufe).
- [ ] Ruflo in interaktiver Cloud-Sitzung: MCP-Server `claude-flow` muss bestätigt werden; automatische Freigabe/SessionStart-Hook blockiert – Entscheidung Daniel.
- [ ] Nach Merge: neue Sitzung prüft TEST-ENTSCHEIDUNG-001 und ENTSCHEIDUNG-001 aus frischem Checkout.
- [ ] Microsoft-Schriften fehlen (Calibri/Arial ersetzt) – Lizenzfrage klären.
- [ ] Echte Master-Vorlage (.potx/.pptx) für Erstellungs- und QS-Tests bereitstellen.

## Nächste Schritte (Vorschlag)
- [x] Entscheidung Ruflo: verbindlich (ENTSCHEIDUNG-001).
- [ ] Projektstruktur festlegen (z. B. `CLAUDE.md`, `.claude/`, Verzeichnisse für Themenkarten/Master/Ausgaben).
- [ ] Setup-Skript für die Umgebung definieren, sobald Abhängigkeiten feststehen.
- [ ] Google-Drive-Workflow festlegen (Quellordner, Schreibrechte des Konnektors).

## Aus Phase 1 (PHASE_1_BESTAND.md)
- [ ] Prüfprogramm `pruefe_titelfolie.py` um Master/Layout-Prüfung erweitern (fehlendes Master-Wappen unerkannt).
- [ ] Schriften Prata, Raleway, BundesSans Office für Rendervorschau bereitstellen (Lizenz prüfen).
- [ ] Regel für Quellenfeld (Tabulator-Umbruch) festlegen.
