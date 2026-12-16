# Testprotokoll Phase 1.4 – Drive-API-Client, Entscheidung 006, Bildsichtung

Stand 16.12.2026 · Ruflo P1.4-A … P1.4-E · Prüfstufen getrennt: **lokal**, **simuliert**, **live**.

## 1. ENTSCHEIDUNG-006 – Prüfung A2 (lokal)
`tools/pruefe_masterbindung.py` (Branch PR #5, Commit `a17b2fa`): Frage und Antwort auf einer Folie → Antwort nur über
eigenen Klick-Eingangseffekt. Getrennte Folien zulässig.
| Fall | Ergebnis |
|---|---|
| Muster Phase 1.3 unverändert (Fall → Klick 1 Frage → Klick 2 Antwort) | Exit 0 |
| V1 Frage und Lösung auf getrennten Folien | Exit 0 |
| V2 Frage von Anfang an sichtbar, Antwort Klick 1 | Exit 0 |
| N3 Antwort ohne Animation | Exit 1 – A2 „von Anfang an sichtbar“ |
| N4 Antwort „mit vorherigem“ | Exit 1 – A2 „automatisch (withEffect)“ |
| N5 Antwort „nach vorherigem“ | Exit 1 – A2 „automatisch (afterEffect)“ |
Keine Folie umgebaut. Wiedergabe in PowerPoint nicht geprüft.

## 2. Drive-API-Client – simuliert (lokaler Nachbau, `tools/test_drive_api.py`, 10/10 OK)
Nachbau des dokumentierten Verhaltens (alt=media + Range, uploadType=resumable, 308/Range, Status `bytes */N`).
| Test | Inhalt | Ergebnis |
|---|---|---|
| 01 | Download 25 MiB in 4-MiB-Blöcken mit abgelaufenem Token (401), Verbindungsabbruch mitten im Block, 503 | OK, SHA-256 gleich |
| 02 | Fortsetzung aus Teildatei (7 MiB + 123 B vorhanden) | OK, nur Restbytes geladen (3 Blöcke) |
| 03 | Google-eigenes Format abgelehnt; vorhandene Zieldatei nicht überschrieben | OK |
| 04 | Prüfsummenabweichung → Abbruch, keine Zieldatei | OK |
| 05 | Upload 25 MiB, gezielt nach 10 MiB unterbrochen, Fortsetzung (mit 503 und Teilannahme), Rücklesen | OK, Fortsetzung ab bestätigtem Byte, SHA-256 gleich |
| 06 | Gleichnamige Datei im Zielordner → kein Überschreiben | OK |
| 07 | Upload-Sitzung abgelaufen (404) → neue Sitzung | OK |
| 08 | 403 ohne Wiederholung, 404, widerrufenes Refresh-Token, fehlende Anmeldung | OK, verständliche Meldungen |
| 09 | Ausgaben ohne Token, Sitzungs-URL, Secret; Statusordner Rechte 700, nach Abschluss leer | OK |
| 10 | Abnahmeskript `abnahme_drive_api.py` L0–L5 gegen Nachbau | OK |
Der Nachbau ersetzt keinen Live-Test.

## 3. Live
| Prüfung | Ergebnis |
|---|---|
| Erreichbarkeit (nach Daniels Freigabe, ohne Anmeldung) | www.googleapis.com/drive/v3/about **401** (API erreichbar, Anmeldung fehlt) · upload/drive/v3/files **405** auf GET (erreichbar) · content.googleapis.com **401** · oauth2.googleapis.com/token **404** auf GET (erreichbar, erwartet POST) · accounts.google.com **302** · drive.google.com **gesperrt** (Proxy 403, für API nicht nötig) |
| Vorhandene Anmeldequellen | kein gcloud-Konto, keine Application-Default-Credentials, kein Metadatendienst. Gesetzt: `CLOUDSDK_AUTH_ACCESS_TOKEN` – Herkunft und Bereich unbekannt, nicht von Daniel für Drive freigegeben, **nicht verwendet** |
| Autorisierte Anmeldung für die Drive-API | **nicht vorhanden/nicht geprüft** – Claude-Drive-Konnektor ist kein API-Zugang; keine eigene OAuth-Anmeldung eingerichtet |
| Abnahme L0–L5 (25 MiB Upload mit Unterbrechung, Rücklesen, B22-Download mit Hash) | **nicht durchgeführt** – kein Live-Erfolg gemeldet |
Ergebnis: Netzwerk für die Drive-API ausreichend, keine Freischaltung nötig. Es fehlt nur die autorisierte Anmeldung.

## 4. Folienindex und Bildübersichten (Ordner 09, ChatGPT) – Auswertung
- `P13_Folienindex.md` (SHA256 `c6098ad1…edcc`): 20 Originale, 459 Folien, je Datei Drive-ID und SHA-256.
  Gegenprobe: Indexwert GS-02 (`9b357524…5c33`) = eigener Phase-1.3-Wert → Index für Hashvergleich verwendbar.
- Nachgeholte Sichtung (nur verkleinerte Übersichten, keine Originalbilder, Herkunft nirgends belegt):
| Datei | Befund |
|---|---|
| B06 GS-10 Ruhender Verkehr | F15 image31.png (Absicherung Autobahn, Warndreieck) jetzt sichtbar: fotorealistisch, Herkunft unbelegt. F12 image21.png und F21 image37.png mit **iStock-Wasserzeichen** → ohne Lizenznachweis nicht verwendbar. F8 image10.png Zeichen 283 mit Zusatzzeichen Lkw – Vorlage für eigene Zeichendarstellung, Herkunft unbelegt |
| B16 GS-05 Vorfahrt | Zahlreiche fotorealistische Lkw-/Fahrerblick-Szenen (F7, F10, F16–F18); Gestaltung deutet auf mögliche KI-Erzeugung, nicht belegt. F12 image29.png defekter Bildplatzhalter |
| B22 ZS C 6.1 Lkw-Bremsen | F5–F9 Strichzeichnungen mit Rasterstruktur, offenbar **eingescannte Fachbuchabbildungen** → Urheberrecht Verlag, nicht verwendbar ohne Erlaubnis. F11/F28/F31–F33 Bauteil-Produktbilder → Herstellerrechte unklar |
Keine Bilder übernommen. Bildrechte bleiben gesondert zu klären.
