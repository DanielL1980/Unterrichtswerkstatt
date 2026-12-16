"""pruefe_quellenverzeichnis.py – Titelquellen und Schluss-Quellenverzeichnis (ENTSCHEIDUNG-005).

Aufruf: python3 pruefe_quellenverzeichnis.py Unterricht.pptx quellen.json

quellen.json (je Unterricht, vom Ersteller gepflegt):
  {"hauptquellen": [{"kurz": "StVZO § 41", "voll": "Straßenverkehrs-Zulassungs-Ordnung (StVZO), § 41 …"}],
   "fachquellen":  [{"voll": "…"}]}
Prüft:
  1. Titel (Folie 1, Quellenfeld): höchstens 3 Einträge, jeder Eintrag ist eine Hauptquelle (Kurz- oder Vollbeleg);
     keine Auffüllung mit Fachquellen oder unbekannten Angaben.
  2. Die Präsentation endet mit Folie(n), deren Überschrift mit „Quellenverzeichnis“ beginnt.
  3. Das Verzeichnis enthält den Vollbeleg jeder Hauptquelle und jeder Fachquelle.
  4. Jede „Quelle:“/„Quellen:“-Angabe auf Inhaltsfolien ist in quellen.json belegt.
Exit 0 = vollständig, 1 = Befunde. Keine fachliche Prüfung der Quellen.
"""
import json, re, sys, zipfile
from lxml import etree

NS = {'a': 'http://schemas.openxmlformats.org/drawingml/2006/main',
      'p': 'http://schemas.openxmlformats.org/presentationml/2006/main',
      'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'}
MAX_TITEL = 3
FELD = ('2314089', '3394915')  # Quellenfeld der verbindlichen Titelfolie


def norm(s):
    s = s.replace('´', "'").replace('’', "'").replace('–', '-').replace('—', '-').replace(' ', ' ')
    return re.sub(r'\s+', ' ', s).strip().lower()


def strip_prefix(s):
    s = re.sub(r'^\s*quellen?\s*:', '', s, flags=re.I)
    return re.sub(r'^[\s\-–•]+', '', s).strip()


def slides(pptx):
    with zipfile.ZipFile(pptx) as z:
        pres = etree.fromstring(z.read('ppt/presentation.xml'))
        rels = {r.get('Id'): r.get('Target') for r in etree.fromstring(z.read('ppt/_rels/presentation.xml.rels'))}
        out = []
        for sid in pres.find('p:sldIdLst', NS):
            name = 'ppt/' + rels[sid.get('{%s}id' % NS['r'])].lstrip('/').replace('ppt/', '')
            out.append(etree.fromstring(z.read(name)))
        return out


def paragraphs(el):
    res = []
    for p in el.iter('{%s}p' % NS['a']):
        t = ''.join((t.text or '') for t in p.iter('{%s}t' % NS['a']))
        if t.strip():
            res.append(t.strip())
    return res


def check(pptx, manifest):
    err = []
    haupt = manifest.get('hauptquellen', [])
    fach = manifest.get('fachquellen', [])
    known_h = {}
    for h in haupt:
        for k in ('kurz', 'voll'):
            if h.get(k):
                known_h[norm(h[k])] = h['voll']
    known_f = {norm(f['voll']): f['voll'] for f in fach}
    for f in fach:
        if f.get('kurz'):
            known_f[norm(f['kurz'])] = f['voll']
    sl = slides(pptx)
    # 1. Titelquellen
    title = None
    for sp in sl[0].iter('{%s}sp' % NS['p']):
        off = sp.find('p:spPr/a:xfrm/a:off', NS)
        if off is not None and (off.get('x'), off.get('y')) == FELD:
            title = [strip_prefix(p) for p in paragraphs(sp)]
    if title is None:
        err.append('Titelfolie: Quellenfeld an Originalposition fehlt')
        title = []
    title = [t for t in title if t]
    if len(title) > MAX_TITEL:
        err.append('Titelfolie: %d Titelquellen – höchstens %d (vierte Zeile: „%s“)' % (len(title), MAX_TITEL, title[MAX_TITEL]))
    for t in title:
        n = norm(t)
        if n in known_h:
            continue
        if n in known_f:
            err.append('Titelfolie: „%s“ ist eine Fachquelle – keine Auffüllung des Titels' % t)
        else:
            err.append('Titelfolie: „%s“ ist keine Hauptquelle aus quellen.json' % t)
    # 2. Schlussverzeichnis am Ende
    heads = []
    for i, s in enumerate(sl):
        ps = paragraphs(s)
        heads.append(bool(ps) and norm(ps[0]).startswith('quellenverzeichnis'))
    end = len(sl)
    while end > 0 and heads[end - 1]:
        end -= 1
    verz_slides = list(range(end + 1, len(sl) + 1))
    if not verz_slides or end == 0:
        err.append('Kein Quellenverzeichnis als Schlussfolie(n)')
    stray = [i + 1 for i, h in enumerate(heads[:end]) if h]
    if stray:
        err.append('Quellenverzeichnis-Folie(n) %s stehen nicht am Ende' % stray)
    entries = [norm(p) for i in verz_slides for p in paragraphs(sl[i - 1])[1:]]
    # 3. Vollständigkeit
    for h in haupt:
        if not any(norm(h['voll']) in e for e in entries):
            err.append('Quellenverzeichnis: Titelgrundlage fehlt – „%s“' % h['voll'])
    for f in fach:
        if not any(norm(f['voll']) in e for e in entries):
            err.append('Quellenverzeichnis: Fachquelle fehlt – „%s“' % f['voll'])
    # 4. Quellenangaben auf Inhaltsfolien
    for i in range(2, end + 1):
        for p in paragraphs(sl[i - 1]):
            if re.match(r'^\s*quellen?\s*:', p, re.I):
                for part in re.split(r';', strip_prefix(p)):
                    part = part.strip()
                    if part and norm(part) not in known_h and norm(part) not in known_f:
                        err.append('Folie %d: Quellenangabe „%s“ nicht in quellen.json belegt' % (i, part))
    info = {'titelquellen': title, 'verzeichnis_folien': verz_slides, 'verzeichnis_eintraege': len(entries)}
    return err, info


def main():
    pptx, man = sys.argv[1], json.load(open(sys.argv[2], encoding='utf-8'))
    err, info = check(pptx, man)
    if err:
        print('QUELLENBEFUND (%d):' % len(err))
        for e in err:
            print(' - ' + e)
    else:
        print('Titelquellen und Quellenverzeichnis vollständig.', info)
    sys.exit(1 if err else 0)


if __name__ == '__main__':
    main()
