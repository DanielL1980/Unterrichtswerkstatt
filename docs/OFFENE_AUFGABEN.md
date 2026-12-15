# Offene Aufgaben

## Blockaden / Klärungsbedarf
- [ ] GitHub-API für `ruvnet/ruflo` gesperrt – bei Bedarf Repo über `add_repo` (read) anbinden.
- [ ] `www.gesetze-im-internet.de` trotz Freigabe Timeout – erneut testen.
- [ ] Design-Plugins (Figma, Notion, Slack, Asana, Linear, Atlassian, Intercom) scheitern am Proxy – nur freigeben, falls benötigt.
- [ ] Persistenz zwischen Sitzungen praktisch verifizieren (neue Sitzung starten, Branch/Settings prüfen).

## Aus Phase 0.1
- [ ] TEST-ENTSCHEIDUNG-001 in neuer, unabhängiger Cloud-Sitzung wiederfinden (Prüfanweisung in der Datei).
- [ ] Merge des Arbeitsbranches nach `main` entscheiden – neue Sitzungen klonen nur `main`.
- [ ] `npm audit signatures` für Ruflo nicht abschließbar (Host `tuf-repo-cdn.sigstore.dev` blockiert).
- [ ] Ruflo-Test innerhalb Claude Code (MCP/Hooks) nicht durchgeführt – erfordert Sitzungsneustart mit Ruflo-Konfiguration.
- [ ] Tokenverbrauch Ruflo nicht gemessen.
- [ ] Microsoft-Schriften fehlen (Calibri/Arial ersetzt) – Lizenzfrage klären.
- [ ] Echte Master-Vorlage (.potx/.pptx) für Erstellungs- und QS-Tests bereitstellen.

## Nächste Schritte (Vorschlag)
- [ ] Entscheidung Ruflo: derzeit kein nachgewiesener Mehrwert gegenüber nativen Subagenten.
- [ ] Projektstruktur festlegen (z. B. `CLAUDE.md`, `.claude/`, Verzeichnisse für Themenkarten/Master/Ausgaben).
- [ ] Setup-Skript für die Umgebung definieren, sobald Abhängigkeiten feststehen.
- [ ] Google-Drive-Workflow festlegen (Quellordner, Schreibrechte des Konnektors).
