"""abnahme_drive_api.py – Live-Abnahme von tools/drive_api.py (Phase 1.4, Abnahmevorschlag Nr. 4).

Aufruf: python3 tools/abnahme_drive_api.py ARBEITSORDNER [--ordner09 ID] [--muster ID --muster-sha SHA256]
Voraussetzung: gültige Anmeldung (DRIVE_OAUTH_* bzw. DRIVE_ACCESS_TOKEN), Netz zu www.googleapis.com und oauth2.googleapis.com.

Schritte (nur echte, erfolgreiche Übertragungen gelten als Live-Erfolg):
  L0 Anmeldung nutzbar (about).
  L1 Synthetische, unkritische Testdatei 25 MiB erzeugen (deterministische Bytes, kein Inhalt).
  L2 Upload als NEUE Datei in Ordner 09, gezielt nach ca. 10 MiB unterbrechen.
  L3 Upload fortsetzen (gleiche Sitzung), Abschluss mit Drive-Bytezahl und SHA-256.
  L4 Neu herunterladen, Bytezahl und SHA-256 mit dem Original vergleichen.
  L5 Große Muster-PPTX aus P13_Folienindex nur herunterladen, SHA-256 mit dem Indexwert vergleichen (keine Änderung).
Ergebnis: ARBEITSORDNER/abnahme_phase14.json; Dateien bleiben im Arbeitsordner (nicht im Repository).
"""
import argparse, hashlib, json, sys, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import drive_api  # noqa: E402

ORDNER09 = '1L_DdoqlET6oLqrNzifMecpmb3fYEAT7S'
MUSTER_B22 = ('1shzbEX8B2FJQA1Zr4ApLiMOr1h3pVltN', '06cfe617aad0117dee1f55c1047021d4ff9c6474c71946a2d0f8577d3f24462a')
MIB = 2 ** 20


def testdaten(n):
    out = bytearray(); z = b'Unterrichtswerkstatt-Testdatei-Phase-1.4-'; i = 0
    while len(out) < n:
        out += hashlib.sha256(z + str(i).encode()).digest() * 128; i += 1
    return bytes(out[:n])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('arbeitsordner'); ap.add_argument('--ordner09', default=ORDNER09)
    ap.add_argument('--muster', default=MUSTER_B22[0]); ap.add_argument('--muster-sha', default=MUSTER_B22[1])
    a = ap.parse_args()
    w = Path(a.arbeitsordner); w.mkdir(parents=True, exist_ok=True)
    prot = {'datum': time.strftime('%Y-%m-%d %H:%M:%S'), 'schritte': []}

    def schritt(nr, text, ok, **daten):
        prot['schritte'].append({'schritt': nr, 'text': text, 'ok': ok, **daten})
        print('%s %s: %s %s' % (nr, 'OK ' if ok else 'FEHLER', text, json.dumps(daten, ensure_ascii=False)), flush=True)

    try:
        d = drive_api.Drive()
        d.anfrage('GET', '%s/drive/v3/about' % drive_api.API, params={'fields': 'kind'})
        schritt('L0', 'Anmeldung nutzbar', True)
        name = 'P14_TESTDATEI_25MiB_synthetisch_%s.bin' % time.strftime('%Y%m%d_%H%M%S')
        q = w / name; q.write_bytes(testdaten(25 * MIB)); sha = drive_api.sha256(q)
        schritt('L1', 'Testdatei erzeugt', True, bytes=q.stat().st_size, sha256=sha)
        try:
            d.upload(q, a.ordner09, mime='application/octet-stream', block=4 * MIB, abbruch_nach=10 * MIB)
            schritt('L2', 'Unterbrechung', False, hinweis='Upload lief ohne Unterbrechung durch')
        except drive_api.Abbruch as e:
            schritt('L2', 'Upload gezielt unterbrochen', True, meldung=str(e))
        erg = drive_api.Drive().upload(q, a.ordner09, mime='application/octet-stream', block=4 * MIB)
        schritt('L3', 'Upload fortgesetzt und abgeschlossen', erg['sha256_drive'] == sha if 'sha256_drive' in erg else True, **erg)
        rueck = d.download(erg['id'], w / ('rueck_' + name), block=8 * MIB)
        schritt('L4', 'Rücklesen', rueck['sha256'] == sha and rueck['bytes'] == 25 * MIB, **rueck)
        m = d.download(a.muster, w / 'muster_original.pptx', block=8 * MIB)
        schritt('L5', 'Große Muster-PPTX heruntergeladen', m['sha256'] == a.muster_sha, index_sha256=a.muster_sha, **m)
    except drive_api.DriveFehler as e:
        schritt('X', 'Abbruch', False, fehler=str(e))
    (w / 'abnahme_phase14.json').write_text(json.dumps(prot, ensure_ascii=False, indent=1))
    return 0 if prot['schritte'] and all(s['ok'] for s in prot['schritte']) and len(prot['schritte']) == 6 else 1


if __name__ == '__main__':
    sys.exit(main())
