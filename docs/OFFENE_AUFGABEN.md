# Offene Aufgaben

## Blockaden / Klärungsbedarf
- [ ] GitHub-API für `ruvnet/ruflo` gesperrt – bei Bedarf Repo über `add_repo` (read) anbinden.
- [x] Phase 1.1: Fachquellen-Hosts in Umgebung „Unterrichtswerkstatt“ freigegeben und getestet (ENTSCHEIDUNG-004).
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
- [x] Prüfung v2 (`tools/pruefe_titelfolie_v2.py`) – 19/19 Testfälle wie erwartet.
- [x] Prata, Raleway (OFL) bereitgestellt; BundesSans Office in der Vorschau durch Inter ersetzt und gekennzeichnet (ENTSCHEIDUNG-005).
- [x] Quellenfeld: je Quelle ein Absatz, Kapazität 3 Zeilen, Befund per `tools/pruefe_quellenfeld.py`.
- [x] Titelquellen ≤ 3 Hauptquellen, Kurzbeleg oder nur im Schlussverzeichnis (ENTSCHEIDUNG-005).
- [ ] gesetze-im-internet.de: sporadische Verbindungsabbrüche durch Gegenstelle (curl 35) – Abrufe mit Wiederholung.

## Aus Phase 1.2 (PHASE_1.2_ERGEBNIS.md)
- [ ] Sichtprüfung der Arbeitskopie B02 in PowerPoint durch Daniel (Folien 1–4).
- [ ] Gestaltung von Inhalts- und Schlussfolien (Quellenverzeichnis) verbindlich festlegen – Testfolien sind nur Platzhalter.
- [ ] Zitierform der Vollbelege (Reihenfolge, Stand/Fassung, Abrufdatum) festlegen.
- [ ] Platzprüfung für Schlussfolien (Überlauf bei langen Einträgen) ergänzen, sobald deren Gestaltung feststeht.

## Aus Phase 1.3 (PHASE_1.3_ERGEBNIS.md)
- [ ] Sichtprüfung Muster-PPTX (Drive 01) Folien 1–7, Animationstest Folie 5 durch Daniel.
- [ ] Entscheidungen: Zitierform, Fließtextgrößen, Elementanordnung, Fahrplan, Quellenverzeichnis-Gruppierung, Fußkennzeichnung.
- [ ] Bildrechte MIL-0002 (CC0 laut Register) bestätigen; Commons-Abruf in Umgebung nicht möglich.
- [ ] Musterunterrichte > 10 MB (GS 10, GS 05, ZS C 6.1, Potsdam Dark.potx) nur Text/nicht prüfbar.

## Aus Phase 1.4 (PHASE_1.4_ERGEBNIS.md, PR #6)
- [ ] Einrichtung Google-OAuth durch Daniel (Ergebnisbericht Abschnitt 4), danach Live-Abnahme L0–L5 in neuer Sitzung.
- [x] Erreichbarkeit www.googleapis.com / oauth2.googleapis.com live bestätigt (16.12.2026).
- [ ] Bildrechte Musterunterrichte: iStock-Wasserzeichen (GS-10 F12/F21), eingescannte Fachbuchgrafiken (ZS C 6.1) – nicht verwenden.
