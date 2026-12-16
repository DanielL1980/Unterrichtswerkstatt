# Phase 1.4 – Nachprüfung OAuth-Einrichtung (vor der Einrichtung)

Stand 16.12.2026 · Ruflo P1.4-F `task-1797407505100-ncr54o` · Anlass: Nachprüfung durch ChatGPT (4 Punkte).
Grundlage: Phase-1.4-Stand PR #6 (`97060e6`). Bestehende Entwicklung erhalten; nur der neue Anmeldemodus wurde getestet.

**Ergebnis:** Der bisherige Einrichtungsvorschlag (eigenes Cloud-Projekt, Refresh-Token als Umgebungsvariable, Skript am PC)
erfüllt Punkt 2 **nicht** und braucht einen PC. Er wird ersetzt durch: **Projektkonto + Kurzzeit-Token als Netzwerk-Secret.**

## 1. Zugriffsbegrenzung auf Projektdateien
| Mittel | Wirkung | Bewertung |
|---|---|---|
| Bereich `drive.readonly` am Hauptkonto | Lesezugriff auf **das gesamte** Drive Daniels | zu breit |
| Nur `drive.file` | Schreiben nur eigener Dateien; vorhandene Dateien (Musterunterrichte) nur nach Einzelfreigabe über Google-Picker lesbar | sicher, aber Picker braucht eigene Web-App – hoher Aufwand |
| Dienstkonto (Service Account) | sieht nur freigegebene Ordner | Schlüsseldatei liegt im Klartext vor; nach bekanntem Google-Verhalten (hier nicht geprüft) kein eigener Speicherplatz für Uploads in „Meine Ablage“ – für Uploads ungeeignet |
| **Eigenes Projektkonto** (zweites Google-Konto) + Freigabe nur der Projektordner | Token des Projektkontos sieht **nur** freigegebene Ordner | **empfohlen**, technisch durch Google erzwungen |
Empfohlene Freigaben an das Projektkonto:
- **Betrachter:** Ordner mit den 20 Musterunterrichten, Ordner 06 (verbindliche Titelfolie).
- **Bearbeiter:** nur die Ablageordner, in die geschrieben wird (00, 01, 09).
- Bereiche im Token: `drive.readonly` + `drive.file`. Folge: Das Projektkonto kann in 00/01/09 **neue** Dateien anlegen,
  vorhandene Dateien Daniels aber nicht ändern (drive.file), obwohl es dort Bearbeiter ist. Altbestand bleibt schreibgeschützt.
- Neue Dateien gehören dem Projektkonto (dessen 15 GB); Daniel sieht sie im Ordner wie bisher.
Unsicher, live zu bestätigen: Anlegen in einem freigegebenen Ordner allein mit `drive.file` – erwartet, aber hier nicht belegt und nicht getestet.

## 2. Sichere Speicherung der Zugangsdaten
Geprüfte Speicherorte in der Claude-Cloud-Umgebung:
| Ort | Sichtbarkeit | Eignung |
|---|---|---|
| Umgebungsvariable | Klartext für alle Sitzungen, Agenten und Befehle der Umgebung | **ungeeignet** für dauerhafte Geheimnisse |
| Datei im Container/Repo | Klartext; Repo zusätzlich verbreitet | ungeeignet |
| **Netzwerk-Secret** der Umgebung (sicheres Formular) | Wert wird nie an die Sitzung gegeben; der Proxy setzt ihn nur in Anfragen an den genannten Host als Kopfzeile ein | **geeignet**, aber nur für feste Kopfzeilen |
Folgerung: Ein Refresh-Token muss im Anfragekörper an `oauth2.googleapis.com` gesendet werden – das kann der Proxy nicht
einsetzen. Ein dauerhafter, für Agenten unsichtbarer OAuth-Zugang ist in dieser Umgebung **ohne Zusatzdienst nicht möglich**.
Ein Vermittlungsdienst (z. B. Cloud Run mit Secret Manager) würde das lösen, setzt aber ein Abrechnungskonto voraus –
nach Projektregel ausgeschlossen. Lösung: **Kurzzeit-Zugriffstoken (gültig 60 min) als Netzwerk-Secret für
`www.googleapis.com`**. Kein Refresh-Token, kein Client-Secret in der Umgebung. Nach Ablauf ist ein abgefangener Wert wertlos.
Umsetzung im Code: `DRIVE_AUTH=proxy` (nicht geheim) in `tools/drive_api.py`: sendet einen Platzhalter, den der Proxy
ersetzt; bei Ablauf klare Meldung statt Erneuerungsversuch. Test `test_11_proxy_anmeldung` (simuliert) bestanden.
Upload-Sitzungen laufen ebenfalls über `www.googleapis.com`; Download der 47-MB-Muster und 25-MiB-Abnahme passen in 60 min.
Nicht live bestätigt: dass der Proxy die Kopfzeile bei diesem Host tatsächlich einsetzt (erst mit echtem Token prüfbar).

## 3. iPhone oder Windows-PC?
| Schritt | Bisheriger Vorschlag | Neue Empfehlung |
|---|---|---|
| Cloud-Projekt, Zustimmungsbildschirm, Client | Cloud Console (am iPhone mühsam) | **entfällt** |
| Anmeldeskript | Python am PC – **PC nötig** | **entfällt** |
| Projektkonto anlegen | – | iPhone: Safari, accounts.google.com → Konto erstellen |
| Ordner freigeben | – | iPhone: Google-Drive-App → Ordner → „Teilen“ |
| Kurzzeit-Token holen | – | iPhone: Safari, OAuth 2.0 Playground |
| Token hinterlegen | Umgebungsvariable | Sicheres Formular in der Claude-App bzw. claude.ai (Umgebung → Bearbeiten → Netzwerk-Secrets) |
Bewertung: **Vollständig vom iPhone aus möglich – nicht selbst getestet.** Unsicher: Bedienbarkeit des OAuth Playground in
iOS-Safari (bei Problemen „Desktop-Website anfordern“) und ob das Formular in der iOS-App erscheint (sonst über claude.ai in Safari).

## 4. Empfehlung mit geringstem Aufwand
**Einmalig (ca. 10 Minuten, iPhone):**
1. Safari, privates Fenster → accounts.google.com → „Konto erstellen“ → „Für mich“ → Name z. B. „Unterrichtswerkstatt Projekt“.
   Neues Gmail-Konto anlegen. Danach abmelden.
2. Google-Drive-App (Daniels Konto) → Ordner der 20 Musterunterrichte → „…“ → Teilen → Projektkonto als **Betrachter**.
   Ebenso Ordner 06 als Betrachter; Ordner 00, 01, 09 als **Bearbeiter**. Benachrichtigung abschalten.
3. Claude den Ordnernamen der Musterunterrichte nennen (falls nicht 06/09) – keine Zugangsdaten.
**Je Sitzung mit großen Dateien (ca. 3 Minuten):**
4. Safari, privates Fenster → developers.google.com/oauthplayground → mit dem **Projektkonto** anmelden →
   in Schritt 1 „Drive API v3“ öffnen, nur `…/auth/drive.readonly` und `…/auth/drive.file` anhaken → „Authorize APIs“ →
   in Schritt 2 „Exchange authorization code for tokens“ → Feld **Access token** kopieren (beginnt meist mit `ya29.`).
5. In der Claude-Sitzung erscheint auf Anfrage ein sicheres Formular für `www.googleapis.com` → Token einfügen → Speichern.
   Ohne Formular: claude.ai → Umgebungsmenü der Sitzung → Bearbeiten → Netzwerk-Secrets → Host `www.googleapis.com`,
   Kopfzeile `Authorization`, Präfix `Bearer`.
6. Token nie in den Chat einfügen. Nach 60 Minuten verfällt es automatisch.
**Widerruf:** Projektkonto → myaccount.google.com → Sicherheit → Drittanbieter-Apps → „Google OAuth 2.0 Playground“ entfernen;
oder Ordnerfreigaben entziehen.
Hinweis: Der Playground nutzt Googles eigenen OAuth-Client. Dort ausgestellte Refresh-Tokens werden nach bekannter Angabe
nach 24 h widerrufen (nicht geprüft); hier wird ohnehin nur das Zugriffstoken genutzt.
Bisheriger Vorschlag (eigener Client, `drive_anmeldung_lokal.py`, Umgebungsvariablen) bleibt im Code als Option erhalten,
wird aber wegen Klartextspeicherung **nicht empfohlen**.

## 5. Offene Punkte / nicht geprüft
- Live: Einsetzen des Netzwerk-Secrets durch den Proxy, `drive.file`-Anlage in freigegebenem Ordner, Abnahme L0–L5.
- iPhone-Ablauf nicht selbst durchgeführt.
- Ordner-ID der 20 Musterunterrichte: Information unvollständig – bitte Ordnernamen nennen oder Freigabe auf Einzeldateien.

## Kurzstand
1. Phase 1.4 Nachprüfung OAuth – abgeschlossen, Empfehlung geändert (Projektkonto + Kurzzeit-Token, kein PC).
2. Branch `claude/drive-api-phase14`, PR #6 offen; kein Merge. PR #5 unverändert offen.
3. Gültig: ENTSCHEIDUNG-001…006, Arbeitsregel Sitzungen; Projektregel „keine kostenpflichtigen Dienste“.
4. Erledigt/geprüft: Bewertung 4 Punkte; `DRIVE_AUTH=proxy` + Test 11 (simuliert) bestanden.
5. Dateien: Drive 00 PHASE_1.4_NACHPRUEFUNG_OAUTH.md; Repo docs/berichte/ gleichnamig.
6. Offen: keine Live-Anmeldung; iPhone-Ablauf ungetestet; Ordner der Musterunterrichte unbekannt.
7. Nächster Schritt: Daniel Schritte 1–3; danach Sitzung „Phase 1.4 Live-Abnahme“ mit Schritten 4–5.
8. Daniels Prüfauftrag: Empfehlung Abschnitt 4 freigeben oder ablehnen.
