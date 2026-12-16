"""pruefe_quellenfeld.py – rendert Folie 1 (LibreOffice) und meldet Platzmangel im Quellenfeld.

Aufruf: python3 pruefe_quellenfeld.py Unterricht.pptx
Geometrie aus der verbindlichen Titelfolie (ENTSCHEIDUNG-003/-004): Quellenfeld x=2314089, y=3394915,
cx=4629551, cy=703384 EMU; Leitung y=4708739 EMU; Lkw-Bild links x=8372403 EMU.
Befunde: mehr als 3 Titelzeilen/Absätze (ENTSCHEIDUNG-005), Überlauf unter/rechts des Feldes,
Überdeckung der Leitungsangabe, Hineinragen ins Lkw-Bild.
Es werden keine Quellen entfernt und keine Schrift verkleinert. Exit 0 = passt, 1 = Platzmangel, 2 = nicht messbar.
Hinweis: Messung mit den installierten Schriften (tools/schriften_bereitstellen.sh), BundesSans betrifft das Feld nicht.
"""
import re, subprocess, sys, tempfile, zipfile
from lxml import etree
from pathlib import Path

E = 12700.0
FX0, FY0, FX1, FY1 = 2314089 / E, 3394915 / E, (2314089 + 4629551) / E, (3394915 + 703384) / E
LKW_X = 8372403 / E


def measure(pdf):
    html = subprocess.run(['pdftotext', '-f', '1', '-l', '1', '-bbox', str(pdf), '-'], capture_output=True, text=True).stdout
    words = [(float(a), float(b), float(c), float(d), w) for a, b, c, d, w in
             re.findall(r'xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]*)<', html)]
    q = [w for w in words if w[4].startswith('Quellen')]
    l = [w for w in words if w[4].startswith('Leitung')]
    if not q or not l:
        return None
    qy, ly = q[0][1], l[0][1]
    qw = [w for w in words if w[1] >= qy - 1 and FX0 - 2 <= w[0] < LKW_X + 400 and abs(w[1] - ly) >= 2 and w[1] < FY1 + 80]
    ymax, xmax = max(w[3] for w in qw), max(w[2] for w in qw)
    return dict(zeilen=len({round(w[1]) for w in qw}), unterkante=round(ymax, 1), rechts=round(xmax, 1),
                feld_unten=round(FY1, 1), feld_rechts=round(FX1, 1), leitung_oben=round(ly, 1), lkw_links=round(LKW_X, 1))


MAX_ZEILEN = 3
NS = {'a': 'http://schemas.openxmlformats.org/drawingml/2006/main',
      'p': 'http://schemas.openxmlformats.org/presentationml/2006/main'}


def source_paragraphs(pptx):
    """Absätze mit Text im Quellenfeld (Folie 1, Textfeld an Position x=2314089, y=3394915)."""
    with zipfile.ZipFile(pptx) as z:
        root = etree.fromstring(z.read('ppt/slides/slide1.xml'))
    for sp in root.iter('{%s}sp' % NS['p']):
        off = sp.find('p:spPr/a:xfrm/a:off', NS)
        if off is not None and off.get('x') == '2314089' and off.get('y') == '3394915':
            return [''.join(t.text or '' for t in p.iter('{%s}t' % NS['a'])).strip()
                    for p in sp.iter('{%s}p' % NS['a'])
                    if ''.join(t.text or '' for t in p.iter('{%s}t' % NS['a'])).strip()]
    return None


def findings(m):
    f = []
    if m.get('absaetze') is None:
        f.append('Quellenfeld an Originalposition nicht gefunden')
    elif m['absaetze'] > MAX_ZEILEN:
        f.append('%d Titelquellen-Absätze – höchstens %d zulässig' % (m['absaetze'], MAX_ZEILEN))
    if m['zeilen'] > MAX_ZEILEN:
        f.append('%d gerenderte Titelzeilen – höchstens %d zulässig' % (m['zeilen'], MAX_ZEILEN))
    if m['unterkante'] > m['feld_unten'] + 0.5:
        f.append('Quellen laufen %.1f pt unter das Quellenfeld hinaus' % (m['unterkante'] - m['feld_unten']))
    if m['unterkante'] > m['leitung_oben']:
        f.append('Quellen überdecken die Leitungsangabe (%.1f pt)' % (m['unterkante'] - m['leitung_oben']))
    if m['rechts'] > m['feld_rechts'] + 0.5:
        f.append('Quellenzeile %.1f pt breiter als das Feld' % (m['rechts'] - m['feld_rechts']))
    if m['rechts'] > m['lkw_links']:
        f.append('Quellenzeile ragt %.1f pt in das Lkw-Bild' % (m['rechts'] - m['lkw_links']))
    return f


def main():
    src = Path(sys.argv[1])
    with tempfile.TemporaryDirectory() as td:
        subprocess.run(['soffice', '--headless', '--convert-to', 'pdf', '--outdir', td, str(src)], capture_output=True, timeout=300)
        pdf = Path(td) / (src.stem + '.pdf')
        m = measure(pdf) if pdf.exists() else None
    if m is not None:
        paras = source_paragraphs(src)
        m['absaetze'] = len(paras) if paras is not None else None
    if m is None:
        print('Quellenfeld nicht messbar (Rendern fehlgeschlagen oder Text „Quellen“/„Leitung“ fehlt).'); sys.exit(2)
    f = findings(m)
    print(('PLATZMANGEL: ' + '; '.join(f)) if f else 'Quellenfeld passt.', m)
    sys.exit(1 if f else 0)


if __name__ == '__main__':
    main()
