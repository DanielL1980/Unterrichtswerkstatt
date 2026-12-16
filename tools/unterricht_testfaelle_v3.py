"""Phase 1.2 – Testfälle zu ENTSCHEIDUNG-005 an Arbeitskopien der verbindlichen Titelfolie.

Aufruf: python3 tools/unterricht_testfaelle_v3.py REFERENZ.pptx AUSGABE
Erzeugt Arbeitskopien (Titelfolie + TEST-Inhaltsfolie + Schlussfolie(n) „Quellenverzeichnis“) nur im
Ausgabeordner, je Fall eine quellen.json, und ruft tools/pruefe_unterricht.py auf. Alle Inhalte sind
als TEST gekennzeichnet; es entsteht kein Unterricht. Ergebnis: AUSGABE/ergebnis_v3.json.
"""
import copy, json, subprocess, sys
from pathlib import Path
from lxml import etree
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.util import Emu, Pt

ref, out = Path(sys.argv[1]), Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
HERE = Path(__file__).resolve().parent
NS = {'a': 'http://schemas.openxmlformats.org/drawingml/2006/main',
      'p': 'http://schemas.openxmlformats.org/presentationml/2006/main'}
A = '{%s}' % NS['a']

H = [  # Hauptquellen (TEST)
    {'kurz': 'TEST StVZO § 41', 'voll': 'TEST-Vollbeleg: Straßenverkehrs-Zulassungs-Ordnung (StVZO), § 41 Bremsen und Unterlegkeile'},
    {'kurz': 'TEST AusbProg KfGA 01.3', 'voll': 'TEST-Vollbeleg: Ausbildungsprogramm Kraftfahrgrundausbildung (AusbProg KfGA), 01 30 02 / 01.3'},
    {'kurz': 'TEST Textvorlage StVR', 'voll': 'TEST-Vollbeleg: Textausgabe Straßenverkehrsrecht (StVR)'},
    {'kurz': 'TEST FeV Anlage 7', 'voll': 'TEST-Vollbeleg: Fahrerlaubnis-Verordnung (FeV), Anlage 7'},
]
F = [{'voll': 'TEST-Fachquelle %d: Herstellerunterlage Druckluftbremsanlage, Kapitel %d' % (i, i)} for i in range(1, 7)]


def set_sources(slide, entries):
    """Quellenfeld: je Eintrag ein Absatz im Referenzformat; '\\n' im Eintrag erzeugt einen Zeilenumbruch."""
    sp = next(s for s in slide.shapes if s.left == 2314089 and s.top == 3394915)._element
    body = sp.find('p:txBody', NS)
    paras = body.findall('a:p', NS)
    tmpl = [copy.deepcopy(p) for p in paras if p.findall('a:r', NS)]
    trailing = [p for p in paras[len(tmpl):] if not p.findall('a:r', NS)]
    for p in paras:
        body.remove(p)
    for i, text in enumerate(entries):
        p = copy.deepcopy(tmpl[min(i, len(tmpl) - 1)])
        runs = p.findall('a:r', NS)
        for r in runs[1:]:
            p.remove(r)
        first = ('Quellen: \t- ' if i == 0 else '\t- ')
        pieces = (first + text).split('\n')
        runs[0].find('a:t', NS).text = pieces[0]
        anchor = runs[0]
        for piece in pieces[1:]:
            br = etree.SubElement(p, A + 'br'); br.append(copy.deepcopy(runs[0].find('a:rPr', NS)))
            anchor.addnext(br)
            r2 = copy.deepcopy(runs[0]); r2.find('a:t', NS).text = '\t  ' + piece
            br.addnext(r2); anchor = r2
        body.append(p)
    for p in trailing:
        body.append(p)


def textbox(slide, x, y, w, h, lines, font, size, color, bold=False):
    tb = slide.shapes.add_textbox(Emu(x), Emu(y), Emu(w), Emu(h)); tf = tb.text_frame; tf.word_wrap = True
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        r = p.add_run(); r.text = line
        r.font.name, r.font.size, r.font.bold = font, Pt(size), bold
        r.font.color.rgb = RGBColor.from_string(color)


def build(name, titel, inhalt_quellen, verzeichnis, master_font=None, feld_font=None, verz_am_ende=True):
    prs = Presentation(ref)
    s1 = prs.slides[0]
    set_sources(s1, titel)
    if feld_font:
        sp = next(s for s in s1.shapes if s.left == 2314089 and s.top == 3394915)._element
        for lat in sp.iter(A + 'latin'):
            lat.set('typeface', feld_font)
    if master_font:
        for lat in prs.slide_masters[0]._element.iter(A + 'latin'):
            if lat.get('typeface') == 'BundesSans Office':
                lat.set('typeface', master_font)
    layout = prs.slide_layouts[0]

    def content():
        s = prs.slides.add_slide(layout)
        textbox(s, 840536, 1150000, 9000000, 600000, ['TEST-Inhaltsfolie (kein Unterrichtsinhalt)'], 'Prata', 28, 'F2E782', True)
        textbox(s, 840536, 1900000, 7000000, 2500000, ['• TEST-Stichpunkt A', '• TEST-Stichpunkt B'], 'Raleway', 18, 'FFFFFF')
        if inhalt_quellen:
            textbox(s, 840536, 6050000, 7300000, 400000, ['Quelle: ' + '; '.join(inhalt_quellen)], 'Raleway', 11, 'FFFFFF')

    def verz():
        per = 7
        chunks = [verzeichnis[i:i + per] for i in range(0, len(verzeichnis), per)] or [[]]
        for k, ch in enumerate(chunks, 1):
            s = prs.slides.add_slide(layout)
            head = 'Quellenverzeichnis' + (' (%d/%d)' % (k, len(chunks)) if len(chunks) > 1 else '')
            textbox(s, 840536, 1150000, 7000000, 600000, [head], 'Prata', 28, 'F2E782', True)
            textbox(s, 840536, 1900000, 7300000, 4300000, ch, 'Raleway', 14, 'FFFFFF')
    if verz_am_ende:
        content(); verz()
    else:
        verz(); content()
    dst = out / (name + '.pptx'); prs.save(dst)
    return dst


hv = lambda idx: [H[i]['voll'] for i in idx]
fv = lambda idx: [F[i]['voll'] for i in idx]
cases = [  # name, erwartet bestanden, build-kwargs, manifest (Haupt-Indizes, Fach-Indizes)
    ('B01_eine_hauptquelle', True, dict(titel=[H[0]['kurz']], inhalt_quellen=[H[0]['kurz']], verzeichnis=hv([0])), ([0], [])),
    ('B02_drei_haupt_sechs_fach_2_schlussfolien', True,
     dict(titel=[H[0]['kurz'], H[1]['kurz'], H[2]['kurz']], inhalt_quellen=[H[0]['kurz'], F[0]['voll']],
          verzeichnis=hv([0, 1, 2]) + fv(range(6))), ([0, 1, 2], list(range(6)))),
    ('B03_fachquellen_trotz_freiem_platz', False,
     dict(titel=[H[0]['kurz'], F[0]['voll'], F[1]['voll']], inhalt_quellen=[], verzeichnis=hv([0]) + fv([0, 1])), ([0], [0, 1])),
    ('B04_ueberlanger_titeleintrag', False,
     dict(titel=[H[0]['voll'], H[1]['kurz']], inhalt_quellen=[], verzeichnis=hv([0, 1])), ([0, 1], [])),
    ('B05_ueberlang_als_kurzbeleg', True,
     dict(titel=[H[0]['kurz'], H[1]['kurz']], inhalt_quellen=[], verzeichnis=hv([0, 1])), ([0, 1], [])),
    ('B06_vierte_titelzeile', False,
     dict(titel=[h['kurz'] for h in H], inhalt_quellen=[], verzeichnis=hv([0, 1, 2, 3])), ([0, 1, 2, 3], [])),
    ('B07_ueberlappung_umbrueche', False,
     dict(titel=[H[0]['kurz'] + '\nTEST Zusatzzeile', H[1]['kurz'] + '\nTEST Zusatzzeile', H[2]['kurz'] + '\nTEST Zusatzzeile'],
          inhalt_quellen=[], verzeichnis=hv([0, 1, 2])), ([0, 1, 2], [])),
    ('B08_fachquelle_fehlt_im_verzeichnis', False,
     dict(titel=[H[0]['kurz']], inhalt_quellen=[F[2]['voll']], verzeichnis=hv([0]) + fv([0, 1])), ([0], [0, 1, 2])),
    ('B09_titelgrundlage_fehlt_im_verzeichnis', False,
     dict(titel=[H[0]['kurz'], H[1]['kurz']], inhalt_quellen=[], verzeichnis=hv([0])), ([0, 1], [])),
    ('B10_pptx_schrift_quellenfeld_inter', False,
     dict(titel=[H[0]['kurz']], inhalt_quellen=[], verzeichnis=hv([0]), feld_font='Inter'), ([0], [])),
    ('B11_pptx_schrift_master_inter', False,
     dict(titel=[H[0]['kurz']], inhalt_quellen=[], verzeichnis=hv([0]), master_font='Inter'), ([0], [])),
    ('B12_unbelegte_quelle_auf_inhaltsfolie', False,
     dict(titel=[H[0]['kurz']], inhalt_quellen=['TEST unbelegte Herstellerangabe'], verzeichnis=hv([0])), ([0], [])),
    ('B13_verzeichnis_nicht_am_ende', False,
     dict(titel=[H[0]['kurz']], inhalt_quellen=[], verzeichnis=hv([0]), verz_am_ende=False), ([0], [])),
]

res = {'faelle': {}}
for name, expect, kw, (hi, fi) in cases:
    f = build(name, **kw)
    man = out / (name + '.quellen.json')
    man.write_text(json.dumps({'hauptquellen': [H[i] for i in hi], 'fachquellen': [F[i] for i in fi]}, ensure_ascii=False, indent=1))
    r = subprocess.run([sys.executable, str(HERE / 'pruefe_unterricht.py'), str(f), str(man), str(ref), '--json'],
                       capture_output=True, text=True)
    detail = json.loads(r.stdout.strip().splitlines()[-1])
    res['faelle'][name] = {'erwartung': 'besteht' if expect else 'Fehler', 'exit': r.returncode,
                           'wie_erwartet': (r.returncode == 0) == expect, 'einzeln': detail}
    print(name, r.returncode, 'OK' if (r.returncode == 0) == expect else 'UNERWARTET', flush=True)
(out / 'ergebnis_v3.json').write_text(json.dumps(res, ensure_ascii=False, indent=2))
