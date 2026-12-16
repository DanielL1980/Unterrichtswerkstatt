# Phase 1.4 – Ergebnis: Große Originaldateien direkt mit Google Drive austauschen

Stand 16.12.2026 · Grundlagen: `PHASE_1.4_AUFTRAG.md` (Drive 00, SHA256 `af48eafd…ce97`),
`ENTSCHEIDUNG-006_FRAGE_UND_ANTWORT.md` (SHA256 `bb32cda1…5944`), Arbeitsregel Sitzungen und Übergaben.

**Status: Entwicklung lokal fertig und simuliert geprüft. Live-Abnahme blockiert – fehlende Anmeldung (Einrichtung durch
Daniel, Abschnitt 4) und noch nicht freigegebene Erreichbarkeitsprüfung. Kein Live-Erfolg gemeldet.**

## 1. Anschluss Phase 1.3 und ENTSCHEIDUNG-006
- PR #5 offen, nicht gemergt. ENTSCHEIDUNG-006 dort übernommen (Commit `a17b2fa`): `docs/entscheidungen/ENTSCHEIDUNG-006_FRAGE_UND_ANTWORT.md`,
  Regel in `CLAUDE.md`, Prüfung A2 in `tools/pruefe_masterbindung.py`. Beide Varianten zulässig; keine Folie umgebaut; Master unverändert.
- Drive-Anbindung laut Auftrag **separat vom aktuellen main** auf Branch `claude/drive-api-phase14` (PR siehe Abschnitt 6).

## 2. Ergebnisse
| Datei | Zweck |
|---|---|
| `tools/drive_api.py` | Direkter Drive-API-Client: Download `files.get?alt=media` mit Range-Blöcken und Fortsetzung, Upload `uploadType=resumable` in 256-KiB-Vielfachen mit Statusabfrage, Wiederholung bei 429/5xx/Abbruch, Token-Erneuerung bei 401, neue Sitzung bei 404/410, kein Überschreiben, SHA-256/Bytezahl-Abgleich, keine Geheimnisse in Ausgaben |
| `tools/test_drive_api.py` | 10 simulierte Tests gegen lokalen Drive-Nachbau |
| `tools/abnahme_drive_api.py` | Live-Abnahme L0–L5 (25-MiB-Testdatei mit Unterbrechung, Rücklesen, B22-Download mit Indexhash) |
| `tools/drive_anmeldung_lokal.py` | Einmalige OAuth-Anmeldung auf Daniels Rechner (Loopback + PKCE, nur Standardbibliothek) |
| `docs/berichte/TESTPROTOKOLL_PHASE_1.4.md` | Testprotokoll mit Trennung lokal/simuliert/live, Bildsichtung B06/B16/B22 |
Der Claude-Drive-Konnektor bleibt für kleine Dateien unverändert im Einsatz.
Berechtigungen: nur `drive.readonly` (Altbestand lesen) und `drive.file` (nur selbst angelegte Dateien schreiben) – Bestandsdateien
sind damit technisch nicht überschreibbar. Keine öffentlichen Links, keine Zugangsdaten, Sitzungs-URLs oder Unterrichtsdateien in Git.

## 3. Prüfstand
| Stufe | Ergebnis |
|---|---|
| Lokal | A2-Prüfung: Muster, V1, V2 Exit 0; N3–N5 Exit 1. Syntaxprüfung aller neuen Werkzeuge |
| Simuliert | `test_drive_api.py` 10/10 OK (Unterbrechung/Fortsetzung Up- und Download, Token- und Sitzungsablauf, 403/404, kein Überschreiben, Prüfsummen, keine Geheimnisse, Abnahmeskript) |
| Live | **nicht durchgeführt.** Erreichbarkeits- und Anmeldeprüfung vom Auto-Modus blockiert (Freigabe durch Daniel ausstehend); keine API-Anmeldung eingerichtet |
Folienindex: Hash GS-02 stimmt mit Phase-1.3-Wert überein. Bildsichtung B06/B16/B22: iStock-Wasserzeichen (GS-10 F12, F21),
eingescannte Fachbuchgrafiken (ZS C 6.1 F5–F9), Herkunft übriger Bilder unbelegt – Details im Testprotokoll.

## 4. Einrichtung durch Daniel – Schritt für Schritt
Einmalig, ca. 20 Minuten. Werte nie in Chat, Git oder Dokumente kopieren.
1. **Google-Cloud-Projekt:** console.cloud.google.com öffnen → oben Projektauswahl → „Neues Projekt“ → Name z. B. `unterrichtswerkstatt` → Erstellen.
2. **Drive-API aktivieren:** Im Projekt „APIs & Dienste“ → „Bibliothek“ → „Google Drive API“ suchen → „Aktivieren“.
3. **Zustimmungsbildschirm:** „APIs & Dienste“ → „OAuth-Zustimmungsbildschirm“ (neuere Oberfläche: „Google Auth Platform“) →
   Nutzertyp **Extern** → App-Name `Unterrichtswerkstatt`, eigene E-Mail als Support- und Entwicklerkontakt → Bereiche:
   `.../auth/drive.readonly` und `.../auth/drive.file` hinzufügen → eigenes Google-Konto als Testnutzer eintragen.
   Hinweis: Im Status „Test“ verfallen Refresh-Tokens nach 7 Tagen. Für Dauerbetrieb Status „In Produktion“ setzen
   (bei Eigennutzung ohne Prüfung möglich; Google zeigt dann beim Anmelden einen Hinweis „App nicht überprüft“ – mit
   „Erweitert → Weiter“ bestätigen).
4. **OAuth-Client:** „Anmeldedaten“ (bzw. „Clients“) → „Anmeldedaten erstellen“ → „OAuth-Client-ID“ → Anwendungstyp
   **Desktop-App** → Erstellen → JSON herunterladen (`client_secret_….json`), lokal aufbewahren.
5. **Anmeldung auf dem eigenen Rechner:** Python 3 nötig. `tools/drive_anmeldung_lokal.py` aus dem Branch
   `claude/drive-api-phase14` (GitHub, Datei „Raw“ → speichern) in denselben Ordner wie die JSON legen, Terminal dort öffnen:
   `python3 drive_anmeldung_lokal.py client_secret_….json` → Browser: Google-Konto wählen, beide Bereiche erlauben.
   Das Terminal zeigt drei Zeilen `DRIVE_OAUTH_CLIENT_ID=…`, `DRIVE_OAUTH_CLIENT_SECRET=…`, `DRIVE_OAUTH_REFRESH_TOKEN=…`.
6. **In der Cloud-Umgebung eintragen:** claude.ai/code → Umgebungsmenü in der Titelleiste der Sitzung → Umgebung
   „Unterrichtswerkstatt“ → Bearbeiten → **Umgebungsvariablen** → die drei Zeilen einfügen → Speichern.
   Hinweis: Umgebungsvariablen sind für alle Sitzungen dieser Umgebung im Klartext lesbar; die Umgebung ist persönlich.
   (Netzwerk-Secrets eignen sich hier nicht, weil das Zugriffstoken stündlich über einen Refresh-Token erneuert werden muss.)
7. **Neue Sitzung** starten (Variablen gelten erst dann) und Claude beauftragen: „Phase 1.4 Live-Abnahme ausführen“.
   Claude führt dann `python3 tools/drive_api.py anmeldung` und `python3 tools/abnahme_drive_api.py <Arbeitsordner>` aus.
8. **Widerruf jederzeit:** myaccount.google.com → Sicherheit → Drittanbieter-Apps → „Unterrichtswerkstatt“ → Zugriff entfernen.
Zusätzlich bei Rückfrage am Ende dieser Sitzung: Erreichbarkeitsprüfung der Google-Endpunkte freigeben.
Eine Freischaltung weiterer Hosts ist nach der Netzrichtlinie (`*.googleapis.com` erlaubt) voraussichtlich nicht nötig – live unbestätigt.

## 5. Ruflo-Aufgaben
P1.4-A `task-1797406055055-revub7` erledigt · P1.4-B `task-1797406055092-ovpstr` offen (blockiert: Freigabe/Anmeldung) ·
P1.4-C `task-1797406055107-qsuaan` erledigt · P1.4-D `task-1797406055122-ytc7u4` erledigt (Index/Bildsichtung; Live-Abnahme offen) ·
P1.4-E `task-1797406055140-aghpqc` Übergabe.

## 6. Git-Stand
- PR #5 (`claude/bold-carson-pwdhqk`): + `a17b2fa` ENTSCHEIDUNG-006; Statusdateien mit Phase-1.4-Eintrag. Kein Merge.
- Neuer Branch `claude/drive-api-phase14` ab main `573da71`: Drive-Werkzeuge und Berichte Phase 1.4, eigener PR. Kein Merge.

## 7. Nächster Schritt
Daniel: Einrichtung Abschnitt 4 (Schritte 1–7). Danach in neuer Sitzung Live-Abnahme L0–L5, Nachweise in 09, Bericht ergänzen.

## Kurzstand
1. Phase 1.4 Drive-API – lokal/simuliert fertig, Live-Abnahme blockiert (Anmeldung fehlt).
2. Branches: PR #5 `claude/bold-carson-pwdhqk` (`a17b2fa` ff.), neu `claude/drive-api-phase14` (eigener PR); kein Merge.
3. Gültig: ENTSCHEIDUNG-001…006, Masterstandard V1.2, Masterbindung Titelfolie, Arbeitsregel Sitzungen.
4. Erledigt/geprüft: A2-Prüfung (6 Fälle), drive_api 10/10 simuliert, Index-Hash GS-02, Bildsichtung B06/B16/B22.
5. Dateien: Drive 00 PHASE_1.4_ERGEBNIS.md, 09 Testprotokoll und Testausgaben; GitHub Branches oben.
6. Offen: keine API-Anmeldung; Erreichbarkeitsprüfung nicht freigegeben; keine Live-Übertragung.
7. Nächster Schritt: Einrichtung Abschnitt 4, dann Live-Abnahme in neuer Sitzung.
8. Daniels Prüfauftrag: Einrichtung Abschnitt 4; weiterhin Phase-1.3-Muster Folie 5 (Animation) in PowerPoint.
