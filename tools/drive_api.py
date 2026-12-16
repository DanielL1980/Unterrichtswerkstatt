"""drive_api.py – direkter Google-Drive-API-Client für große Originaldateien (Phase 1.4).

Zweck: Originaldateien (z. B. Musterunterrichte > 10 MB) bytegenau herunter- und neue Dateien hochladen, ohne
Base64 im Chat. Der Claude-Drive-Konnektor bleibt für kleine Dateien zuständig.

Aufruf:
  python3 tools/drive_api.py meta     DATEI_ID
  python3 tools/drive_api.py download DATEI_ID ZIELDATEI [--block MiB]
  python3 tools/drive_api.py upload   QUELLDATEI --parent ORDNER_ID [--name NAME] [--mime TYP] [--block MiB]
                                      [--abbruch-nach BYTES]   (nur Abnahmetest: Übertragung gezielt unterbrechen)
  python3 tools/drive_api.py anmeldung                         (prüft nur, ob eine Anmeldung nutzbar ist)

Verfahren (Google-Dokumentation manage-downloads / manage-uploads):
  Download: files.get?alt=media in Range-Blöcken, Teildatei *.teil wird fortgesetzt; Abschluss nur bei gleicher
            Bytezahl und gleichem SHA-256 (bzw. MD5) wie in den Drive-Metadaten. Google-eigene Formate werden abgelehnt.
  Upload:   uploadType=resumable, Blöcke als Vielfache von 256 KiB, Content-Range; Fortsetzung über Statusabfrage
            (bytes */GRÖSSE → 308 + Range). Abgelaufene Sitzung (404/410) → neue Sitzung von vorn.
            Kein Überschreiben: existiert im Zielordner schon eine Datei gleichen Namens, wird abgebrochen.
            Nach Abschluss Vergleich von Größe und SHA-256/MD5 aus Drive mit der lokalen Datei.
  Fehler:   401 → Zugriffstoken einmal erneuern; 403 ohne Ratenlimit / 404 → klare Meldung ohne Wiederholung;
            429, 5xx, Verbindungsabbruch → Wiederholung mit exponentieller Wartezeit.

Anmeldung (keine Zugangsdaten in Git, Chat oder Protokollen):
  DRIVE_AUTH=proxy                           empfohlen (Nachprüfung 1.4): Kurzzeit-Token als Netzwerk-Secret der Umgebung für
                                             www.googleapis.com; der Proxy setzt den Authorization-Kopf ein, die Sitzung
                                             sieht das Token nie. Keine Erneuerung möglich – nach Ablauf neues Token hinterlegen.
  DRIVE_ACCESS_TOKEN                         kurzlebiges OAuth-Zugriffstoken, oder
  DRIVE_OAUTH_CLIENT_ID, DRIVE_OAUTH_CLIENT_SECRET, DRIVE_OAUTH_REFRESH_TOKEN   (Erneuerung über oauth2.googleapis.com)
  Erforderliche Bereiche: drive.readonly (Altbestand nur lesen) und drive.file (nur selbst angelegte Dateien schreiben).
Zustandsdateien für Fortsetzungen liegen unter ~/.cache/unterrichtswerkstatt/drive (Rechte 600), nie im Repository.
Ausgaben enthalten keine Token und keine Upload-Sitzungs-URLs.
"""
import argparse, hashlib, json, os, sys, time
from pathlib import Path
import requests

API = os.environ.get('DRIVE_API_BASE', 'https://www.googleapis.com').rstrip('/')
TOKEN_URL = os.environ.get('DRIVE_TOKEN_URL', 'https://oauth2.googleapis.com/token')
STATUS_DIR = Path(os.environ.get('DRIVE_STATUS_DIR', Path.home() / '.cache' / 'unterrichtswerkstatt' / 'drive'))
EINHEIT = 256 * 1024
FELDER = 'id,name,mimeType,size,md5Checksum,sha256Checksum,parents,trashed'


class DriveFehler(Exception):
    """Abbruch mit verständlicher Meldung (ohne Token/Sitzungs-URL)."""


class Abbruch(Exception):
    """Gezielte Unterbrechung im Abnahmetest."""


def log(msg):
    print(msg, file=sys.stderr, flush=True)


class Anmeldung:
    def __init__(self, session):
        self.s = session
        self.proxy = os.environ.get('DRIVE_AUTH') == 'proxy'
        if self.proxy:
            self.token, self.rt = 'platzhalter-proxy-ersetzt', None
            return
        self.token = os.environ.get('DRIVE_ACCESS_TOKEN')
        self.cid = os.environ.get('DRIVE_OAUTH_CLIENT_ID')
        self.csec = os.environ.get('DRIVE_OAUTH_CLIENT_SECRET')
        self.rt = os.environ.get('DRIVE_OAUTH_REFRESH_TOKEN')
        if not self.token and not (self.cid and self.csec and self.rt):
            raise DriveFehler('Keine Anmeldung: DRIVE_ACCESS_TOKEN oder DRIVE_OAUTH_CLIENT_ID/_SECRET/_REFRESH_TOKEN fehlen '
                              '(Einrichtung siehe docs/berichte/PHASE_1.4_ERGEBNIS.md).')
        if not self.token:
            self.erneuern()

    def erneuern(self):
        if self.proxy:
            raise DriveFehler('Kurzzeit-Token abgelaufen oder nicht hinterlegt (DRIVE_AUTH=proxy): neues Zugriffstoken als '
                              'Netzwerk-Secret für www.googleapis.com hinterlegen und erneut starten.')
        if not self.rt:
            raise DriveFehler('Zugriffstoken abgelaufen oder ungültig; kein Refresh-Token für eine Erneuerung vorhanden.')
        r = self.s.post(TOKEN_URL, data={'client_id': self.cid, 'client_secret': self.csec,
                                         'refresh_token': self.rt, 'grant_type': 'refresh_token'}, timeout=30)
        if r.status_code != 200:
            fehler = (r.json().get('error') if r.headers.get('content-type', '').startswith('application/json') else '') or ''
            raise DriveFehler('Token-Erneuerung abgelehnt (HTTP %d %s) – Refresh-Token widerrufen/abgelaufen?' % (r.status_code, fehler))
        self.token = r.json()['access_token']

    def kopf(self):
        return {'Authorization': 'Bearer ' + self.token}


class Drive:
    def __init__(self, versuche=6, wartezeit=1.0):
        self.s = requests.Session()
        self.a = Anmeldung(self.s)
        self.versuche, self.wartezeit = versuche, wartezeit

    # ---- HTTP mit Fehlerbehandlung -------------------------------------------------------------------
    def anfrage(self, methode, url, ok=(200,), erneuert=False, **kw):
        kopf = dict(kw.pop('headers', {}))
        for n in range(self.versuche):
            try:
                r = self.s.request(methode, url, headers={**kopf, **self.a.kopf()}, timeout=kw.pop('timeout', 120), **kw)
            except (requests.ConnectionError, requests.Timeout) as e:
                if n + 1 == self.versuche:
                    raise DriveFehler('Verbindung fehlgeschlagen: %s' % type(e).__name__)
                self.warten(n); continue
            if r.status_code in ok:
                return r
            if r.status_code == 401 and not erneuert:
                log('Hinweis: Zugriffstoken abgelaufen – Erneuerung.')
                self.a.erneuern(); erneuert = True; continue
            grund = grund_aus(r)
            if r.status_code == 429 or r.status_code >= 500 or (r.status_code == 403 and 'RateLimit' in grund):
                if n + 1 < self.versuche:
                    self.warten(n); continue
            raise DriveFehler(meldung(r.status_code, grund))
        raise DriveFehler('Wiederholungen erschöpft')

    def warten(self, n):
        time.sleep(min(self.wartezeit * (2 ** n), 32))

    # ---- Metadaten ---------------------------------------------------------------------------------------
    def meta(self, fid):
        return self.anfrage('GET', '%s/drive/v3/files/%s' % (API, fid),
                            params={'fields': FELDER, 'supportsAllDrives': 'true'}).json()

    def suche_name(self, parent, name):
        q = "name = '%s' and '%s' in parents and trashed = false" % (name.replace("\\", "\\\\").replace("'", "\\'"), parent)
        r = self.anfrage('GET', '%s/drive/v3/files' % API, params={
            'q': q, 'fields': 'files(id,name)', 'supportsAllDrives': 'true', 'includeItemsFromAllDrives': 'true'})
        return r.json().get('files', [])

    # ---- Download ----------------------------------------------------------------------------------------
    def download(self, fid, ziel, block=8 * 2 ** 20):
        m = self.meta(fid)
        if m.get('mimeType', '').startswith('application/vnd.google-apps'):
            raise DriveFehler('Google-eigenes Format (%s) – kein Original, Export nicht Teil dieses Werkzeugs.' % m['mimeType'])
        groesse = int(m['size'])
        ziel = Path(ziel); teil = ziel.with_name(ziel.name + '.teil')
        if ziel.exists():
            raise DriveFehler('Zieldatei existiert bereits – kein Überschreiben: %s' % ziel)
        start = teil.stat().st_size if teil.exists() else 0
        if start > groesse:
            teil.unlink(); start = 0
        if start:
            log('Fortsetzung ab Byte %d von %d' % (start, groesse))
        with open(teil, 'ab') as f:
            pos = start
            while pos < groesse:
                ende = min(pos + block, groesse) - 1
                r = self.anfrage('GET', '%s/drive/v3/files/%s' % (API, fid), ok=(200, 206), stream=True,
                                 params={'alt': 'media', 'supportsAllDrives': 'true'},
                                 headers={'Range': 'bytes=%d-%d' % (pos, ende)})
                if r.status_code == 200 and pos > 0:
                    raise DriveFehler('Server ignoriert Range – Fortsetzung nicht möglich.')
                try:
                    for stueck in r.iter_content(1 << 20):
                        f.write(stueck); pos += len(stueck)
                except (requests.ConnectionError, requests.exceptions.ChunkedEncodingError):
                    f.flush(); log('Verbindung unterbrochen bei Byte %d – setze fort.' % pos); continue
                f.flush()
                if r.status_code == 200:
                    break
        pruefung = vergleiche(teil, m)
        teil.rename(ziel)
        return {**pruefung, 'datei': str(ziel), 'name': m['name']}

    # ---- Upload (resumable) ----------------------------------------------------------------------------
    def upload(self, quelle, parent, name=None, mime=None, block=8 * 2 ** 20, abbruch_nach=None):
        quelle = Path(quelle); name = name or quelle.name
        mime = mime or 'application/octet-stream'
        groesse = quelle.stat().st_size
        block = max(EINHEIT, block // EINHEIT * EINHEIT)
        sha = sha256(quelle)
        STATUS_DIR.mkdir(parents=True, exist_ok=True); os.chmod(STATUS_DIR, 0o700)
        statusdatei = STATUS_DIR / ('upload_%s_%s.json' % (parent, sha[:16]))
        st = json.loads(statusdatei.read_text()) if statusdatei.exists() else None
        if st is None:
            if self.suche_name(parent, name):
                raise DriveFehler('Im Zielordner existiert bereits „%s“ – kein Überschreiben.' % name)
            st = {'uri': self.neue_sitzung(parent, name, mime, groesse), 'groesse': groesse, 'sha256': sha, 'name': name}
            schreibe_status(statusdatei, st)
        else:
            log('Fortsetzung einer vorhandenen Upload-Sitzung für „%s“.' % st['name'])
        gesendet = 0
        while True:
            pos = self.status(st, statusdatei, parent, mime)
            if isinstance(pos, dict):
                statusdatei.unlink(missing_ok=True)
                return {**vergleiche_meta(pos, groesse, sha), 'id': pos['id'], 'name': pos['name']}
            with open(quelle, 'rb') as f:
                while pos < groesse:
                    f.seek(pos); daten = f.read(block)
                    if abbruch_nach is not None and gesendet + len(daten) > abbruch_nach:
                        raise Abbruch('Gezielte Unterbrechung nach %d gesendeten Bytes (bestätigt: %d).' % (gesendet, pos))
                    ende = pos + len(daten) - 1
                    try:
                        r = self.s.put(st['uri'], data=daten, timeout=300, headers={
                            **self.a.kopf(), 'Content-Length': str(len(daten)),
                            'Content-Range': 'bytes %d-%d/%d' % (pos, ende, groesse)})
                    except (requests.ConnectionError, requests.Timeout):
                        log('Verbindung unterbrochen – Statusabfrage.'); break
                    gesendet += len(daten)
                    if r.status_code in (200, 201):
                        statusdatei.unlink(missing_ok=True)
                        m = self.meta(r.json()['id'])
                        return {**vergleiche_meta(m, groesse, sha), 'id': m['id'], 'name': m['name']}
                    if r.status_code == 308:
                        pos = bestaetigt(r); continue
                    if r.status_code in (404, 410):
                        log('Upload-Sitzung abgelaufen – neue Sitzung von vorn.')
                        st['uri'] = self.neue_sitzung(parent, st['name'], mime, groesse); schreibe_status(statusdatei, st)
                        pos = 0; continue
                    if r.status_code == 401:
                        self.a.erneuern(); break
                    if r.status_code == 429 or r.status_code >= 500:
                        self.warten(0); break
                    raise DriveFehler(meldung(r.status_code, grund_aus(r)))

    def neue_sitzung(self, parent, name, mime, groesse):
        r = self.anfrage('POST', '%s/upload/drive/v3/files' % API, params={
            'uploadType': 'resumable', 'supportsAllDrives': 'true', 'fields': FELDER},
            json={'name': name, 'parents': [parent], 'mimeType': mime},
            headers={'X-Upload-Content-Type': mime, 'X-Upload-Content-Length': str(groesse)})
        return r.headers['Location']

    def status(self, st, statusdatei, parent, mime):
        """Bestätigte Bytes der Sitzung oder Metadaten bei Abschluss."""
        for n in range(self.versuche):
            try:
                r = self.s.put(st['uri'], timeout=60, headers={
                    **self.a.kopf(), 'Content-Length': '0', 'Content-Range': 'bytes */%d' % st['groesse']})
            except (requests.ConnectionError, requests.Timeout):
                self.warten(n); continue
            if r.status_code == 308:
                return bestaetigt(r)
            if r.status_code in (200, 201):
                return self.meta(r.json()['id'])
            if r.status_code in (404, 410):
                log('Upload-Sitzung abgelaufen – neue Sitzung von vorn.')
                st['uri'] = self.neue_sitzung(parent, st['name'], mime, st['groesse']); schreibe_status(statusdatei, st)
                return 0
            if r.status_code == 401:
                self.a.erneuern(); continue
            if r.status_code == 429 or r.status_code >= 500:
                self.warten(n); continue
            raise DriveFehler(meldung(r.status_code, grund_aus(r)))
        raise DriveFehler('Statusabfrage der Upload-Sitzung fehlgeschlagen')


# ---- Hilfsfunktionen -----------------------------------------------------------------------------------
def bestaetigt(r):
    rg = r.headers.get('Range')
    return int(rg.rsplit('-', 1)[1]) + 1 if rg else 0


def schreibe_status(p, st):
    p.write_text(json.dumps(st)); os.chmod(p, 0o600)


def sha256(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def md5(p):
    h = hashlib.md5()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def vergleiche(p, m):
    groesse = Path(p).stat().st_size; sha = sha256(p)
    erg = {'bytes': groesse, 'sha256': sha, 'bytes_drive': int(m['size'])}
    if groesse != int(m['size']):
        raise DriveFehler('Bytezahl weicht ab: lokal %d, Drive %s' % (groesse, m['size']))
    if m.get('sha256Checksum'):
        erg['sha256_drive'] = m['sha256Checksum']
        if m['sha256Checksum'] != sha:
            raise DriveFehler('SHA-256 weicht von Drive ab')
    elif m.get('md5Checksum'):
        erg['md5_drive'] = m['md5Checksum']
        if m['md5Checksum'] != md5(p):
            raise DriveFehler('MD5 weicht von Drive ab')
    else:
        erg['hinweis'] = 'Drive lieferte keine Prüfsumme'
    return erg


def vergleiche_meta(m, groesse, sha):
    erg = {'bytes': groesse, 'sha256': sha, 'bytes_drive': int(m.get('size', -1))}
    if int(m.get('size', -1)) != groesse:
        raise DriveFehler('Bytezahl in Drive weicht ab: %s statt %d' % (m.get('size'), groesse))
    if m.get('sha256Checksum'):
        erg['sha256_drive'] = m['sha256Checksum']
        if m['sha256Checksum'] != sha:
            raise DriveFehler('SHA-256 in Drive weicht ab')
    return erg


def grund_aus(r):
    try:
        e = r.json().get('error', {})
        return ','.join(x.get('reason', '') for x in e.get('errors', [])) or str(e.get('status', ''))
    except ValueError:
        return ''


def meldung(code, grund):
    texte = {403: 'Keine Berechtigung (Bereich/Freigabe prüfen)', 404: 'Datei/Ordner nicht gefunden oder nicht freigegeben',
             400: 'Ungültige Anfrage', 401: 'Anmeldung ungültig'}
    return 'HTTP %d: %s%s' % (code, texte.get(code, 'Fehler'), (' [%s]' % grund) if grund else '')


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    sp = ap.add_subparsers(dest='cmd', required=True)
    sp.add_parser('anmeldung')
    p = sp.add_parser('meta'); p.add_argument('id')
    p = sp.add_parser('download'); p.add_argument('id'); p.add_argument('ziel'); p.add_argument('--block', type=int, default=8)
    p = sp.add_parser('upload'); p.add_argument('quelle'); p.add_argument('--parent', required=True)
    p.add_argument('--name'); p.add_argument('--mime'); p.add_argument('--block', type=int, default=8)
    p.add_argument('--abbruch-nach', type=int)
    a = ap.parse_args(argv)
    try:
        d = Drive()
        if a.cmd == 'anmeldung':
            r = d.anfrage('GET', '%s/drive/v3/about' % API, params={'fields': 'user(displayName)'})
            erg = {'anmeldung': 'nutzbar'}
        elif a.cmd == 'meta':
            erg = d.meta(a.id)
        elif a.cmd == 'download':
            erg = d.download(a.id, a.ziel, a.block * 2 ** 20)
        else:
            erg = d.upload(a.quelle, a.parent, a.name, a.mime, a.block * 2 ** 20, a.abbruch_nach)
    except Abbruch as e:
        log(str(e)); return 3
    except DriveFehler as e:
        log('FEHLER: ' + str(e)); return 2
    print(json.dumps(erg, ensure_ascii=False, indent=1))
    return 0


if __name__ == '__main__':
    sys.exit(main())
