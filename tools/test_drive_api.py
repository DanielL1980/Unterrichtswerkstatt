"""test_drive_api.py – simulierte Tests für tools/drive_api.py gegen einen lokalen Drive-Nachbau (kein Netz, keine Anmeldung).

Aufruf: python3 tools/test_drive_api.py [-v]
Der Nachbau bildet nur das dokumentierte Verhalten nach (alt=media + Range, uploadType=resumable mit 308/Range,
Statusabfrage bytes */N, 401/404/410/503). Er ersetzt keinen Live-Test gegen Google.
"""
import hashlib, io, json, os, re, sys, tempfile, threading, unittest, contextlib
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse, parse_qs

sys.path.insert(0, str(Path(__file__).resolve().parent))
import drive_api  # noqa: E402

MIB = 2 ** 20


class Nachbau:
    def __init__(self):
        self.dateien = {}       # id -> {name, parent, mime, daten}
        self.sitzungen = {}     # n -> {name, parent, mime, groesse, daten}
        self.fehler = []        # Liste geplanter Störungen: (art, bedingung)
        self.zaehler = {'put_bytes': 0, 'token': 0, 'media': 0, 'sitzungen': 0}
        self.gueltig = {'gueltig'}
        self.n = 0

    def stoerung(self, art):
        if art in self.fehler:
            self.fehler.remove(art); return True
        return False


def handler_fuer(nb):
    class H(BaseHTTPRequestHandler):
        protocol_version = 'HTTP/1.1'

        def log_message(self, *a):
            pass

        def antwort(self, code, obj=None, kopf=None, roh=None):
            body = roh if roh is not None else (json.dumps(obj).encode() if obj is not None else b'')
            self.send_response(code)
            for k, v in (kopf or {}).items():
                self.send_header(k, v)
            if obj is not None:
                self.send_header('Content-Type', 'application/json')
            self.send_header('Content-Length', str(len(body)))
            self.end_headers(); self.wfile.write(body)

        def fehler(self, code, reason):
            self.antwort(code, {'error': {'code': code, 'errors': [{'reason': reason}]}})

        def koerper(self):
            n = int(self.headers.get('Content-Length') or 0)
            return self.rfile.read(n) if n else b''

        def angemeldet(self):
            tok = (self.headers.get('Authorization') or '').replace('Bearer ', '')
            if tok not in nb.gueltig:
                self.fehler(401, 'authError'); return False
            return True

        def do_POST(self):
            u = urlparse(self.path); q = parse_qs(u.query)
            if u.path == '/token':
                d = parse_qs(self.koerper().decode())
                if d.get('refresh_token') != ['rt-gueltig']:
                    return self.antwort(400, {'error': 'invalid_grant'})
                nb.zaehler['token'] += 1; neu = 'gueltig'; nb.gueltig.add(neu)
                return self.antwort(200, {'access_token': neu, 'expires_in': 3599})
            body = self.koerper()
            if not self.angemeldet():
                return
            if u.path == '/upload/drive/v3/files' and q.get('uploadType') == ['resumable']:
                meta = json.loads(body); nb.n += 1; nb.zaehler['sitzungen'] += 1
                nb.sitzungen[nb.n] = {'name': meta['name'], 'parent': meta['parents'][0], 'mime': meta.get('mimeType'),
                                      'groesse': int(self.headers['X-Upload-Content-Length']), 'daten': bytearray()}
                return self.antwort(200, {}, {'Location': 'http://%s:%d/upload/sitzung/%d?upload_id=GEHEIM%d' % (
                    *self.server.server_address, nb.n, nb.n)})
            self.fehler(404, 'notFound')

        def do_PUT(self):
            u = urlparse(self.path); body = self.koerper()
            m = re.fullmatch(r'/upload/sitzung/(\d+)', u.path)
            if not m:
                return self.fehler(404, 'notFound')
            if not self.angemeldet():
                return
            s = nb.sitzungen.get(int(m.group(1)))
            if s is None or (s['daten'] and nb.stoerung('sitzung_abgelaufen')):
                nb.sitzungen.pop(int(m.group(1)), None)
                return self.fehler(404, 'notFound')
            if body and nb.stoerung('put_503'):
                return self.fehler(503, 'backendError')
            cr = self.headers['Content-Range']
            if cr.startswith('bytes */'):
                return self.fertig_oder_308(s)
            a, b, ges = map(int, re.fullmatch(r'bytes (\d+)-(\d+)/(\d+)', cr).groups())
            if a != len(s['daten']):
                return self.fehler(400, 'badContentRange')
            nb.zaehler['put_bytes'] += len(body)
            if nb.stoerung('teilannahme'):
                body = body[: len(body) // 2 // drive_api.EINHEIT * drive_api.EINHEIT]
            s['daten'] += body
            return self.fertig_oder_308(s)

        def fertig_oder_308(self, s):
            if len(s['daten']) == s['groesse']:
                fid = 'f%d' % (len(nb.dateien) + 1)
                nb.dateien[fid] = {'name': s['name'], 'parent': s['parent'], 'mime': s['mime'], 'daten': bytes(s['daten'])}
                return self.antwort(200, self.meta(fid))
            kopf = {'Range': 'bytes=0-%d' % (len(s['daten']) - 1)} if s['daten'] else {}
            return self.antwort(308, None, kopf)

        def meta(self, fid):
            d = nb.dateien[fid]
            return {'id': fid, 'name': d['name'], 'mimeType': d['mime'], 'size': str(len(d['daten'])),
                    'md5Checksum': hashlib.md5(d['daten']).hexdigest(),
                    'sha256Checksum': hashlib.sha256(d['daten']).hexdigest(), 'parents': [d['parent']]}

        def do_GET(self):
            u = urlparse(self.path); q = parse_qs(u.query)
            if not self.angemeldet():
                return
            if u.path == '/drive/v3/about':
                return self.antwort(200, {'user': {'displayName': 'Test'}})
            if u.path == '/drive/v3/files':
                nm = re.search(r"name = '((?:[^'\\]|\\.)*)' and '([^']+)' in parents", q['q'][0])
                name, parent = nm.group(1).replace("\\'", "'"), nm.group(2)
                treffer = [{'id': k, 'name': v['name']} for k, v in nb.dateien.items() if v['name'] == name and v['parent'] == parent]
                return self.antwort(200, {'files': treffer})
            m = re.fullmatch(r'/drive/v3/files/([^/]+)', u.path)
            if not m or m.group(1) not in nb.dateien:
                return self.fehler(404, 'notFound')
            fid = m.group(1)
            if fid == 'gesperrt':
                return self.fehler(403, 'insufficientFilePermissions')
            if q.get('alt') != ['media']:
                return self.antwort(200, self.meta(fid))
            if nb.stoerung('get_503'):
                return self.fehler(503, 'backendError')
            daten = nb.dateien[fid]['daten']; nb.zaehler['media'] += 1
            rg = self.headers.get('Range')
            a, b = 0, len(daten) - 1
            if rg:
                a, b = map(int, re.fullmatch(r'bytes=(\d+)-(\d+)', rg).groups()); b = min(b, len(daten) - 1)
            teil = daten[a:b + 1]
            self.send_response(206 if rg else 200)
            self.send_header('Content-Length', str(len(teil)))
            self.send_header('Content-Range', 'bytes %d-%d/%d' % (a, b, len(daten)))
            self.end_headers()
            if nb.stoerung('get_abbruch'):
                self.wfile.write(teil[: len(teil) // 3]); self.wfile.flush()
                self.close_connection = True
                import socket
                self.connection.shutdown(socket.SHUT_RDWR)
                return
            self.wfile.write(teil)
    return H


def testdaten(n):
    """Deterministische, unkritische Testbytes (kein Inhalt)."""
    out = bytearray(); z = b'Unterrichtswerkstatt-Testdatei-Phase-1.4-'
    i = 0
    while len(out) < n:
        out += hashlib.sha256(z + str(i).encode()).digest() * 128; i += 1
    return bytes(out[:n])


class DriveTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.nb = Nachbau()
        cls.srv = ThreadingHTTPServer(('127.0.0.1', 0), handler_fuer(cls.nb))
        threading.Thread(target=cls.srv.serve_forever, daemon=True).start()
        base = 'http://127.0.0.1:%d' % cls.srv.server_address[1]
        drive_api.API, drive_api.TOKEN_URL = base, base + '/token'
        cls.tmp = Path(tempfile.mkdtemp()); drive_api.STATUS_DIR = cls.tmp / 'status'
        cls.daten = testdaten(25 * MIB)
        cls.quelle = cls.tmp / 'testdatei_25MiB.bin'; cls.quelle.write_bytes(cls.daten)
        cls.sha = hashlib.sha256(cls.daten).hexdigest()
        os.environ.pop('DRIVE_ACCESS_TOKEN', None)
        os.environ.update({'DRIVE_OAUTH_CLIENT_ID': 'cid', 'DRIVE_OAUTH_CLIENT_SECRET': 'csec',
                           'DRIVE_OAUTH_REFRESH_TOKEN': 'rt-gueltig'})
        for k in ('HTTPS_PROXY', 'HTTP_PROXY', 'https_proxy', 'http_proxy'):
            os.environ.pop(k, None)
        os.environ['NO_PROXY'] = '127.0.0.1'

    @classmethod
    def tearDownClass(cls):
        cls.srv.shutdown()

    def setUp(self):
        self.nb.fehler.clear()

    def drive(self):
        return drive_api.Drive(wartezeit=0.01)

    def lege_an(self, fid, daten, mime='application/octet-stream', name='x'):
        self.nb.dateien[fid] = {'name': name, 'parent': 'p0', 'mime': mime, 'daten': daten}

    # ---------------- Download ----------------
    def test_01_download_25mib_mit_stoerungen(self):
        self.lege_an('gross', self.daten)
        self.nb.fehler += ['get_abbruch', 'get_503']
        self.nb.gueltig.discard('gueltig')          # abgelaufenes Token erzwingt Erneuerung
        os.environ['DRIVE_ACCESS_TOKEN'] = 'abgelaufen'
        try:
            d = self.drive()
            erg = d.download('gross', self.tmp / 'dl1.bin', block=4 * MIB)
        finally:
            os.environ.pop('DRIVE_ACCESS_TOKEN')
        self.assertEqual(erg['bytes'], 25 * MIB); self.assertEqual(erg['sha256'], self.sha)
        self.assertEqual(erg['sha256_drive'], self.sha)
        self.assertNotIn('get_abbruch', self.nb.fehler); self.assertNotIn('get_503', self.nb.fehler)

    def test_02_download_fortsetzung_teildatei(self):
        self.lege_an('gross2', self.daten)
        ziel = self.tmp / 'dl2.bin'; (self.tmp / 'dl2.bin.teil').write_bytes(self.daten[: 7 * MIB + 123])
        vorher = self.nb.zaehler['media']
        erg = self.drive().download('gross2', ziel, block=8 * MIB)
        self.assertEqual(erg['sha256'], self.sha)
        self.assertEqual(self.nb.zaehler['media'] - vorher, 3)   # 18 MiB Rest in 8-MiB-Blöcken
        self.assertFalse((self.tmp / 'dl2.bin.teil').exists())

    def test_03_download_kein_ueberschreiben_kein_google_format(self):
        self.lege_an('doc', b'x', mime='application/vnd.google-apps.document')
        with self.assertRaisesRegex(drive_api.DriveFehler, 'Google-eigenes'):
            self.drive().download('doc', self.tmp / 'doc.bin')
        self.lege_an('klein', b'abc'); vorhanden = self.tmp / 'vorhanden.bin'; vorhanden.write_bytes(b'alt')
        with self.assertRaisesRegex(drive_api.DriveFehler, 'kein Überschreiben'):
            self.drive().download('klein', vorhanden)
        self.assertEqual(vorhanden.read_bytes(), b'alt')

    def test_04_download_pruefsummenfehler(self):
        self.lege_an('kaputt', b'0123456789')
        d = self.drive(); m = d.meta
        d.meta = lambda fid: {**m(fid), 'sha256Checksum': '0' * 64}
        with self.assertRaisesRegex(drive_api.DriveFehler, 'SHA-256'):
            d.download('kaputt', self.tmp / 'kaputt.bin')
        self.assertFalse((self.tmp / 'kaputt.bin').exists())

    # ---------------- Upload ----------------
    def test_05_upload_25mib_unterbrechen_fortsetzen_zuruecklesen(self):
        vorher = self.nb.zaehler['put_bytes']
        with self.assertRaises(drive_api.Abbruch):
            self.drive().upload(self.quelle, 'ordner09', mime='application/octet-stream', block=4 * MIB, abbruch_nach=10 * MIB)
        self.assertEqual(len(list(drive_api.STATUS_DIR.glob('upload_*.json'))), 1)
        sitzung = max(self.nb.sitzungen); self.assertEqual(len(self.nb.sitzungen[sitzung]['daten']), 8 * MIB)
        self.nb.fehler += ['put_503', 'teilannahme']
        erg = self.drive().upload(self.quelle, 'ordner09', block=4 * MIB)
        self.assertEqual((erg['bytes'], erg['sha256'], erg['sha256_drive']), (25 * MIB, self.sha, self.sha))
        gesendet = self.nb.zaehler['put_bytes'] - vorher
        self.assertLess(gesendet, 25 * MIB + 6 * MIB, 'Fortsetzung darf nicht von vorn beginnen')
        self.assertEqual(list(drive_api.STATUS_DIR.glob('upload_*.json')), [])
        rueck = self.drive().download(erg['id'], self.tmp / 'rueck.bin', block=8 * MIB)
        self.assertEqual(rueck['sha256'], self.sha)

    def test_06_upload_kein_ueberschreiben(self):
        self.nb.dateien['vorh'] = {'name': 'vorhanden.pptx', 'parent': 'ordner09', 'mime': 'x', 'daten': b'alt'}
        q = self.tmp / 'vorhanden.pptx'; q.write_bytes(b'neu')
        with self.assertRaisesRegex(drive_api.DriveFehler, 'kein Überschreiben'):
            self.drive().upload(q, 'ordner09')
        self.assertEqual(self.nb.dateien['vorh']['daten'], b'alt')

    def test_07_upload_sitzung_abgelaufen(self):
        q = self.tmp / 'ablauf.bin'; q.write_bytes(self.daten[: 3 * MIB])
        self.nb.fehler.append('sitzung_abgelaufen')
        vorher = self.nb.zaehler['sitzungen']
        erg = self.drive().upload(q, 'ordner09', block=1 * MIB)
        self.assertEqual(erg['sha256'], hashlib.sha256(self.daten[: 3 * MIB]).hexdigest())
        self.assertEqual(self.nb.zaehler['sitzungen'] - vorher, 2)

    def test_08_rechte_und_anmeldefehler(self):
        self.lege_an('gesperrt', b'x')
        with self.assertRaisesRegex(drive_api.DriveFehler, '403'):
            self.drive().meta('gesperrt')
        with self.assertRaisesRegex(drive_api.DriveFehler, '404'):
            self.drive().meta('gibtsnicht')
        alt = os.environ['DRIVE_OAUTH_REFRESH_TOKEN']; os.environ['DRIVE_OAUTH_REFRESH_TOKEN'] = 'widerrufen'
        try:
            with self.assertRaisesRegex(drive_api.DriveFehler, 'Token-Erneuerung abgelehnt'):
                self.drive()
        finally:
            os.environ['DRIVE_OAUTH_REFRESH_TOKEN'] = alt
        gesichert = {k: os.environ.pop(k) for k in ('DRIVE_OAUTH_CLIENT_ID', 'DRIVE_OAUTH_CLIENT_SECRET', 'DRIVE_OAUTH_REFRESH_TOKEN')}
        try:
            with self.assertRaisesRegex(drive_api.DriveFehler, 'Keine Anmeldung'):
                self.drive()
        finally:
            os.environ.update(gesichert)

    def test_09_keine_geheimnisse_in_ausgaben(self):
        q = self.tmp / 'log.bin'; q.write_bytes(self.daten[: 2 * MIB])
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            rc1 = drive_api.main(['upload', str(q), '--parent', 'ordner09', '--block', '1', '--abbruch-nach', str(MIB)])
            rc2 = drive_api.main(['upload', str(q), '--parent', 'ordner09', '--block', '1'])
        self.assertEqual((rc1, rc2), (3, 0))
        text = out.getvalue() + err.getvalue()
        for geheim in ('GEHEIM', 'upload_id', 'rt-gueltig', 'csec', 'Bearer', 'gueltig"'):
            self.assertNotIn(geheim, text)
        status = list(drive_api.STATUS_DIR.glob('*'))
        self.assertEqual(oct(drive_api.STATUS_DIR.stat().st_mode & 0o777), '0o700')
        self.assertEqual(status, [])

    def test_10_abnahmeskript_simuliert(self):
        import abnahme_drive_api as ab
        muster = testdaten(3 * MIB + 17)
        self.lege_an('musterB22', muster, mime='application/vnd.openxmlformats-officedocument.presentationml.presentation')
        w = self.tmp / 'abnahme'
        sys.argv = ['abnahme', str(w), '--ordner09', 'ordner09', '--muster', 'musterB22',
                    '--muster-sha', hashlib.sha256(muster).hexdigest()]
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            rc = ab.main()
        prot = json.loads((w / 'abnahme_phase14.json').read_text())
        self.assertEqual(rc, 0, prot)
        self.assertEqual([x['schritt'] for x in prot['schritte']], ['L0', 'L1', 'L2', 'L3', 'L4', 'L5'])


    def test_11_proxy_anmeldung(self):
        """DRIVE_AUTH=proxy: Platzhalter wird gesendet (im Nachbau als gültig behandelt), 401 → klare Meldung, kein Refresh."""
        os.environ['DRIVE_AUTH'] = 'proxy'
        try:
            self.nb.gueltig.add('platzhalter-proxy-ersetzt')
            self.lege_an('px', b'proxy-test')
            erg = self.drive().download('px', self.tmp / 'px.bin')
            self.assertEqual(erg['bytes'], 10)
            token_vorher = self.nb.zaehler['token']
            self.nb.gueltig.discard('platzhalter-proxy-ersetzt')
            with self.assertRaisesRegex(drive_api.DriveFehler, 'Kurzzeit-Token abgelaufen'):
                self.drive().meta('px')
            self.assertEqual(self.nb.zaehler['token'], token_vorher)
        finally:
            os.environ.pop('DRIVE_AUTH')


if __name__ == '__main__':
    unittest.main(verbosity=2 if '-v' in sys.argv else 1, argv=[sys.argv[0]])
