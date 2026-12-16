"""drive_anmeldung_lokal.py – einmalige OAuth-Anmeldung für tools/drive_api.py (auf Daniels eigenem Rechner ausführen).

Aufruf:  python3 drive_anmeldung_lokal.py client_secret_XXXX.json
Voraussetzung: Python 3.9+, Browser auf demselben Rechner. Nur Standardbibliothek.

Ablauf: OAuth 2.0 für Desktop-Apps (Loopback-Weiterleitung 127.0.0.1, PKCE S256). Angefordert werden nur
  https://www.googleapis.com/auth/drive.readonly  (Altbestand lesen)
  https://www.googleapis.com/auth/drive.file      (nur selbst angelegte Dateien schreiben)
Das Skript zeigt Client-ID, Client-Secret und Refresh-Token NUR im eigenen Terminal an. Diese Werte niemals in Chat,
Git oder Dokumente kopieren, sondern ausschließlich in die Umgebungseinstellungen eintragen (siehe PHASE_1.4_ERGEBNIS.md).
"""
import base64, hashlib, http.server, json, secrets, sys, threading, urllib.parse, urllib.request, webbrowser

AUTH = 'https://accounts.google.com/o/oauth2/v2/auth'
TOKEN = 'https://oauth2.googleapis.com/token'
SCOPES = 'https://www.googleapis.com/auth/drive.readonly https://www.googleapis.com/auth/drive.file'


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    c = json.load(open(sys.argv[1]))
    c = c.get('installed') or c.get('web') or c
    cid, csec = c['client_id'], c['client_secret']
    verifier = secrets.token_urlsafe(64)
    challenge = base64.urlsafe_b64encode(hashlib.sha256(verifier.encode()).digest()).rstrip(b'=').decode()
    state = secrets.token_urlsafe(16)
    ergebnis = {}

    class H(http.server.BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def do_GET(self):
            q = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
            ergebnis.update({k: v[0] for k, v in q.items()})
            self.send_response(200); self.send_header('Content-Type', 'text/plain; charset=utf-8'); self.end_headers()
            self.wfile.write('Anmeldung empfangen. Dieses Fenster kann geschlossen werden.'.encode())
            threading.Thread(target=srv.shutdown).start()

    srv = http.server.HTTPServer(('127.0.0.1', 0), H)
    redirect = 'http://127.0.0.1:%d' % srv.server_address[1]
    url = AUTH + '?' + urllib.parse.urlencode({
        'client_id': cid, 'redirect_uri': redirect, 'response_type': 'code', 'scope': SCOPES, 'state': state,
        'access_type': 'offline', 'prompt': 'consent', 'code_challenge': challenge, 'code_challenge_method': 'S256'})
    print('Browser öffnet die Google-Anmeldung. Falls nicht, diese Adresse öffnen:\n' + url + '\n')
    webbrowser.open(url)
    srv.serve_forever()
    if ergebnis.get('state') != state or 'code' not in ergebnis:
        sys.exit('Anmeldung abgebrochen oder ungültig: %s' % ergebnis.get('error', 'kein Code'))
    daten = urllib.parse.urlencode({'code': ergebnis['code'], 'client_id': cid, 'client_secret': csec,
                                    'redirect_uri': redirect, 'grant_type': 'authorization_code',
                                    'code_verifier': verifier}).encode()
    tok = json.load(urllib.request.urlopen(TOKEN, daten))
    if 'refresh_token' not in tok:
        sys.exit('Kein Refresh-Token erhalten. Zugriff unter myaccount.google.com/permissions entfernen und erneut ausführen.')
    print('Erteilte Bereiche:', tok.get('scope'))
    print('\nIn die Umgebungsvariablen der Cloud-Umgebung eintragen (nicht in Chat/Git):')
    print('DRIVE_OAUTH_CLIENT_ID=' + cid)
    print('DRIVE_OAUTH_CLIENT_SECRET=' + csec)
    print('DRIVE_OAUTH_REFRESH_TOKEN=' + tok['refresh_token'])


if __name__ == '__main__':
    main()
