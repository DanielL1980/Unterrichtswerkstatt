"""Phase 1.1 – Testfälle für pruefe_titelfolie.py (v1) und pruefe_titelfolie_v2.py, Quellenfeld-Varianten.

Aufruf: python3 tools/titelfolie_testfaelle_v2.py REFERENZ.pptx PRUEF_V1.py PRUEF_V2.py AUSGABE [REFERENZ.pdf]
Arbeitet nur an Kopien im Ausgabeordner (außerhalb des Repositorys verwenden). Kein Unterrichtsinhalt:
Testwerte sind als TEST gekennzeichnet. Ergebnis: AUSGABE/ergebnis.json, Renderings in AUSGABE/render/.
"""
import copy, hashlib, io, json, re, subprocess, sys, zipfile
from pathlib import Path
from lxml import etree

ref, v1, v2, out = map(Path, sys.argv[1:5])
ref_pdf = Path(sys.argv[5]) if len(sys.argv) > 5 else None
out.mkdir(parents=True, exist_ok=True)
NS = {'a': 'http://schemas.openxmlformats.org/drawingml/2006/main',
      'p': 'http://schemas.openxmlformats.org/presentationml/2006/main'}
SLIDE, LAYOUT1, MASTER = 'ppt/slides/slide1.xml', 'ppt/slideLayouts/slideLayout1.xml', 'ppt/slideMasters/slideMaster1.xml'
sha = lambda b: hashlib.sha256(b).hexdigest()


def build(name, edits=None, raw=None):
    """edits: {part: fn(root)}; raw: {part: fn(bytes)->bytes}. Alle anderen Teile byte-identisch."""
    edits, raw = edits or {}, raw or {}
    dst = out / (name + '.pptx')
    with zipfile.ZipFile(ref) as zi, zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED) as zo:
        for info in zi.infolist():
            data = zi.read(info.filename)
            if info.filename in edits:
                root = etree.fromstring(data); edits[info.filename](root)
                data = etree.tostring(root, xml_declaration=True, encoding='UTF-8', standalone=True)
            if info.filename in raw:
                data = raw[info.filename](data)
            zo.writestr(info, data)
    return dst


def shape(root, name):
    return next(e for e in root.iter('{%s}pic' % NS['p'], '{%s}sp' % NS['p'])
                if e.find('.//p:cNvPr', NS).get('name') == name)


def remove(name):
    def f(root):
        s = shape(root, name); s.getparent().remove(s)
    return f


def move(name, dx=0, dy=0):
    def f(root):
        off = shape(root, name).find('.//a:xfrm/a:off', NS)
        off.set('x', str(int(off.get('x')) + dx)); off.set('y', str(int(off.get('y')) + dy))
    return f


def set_paragraphs(root, name, texts):
    """Je Eintrag ein eigener Absatz. Absatz- und Laufformat aus der Referenz (gleicher Index, sonst letzter)."""
    body = shape(root, name).find('p:txBody', NS)
    paras = body.findall('a:p', NS)
    tmpl = [copy.deepcopy(p) for p in paras if p.findall('a:r', NS)]
    trailing = [p for p in paras[len(tmpl):] if not p.findall('a:r', NS)]  # leere Schlussabsätze erhalten
    for p in paras:
        body.remove(p)
    for i, text in enumerate(texts):
        p = copy.deepcopy(tmpl[min(i, len(tmpl) - 1)])
        runs = p.findall('a:r', NS)
        runs[0].find('a:t', NS).text = text
        for r in runs[1:]:
            p.remove(r)
        body.append(p)
    for p in trailing:
        body.append(p)


def text_edit(fields):
    def f(root):
        for name, texts in fields.items():
            set_paragraphs(root, name, texts)
    return f


def run_attr(name, fn):
    def f(root):
        for rpr in shape(root, name).iter('{%s}rPr' % NS['a']):
            fn(rpr)
    return f


def font(rpr):
    rpr.find('a:latin', NS).set('typeface', 'Arial')


def size(rpr):
    rpr.set('sz', '2800')


def colour(rpr):
    c = rpr.find('a:solidFill/a:srgbClr', NS); c.set('val', 'FFFFFF')


def new_ids(root):
    for i, c in enumerate(root.iter('{%s}cNvPr' % NS['p'])):
        c.set('id', str(500 + i)); c.set('name', 'Neu %d' % i)


def flip_image(data):
    from PIL import Image
    im = Image.open(io.BytesIO(data)); b = io.BytesIO()
    im.transpose(Image.FLIP_LEFT_RIGHT).save(b, format='JPEG', quality=92); return b.getvalue()


def to_layout2(data):
    return data.replace(b'slideLayout1.xml', b'slideLayout2.xml')


ALLOWED = {
    'Text 0': ['TESTTHEMA'],
    'Text 3': ['TEST-Untertitel mit zwei Teilen · zweiter Teil'],
    'Text 1': ['Theoretischer Unterricht – TEST C/CE · 90 Minuten'],
    'Textfeld 8': ['Quellen: \t- TESTQUELLE A', '\t- TESTQUELLE B', '\t- TESTQUELLE C'],
    'Textfeld 9': ['Leitung: TESTLEITUNG'],
}
Q = {  # Quellenfeld: je Quelle ein Absatz
    'Q1_referenz_3': ['Quellen: \t- Beck´sche Textvorlage StVR', '\t- AusbProg KfGA: 01 30 02 / 01.3',
                      '\t- Degener Scan&Teach 360° --- red ---'],
    'Q2_kurz_1': ['Quellen: \t- TEST StVO'],
    'Q3_mittel_4': ['Quellen: \t- TEST StVO § 23', '\t- TEST FeV Anlage 7', '\t- TEST StVZO § 41', '\t- TEST AusbProg 01.3'],
    'Q5_fuenf_kurz': ['Quellen: \t- TEST StVO § 23', '\t- TEST FeV Anlage 7', '\t- TEST StVZO § 41',
                      '\t- TEST AusbProg 01.3', '\t- TEST Hersteller'],
    'Q6_drei_lang': ['Quellen: \t- TEST Straßenverkehrs-Zulassungs-Ordnung (StVZO) § 41 Bremsen',
                     '\t- TEST AusbProg KfGA 01 30 02 / 01.3', '\t- TEST StVO § 23'],
    'Q4_lang_6': ['Quellen: \t- TEST Straßenverkehrs-Ordnung (StVO) § 23 Sonstige Pflichten',
                  '\t- TEST Straßenverkehrs-Zulassungs-Ordnung (StVZO) § 41 Bremsen',
                  '\t- TEST Fahrerlaubnis-Verordnung (FeV) Anlage 7 Prüfungsanforderungen',
                  '\t- TEST Fahrschüler-Ausbildungsordnung (FahrschAusbO) Anlage 2',
                  '\t- TEST Ausbildungsprogramm Kraftfahrgrundausbildung 01 30 02 / 01.3',
                  '\t- TEST Herstellerunterlage MAN Druckluftbremsanlage TGS/TGX'],
}

cases = [  # (Name, Datei, Erwartung v2: True = muss bestehen)
    ('F01_original', out / 'F01_original.pptx', True),
    ('F02_neuspeicherung_neue_ids', build('F02_neuspeicherung_neue_ids', {SLIDE: new_ids, MASTER: new_ids, LAYOUT1: new_ids}), True),
    ('F03_erlaubter_textwechsel', build('F03_erlaubter_textwechsel', {SLIDE: text_edit(ALLOWED)}), True),
    ('F04_masterwappen_fehlt', build('F04_masterwappen_fehlt', {MASTER: remove('Grafik 9')}), False),
    ('F05_lkw_fehlt', build('F05_lkw_fehlt', {SLIDE: remove('Image 0')}), False),
    ('F06_lkw_verschoben', build('F06_lkw_verschoben', {SLIDE: move('Image 0', dx=-300000)}), False),
    ('F07_layout_gewechselt', build('F07_layout_gewechselt', raw={'ppt/slides/_rels/slide1.xml.rels': to_layout2}), False),
    ('F08_layout_hintergrund_verschoben', build('F08_layout_hintergrund_verschoben', {LAYOUT1: move('Grafik 3', dy=200000)}), False),
    ('F09_lkw_bild_ausgetauscht', build('F09_lkw_bild_ausgetauscht', raw={'ppt/media/p002titel5.jpeg': flip_image}), False),
    ('F10_schriftart', build('F10_schriftart', {SLIDE: run_attr('Text 0', font)}), False),
    ('F11_schriftgroesse', build('F11_schriftgroesse', {SLIDE: run_attr('Text 0', size)}), False),
    ('F12_schriftfarbe', build('F12_schriftfarbe', {SLIDE: run_attr('Text 0', colour)}), False),
    ('F13_wappen_gross_fehlt', build('F13_wappen_gross_fehlt', {SLIDE: remove('Grafik 7')}), False),
]
(out / 'F01_original.pptx').write_bytes(ref.read_bytes())
for qn, texts in Q.items():
    cases.append((qn, build(qn, {SLIDE: text_edit({'Textfeld 8': texts})}), True))


def check(prog, f):
    r = subprocess.run([sys.executable, str(prog), str(f), str(ref)], capture_output=True, text=True)
    return r.returncode, (r.stdout + r.stderr).strip()


# Rendern (LibreOffice) und Quellenfeld vermessen
rd = out / 'render'; rd.mkdir(exist_ok=True)
subprocess.run(['soffice', '--headless', '--convert-to', 'pdf', '--outdir', str(rd)] + [str(c[1]) for c in cases],
               capture_output=True, timeout=600)
EMU_PT = 12700.0
BOX = dict(x0=2314089 / EMU_PT, y0=3394915 / EMU_PT, x1=(2314089 + 4629551) / EMU_PT, y1=(3394915 + 703384) / EMU_PT)
LEITUNG_Y = 4708739 / EMU_PT
LKW_X = 8372403 / EMU_PT


def measure(pdf):
    html = subprocess.run(['pdftotext', '-bbox', str(pdf), '-'], capture_output=True, text=True).stdout
    words = [(float(a), float(b), float(c), float(d), w) for a, b, c, d, w in
             re.findall(r'xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]*)<', html)]
    try:
        qy = next(w for w in words if w[4].startswith('Quellen'))[1]
        ly = next(w for w in words if w[4].startswith('Leitung'))[1]
    except StopIteration:
        return None
    # Wörter des Quellenfelds: ab der Zeile „Quellen“, links innerhalb des Feldes, nicht die Leitungszeile
    qwords = [w for w in words if w[1] >= qy - 1 and BOX['x0'] - 2 <= w[0] < LKW_X + 400
              and abs(w[1] - ly) >= 2 and w[1] < LEITUNG_Y + 60]
    ymax = max(w[3] for w in qwords); xmax = max(w[2] for w in qwords)
    return {'quellen_unterkante_pt': round(ymax, 1), 'quellen_rechts_pt': round(xmax, 1),
            'feld_unterkante_pt': round(BOX['y1'], 1), 'feld_rechts_pt': round(BOX['x1'], 1),
            'leitung_oberkante_pt': round(ly, 1), 'lkw_links_pt': round(LKW_X, 1),
            'ueberlauf_unten': ymax > BOX['y1'] + 0.5, 'ueberlauf_rechts': xmax > BOX['x1'] + 0.5,
            'ueberdeckt_leitung': ymax > ly, 'reicht_in_lkw': xmax > LKW_X, 'zeilen': len({round(w[1]) for w in qwords})}


res = {'referenz_sha256': sha(ref.read_bytes()), 'v1_sha256': sha(v1.read_bytes()), 'v2_sha256': sha(v2.read_bytes()), 'faelle': {}}
for name, f, expect in cases:
    c1, o1 = check(v1, f); c2, o2 = check(v2, f)
    if name.startswith(('Q', 'F01', 'F03')):
        qr = subprocess.run([sys.executable, str(Path(__file__).with_name('pruefe_quellenfeld.py')), str(f)],
                            capture_output=True, text=True)
        qf = (qr.returncode, qr.stdout.strip())
    else:
        qf = None
    entry = {'datei_sha256': sha(f.read_bytes()), 'erwartung_v2': 'besteht' if expect else 'Fehler',
             'v1_exit': c1, 'v1_ausgabe': o1, 'v2_exit': c2, 'v2_ausgabe': o2,
             'v2_wie_erwartet': (c2 == 0) == expect}
    if qf:
        entry['pruefe_quellenfeld'] = {'exit': qf[0], 'ausgabe': qf[1]}
    pdf = rd / (f.stem + '.pdf')
    if pdf.exists():
        subprocess.run(['pdftoppm', '-r', '60', '-png', '-singlefile', str(pdf), str(rd / f.stem)])
        if name.startswith(('Q', 'F01', 'F03')):
            entry['quellenfeld'] = measure(pdf)
    res['faelle'][name] = entry
if ref_pdf:
    subprocess.run(['pdftoppm', '-r', '60', '-png', '-singlefile', str(ref_pdf), str(rd / 'REF_pdf')])
    res['referenz_pdf_quellenfeld'] = measure(ref_pdf)
(out / 'ergebnis.json').write_text(json.dumps(res, ensure_ascii=False, indent=2))
print(json.dumps({k: (v['v1_exit'], v['v2_exit'], v['v2_wie_erwartet']) for k, v in res['faelle'].items()}, indent=1))
