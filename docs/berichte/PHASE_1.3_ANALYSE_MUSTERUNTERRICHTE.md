# Phase 1.3 – Analyse Vorlagen und Musterunterrichte (dauerhaft gesichert, nicht wiederholen)

Stand 16.12.2026 · Ruflo-Aufgaben P1.3-A (`task-1797401547841-p4rl13`), P1.3-B (`task-1797401547859-vnblvy`).
Grundlage: Drive 00 `PHASE_1.3_AUFTRAG.md` (Fassung 06:22, SHA256 `d07143af…7752`), Arbeitsregel (SHA256 `aec1f95b…a1f`).
Zweck laut Klarstellung Daniel: Musterunterrichte **nur** für Folienreihenfolge, Einzelbilder mit Herkunft,
Ideen für Lernerfolgskontrollen und Klickfolgen. Keine Übernahme von Folien, Layouts, Designs, Texten, Prüfaufgaben.

## 1. Vorlagen
| Datei | Befund | Verwendung |
|---|---|---|
| Master PPT_Vorlage KfAusbZ PDM.pptx (ID `1QpQxiDA…`, SHA256 `6ac8a297…5bcc` bestätigt) | 12 Folien, 9144000×5143500 EMU, weiße Inhaltsflächen, Arial/Arial Narrow | **ausgeschlossen** (Daniel 16.12.2026). Erster Entwurf auf dieser Basis verworfen. |
| 01_Verbindliche_Titelfolie (06) | Master „Slide master 1“: Kopfband, Wappen klein, Textfeld „Kraftfahrausbildungszentrum Potsdam“, Hintergrund, Fußband; Layouts „Slide master 1“ und „Titelfolie“; Typografie Prata (Thema, gold F2E782) / Raleway | **maßgeblich für alle Folien** |
| Folienmaster_Potsdam_Dark_schlank.potx (ID `1TLGOaMy…`) | gleiche Bildteile wie Titelfolie (Herkunft der Titelfolie) | nur Information |
| Folienmaster Potsdam Dark.potx (ID `1uE7eeLr…`, 62 MB) | Masterstandard V1.2 §7 nennt sie als Produktionsvorlage | **nicht ladbar** (> 10 MB Connector-Grenze) |
| Masterstandard V1.2 (ID `1Vjjij5V…`, FREIGEGEBEN) | §8 Schrift ≥ 10 pt, Richtwerte 32–40/22–28 pt; §10 native Animationen; §11 Frage- und Lösungsfolien bei Kontrollen getrennt; §12 Hauptquellen Titel, Verzeichnis am Ende | gilt unverändert |

## 2. Musterunterrichte – Zugriff
| Datei | Größe | Prüftiefe |
|---|---|---|
| GS 10 Ruhender Verkehr (`12dzz06M…`) | 19 MB | nur Text (read_file_content); Bilder/image31.png und Animationen **nicht prüfbar** |
| GS 05 Vorfahrt (`194eGXQI…`) | 41 MB | nur Text; Lkw-Szenen F. 7, Fahrerblick F. 16 **nicht prüfbar** |
| ZS C 6.1 Lkw-Bremsen (`1shzbEX8…`) | 47 MB | nur Text; Unterscheidung Zeichnung/Foto **nicht prüfbar** |
| GS 02 Risikofaktor Mensch 2 (`1Ra-x2US…`, SHA256 `9b357524…5c33`) | 8,1 MB | vollständig (Struktur, Animationen, Bilder) |
| übrige 16 | 9,5–62 MB | nicht geprüft (nicht Teil der Fundstellen; > 10 MB bis auf GS 11, ZS C 10.1) |
Blockade: Drive-Connector lädt nur ≤ 10 MB. Die drei benannten Fundstellen-Dateien sind binär nicht zugänglich.

## 3. Befunde je Zweck
**Folienreihenfolge** – GS 10 und ZS C 6.1: Einstieg/Szenario vor der Titelfolie, dann Titel, Lernziele bzw. Fahrplan
(01–04/05), Inhalt, Fallbeispiele (Sachverhalt → Auswertung), Praxisbild, Zusammenfassung, Erfolgskontrolle.
ZS C 6.1: Fahrplan als wiederkehrende Rücksprungfolie (F. 11, 14, 18). GS 05: Fahrplan → Vorwissen (B → C/CE) → Inhalt → Gruppenauftrag.
GS 02: Lernziel & Überblick → Einstieg → Überblick wiederkehrend (F. 4, 8, 13, 16) → Erfolgskontrolle → Kernbotschaft.

**Einzelbilder** – GS 02: Bilder als „preencoded.png“ (Gamma-Export), mehrere sichtbar als „KI generated“ markiert;
Herkunft unklar, nicht verwendet. Ausgewählt stattdessen vorhandenes Bild aus dem Projekt-Medienregister:
`wls_multi2_gtf.png` (MIL-0002, Drive `1ves9A91…`, SHA256 `66d1b727…f0ff0` = Register), Motiv Militär-Lkw 8×8 mit
Wechselladesystem, Nachweis Fabien Tremoulinas / Wikimedia Commons, CC0 laut Register (Status „ungeprüft“);
erneute Lizenzprüfung an Commons in dieser Sitzung nicht möglich. Fahrzeugtyp nicht belegt. Keine Personen.
Bundeswehr.de: Bildnutzung nur nach vorheriger Zustimmung (Impressum) – nicht verwendet.

**Lernerfolgskontrollen (Ideen)** – Gruppenfälle (GS 10 F. 20, GS 05 F. 19 Räumzeitaufgabe), Multiple Choice mit
getrennter Auflösungsfolie (ZS C 6.1 F. 20/21), Quiz (GS 05 Kahoot-Link – nicht offline-fähig).

**Klickfolgen** – GS 02 F. 14/15: Klick 1 Frage erscheint, Klick 2 Frage aus/Antwort ein (Karteikartenprinzip);
F. 5/9/11: Punkte einzeln per Klick (Fly In/Ascend). Umgesetzt im gültigen Master: Frage vor Antwort (Folie 5 des Musters).

## 4. Altinhalte – nicht übernommen (Beispiele fachlicher Abweichungen)
GS 10 F. 7 ordnet „An Kreuzungen/Einmündungen (bis 5 m)“ einem „eingeschränkten Haltverbot (§ 12 Abs. 2)“ zu;
§ 12 Abs. 2 StVO definiert das Parken, § 12 Abs. 3 Nr. 1 regelt das Parkverbot (5 m bzw. 8 m bei Radweg).
GS 10 F. 8 zu § 12 Abs. 3a unvollständig (Sonder-, Kur-, Klinikgebiete; „regelmäßig“; „innerhalb geschlossener Ortschaften“).
Abgleich: gesetze-im-internet.de, § 12 StVO, abgerufen 16.12.2026 (SHA256 Seite `818e8222…f5de`).
