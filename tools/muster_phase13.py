"""muster_phase13.py – Muster-PPTX zur Entscheidung über Inhalts- und Schlussfolien (Phase 1.3).

Aufruf: python3 tools/muster_phase13.py TITELREFERENZ.pptx FOTO.png AUSGABEORDNER

Erzeugt im AUSGABEORDNER (nie im Repository):
  MUSTER_Phase1.3_Inhalts_und_Schlussfolien.pptx, quellen.json, muster_aufbau.json
Alle Folien nutzen den Master der verbindlichen Titelfolie (Klarstellung Daniel 16.12.2026) und dessen
Layout „Slide master 1“ (wie Folie 1). Master, Layouts, Hintergrund, Wappen, Kopf-/Fußbereich bleiben unverändert und
unverdeckt; Inhalte liegen nur im Inhaltsbereich zwischen Kopfband und Fußband. Typografie aus der Titelfolie:
Überschriften Prata fett, Farbe F2E782; Text Raleway, Farbe bg1 (weiß). Keine Flächenfüllungen (keine weißen Ersatzflächen).
Aufbau:
  1  Titelfolie (Kopie, nur variable Texte)   2  Gliederung   3  Textfolie   4  Bild-Text-Folie mit Bildnachweis
  5  Fallbeispiel mit nativer Animation (Frage vor Antwort)   6–7  Quellenverzeichnis (1/2), (2/2)
Fachinhalt: ausschließlich § 12 StVO (gesetze-im-internet.de, abgerufen 16.12.2026). Kein freigegebener Unterricht.
"""
import copy, json, sys
from pathlib import Path
from lxml import etree
from pptx import Presentation
from pptx.util import Emu, Pt
from pptx.dml.color import RGBColor

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

ref, foto, out = (Path(a) for a in sys.argv[1:4])
out.mkdir(parents=True, exist_ok=True)
NS = {'a': 'http://schemas.openxmlformats.org/drawingml/2006/main',
      'p': 'http://schemas.openxmlformats.org/presentationml/2006/main',
      'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships',
      'dsp': 'http://schemas.microsoft.com/office/drawing/2008/diagram'}
A, P = '{%s}' % NS['a'], '{%s}' % NS['p']
ABRUF = '16.12.2026'

STVO_KURZ = 'StVO § 12 (Halten und Parken)'
STVO_VOLL = ('Straßenverkehrs-Ordnung (StVO) vom 6. März 2013 (BGBl. I S. 367), zuletzt geändert durch Artikel 4 der '
             'Verordnung vom 30. Januar 2026 (BGBl. 2026 I Nr. 32), § 12 Halten und Parken. Einzelnorm: '
             'https://www.gesetze-im-internet.de/stvo_2013/__12.html, abgerufen am %s.' % ABRUF)
FOTO_KURZ = 'Foto Fabien Tremoulinas, CC0 1.0'
FOTO_VOLL = ('Foto: Fabien Tremoulinas, „Bundeswehr WLS MULTI 2 GTF ZLK 15.png“, Wikimedia Commons, Lizenz CC0 1.0 '
             '(Angabe laut Medienregister MIL-0002, Abruf 08.12.2026; in Phase 1.3 nicht erneut geprüft), '
             'https://commons.wikimedia.org/wiki/File:Bundeswehr_WLS_MULTI_2_GTF_ZLK_15.png – Fahrzeugtyp nicht belegt.')
TITEL_VOLL = ('Gestaltung aller Folien: Master der Datei „01_Verbindliche_Titelfolie_KfAusbZ_Potsdam.pptx“ (Drive-Ordner 06, '
              'ID 1dxopyHNACK6gh76xnm2_ZqMZqgMefhKl; ENTSCHEIDUNG-003 bis -005) mit Lkw-Bild, Wappen, Kopfband, '
              'Hintergrund und Fußband, unverändert übernommen; Herkunft der Bildelemente nicht dokumentiert.')
QUELLEN = {'hauptquellen': [{'kurz': STVO_KURZ, 'voll': STVO_VOLL}],
           'fachquellen': [{'kurz': FOTO_KURZ, 'voll': FOTO_VOLL}, {'voll': TITEL_VOLL}]}

aufbau = []


# set_sources: wörtlich aus tools/unterricht_testfaelle_v3.py (Phase 1.2; dort beim Import ausgeführt)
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




def set_lines(shape, lines, size=None, bold=None):
    """Text eines Textfelds/Platzhalters ersetzen; Formatierung des ersten Laufs je Absatz bleibt erhalten."""
    body = shape.text_frame._txBody
    paras = body.findall('a:p', NS)
    tmpl = copy.deepcopy(paras[0]) if paras else etree.SubElement(body, A + 'p')
    for p in paras:
        body.remove(p)
    for item in lines:
        text, lvl = (item if isinstance(item, tuple) else (item, 0))
        p = copy.deepcopy(tmpl)
        for x in p.findall('a:r', NS)[1:] + p.findall('a:br', NS) + p.findall('a:fld', NS):
            p.remove(x)
        runs = p.findall('a:r', NS)
        if not runs:
            r = etree.SubElement(p, A + 'r'); etree.SubElement(r, A + 'rPr', lang='de-DE'); etree.SubElement(r, A + 't')
            end = p.find('a:endParaRPr', NS)
            if end is not None:
                p.remove(end); p.append(end)
            runs = [r]
        runs[0].find('a:t', NS).text = text
        rpr = runs[0].find('a:rPr', NS)
        if size:
            rpr.set('sz', str(int(size * 100)))
        if bold is not None:
            rpr.set('b', '1' if bold else '0')
        if lvl:
            ppr = p.find('a:pPr', NS)
            if ppr is None:
                ppr = etree.Element(A + 'pPr'); p.insert(0, ppr)
            ppr.set('lvl', str(lvl))
        body.append(p)


def textbox(slide, x, y, w, h, lines, size, color='000000', bold=False, font=None, fill=None, name=None, anchor=None):
    tb = slide.shapes.add_textbox(Emu(x), Emu(y), Emu(w), Emu(h))
    tf = tb.text_frame; tf.word_wrap = True
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        r = p.add_run(); r.text = line
        r.font.size, r.font.bold = Pt(size), bold
        r.font.color.rgb = RGBColor.from_string(color)
        if font:
            r.font.name = font
    if fill:
        tb.fill.solid(); tb.fill.fore_color.rgb = RGBColor.from_string(fill)
    if name:
        tb.name = name
    if anchor:
        tf._txBody.find('a:bodyPr', NS).set('anchor', anchor)
    return tb


def notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text


X0, XR = 840536, 11351464          # linke Kante wie Thema der Titelfolie; rechter Rand symmetrisch
W = XR - X0
GOLD, WEISS = 'F2E782', 'FFFFFF'


def titel(slide, text):
    return textbox(slide, X0, 1120000, W, 620000, [text], 32, GOLD, bold=True, font='Prata', name='Überschrift')


def quelle(slide, text, x=X0, w=W):
    return textbox(slide, x, 6230000, w, 300000, ['Quelle: ' + text], 12, WEISS, font='Raleway', name='Quellenangabe')


def anim_timing(spids):
    """Native Klick-Animation: je Klick ein Objekt, Eingangseffekt „Verblassen“ (presetID 10), 0,5 s."""
    cid = [2]

    def nid():
        cid[0] += 1
        return str(cid[0])
    clicks = ''
    for spid in spids:
        c1, c2, c3, c4, c5 = nid(), nid(), nid(), nid(), nid()
        clicks += (
            f'<p:par><p:cTn id="{c1}" fill="hold"><p:stCondLst><p:cond delay="indefinite"/></p:stCondLst><p:childTnLst>'
            f'<p:par><p:cTn id="{c2}" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>'
            f'<p:par><p:cTn id="{c3}" presetID="10" presetClass="entr" presetSubtype="0" fill="hold" grpId="0" nodeType="clickEffect">'
            f'<p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>'
            f'<p:set><p:cBhvr><p:cTn id="{c4}" dur="1" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn>'
            f'<p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl><p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst>'
            f'</p:cBhvr><p:to><p:strVal val="visible"/></p:to></p:set>'
            f'<p:animEffect transition="in" filter="fade"><p:cBhvr><p:cTn id="{c5}" dur="500"/>'
            f'<p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl></p:cBhvr></p:animEffect>'
            f'</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par>')
    bld = ''.join(f'<p:bldP spid="{s}" grpId="0" animBg="1"/>' for s in spids)
    xml = (f'<p:timing xmlns:p="{NS["p"]}"><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot">'
           f'<p:childTnLst><p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst>'
           f'{clicks}</p:childTnLst></p:cTn><p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond>'
           f'</p:prevCondLst><p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst>'
           f'</p:seq></p:childTnLst></p:cTn></p:par></p:tnLst><p:bldLst>{bld}</p:bldLst></p:timing>')
    return etree.fromstring(xml)


def insert_timing(slide, timing):
    sld = slide._element
    anchor = sld.find('p:clrMapOvr', NS)
    if anchor is None:
        anchor = sld.find('p:cSld', NS)
    tr = sld.find('p:transition', NS)
    (tr if tr is not None else anchor).addnext(timing)


def body(slide, x, y, w, h, lines, size=20, name='Text'):
    """Fließtext Raleway weiß; '•'-Zeilen als Aufzählung mit hängendem Einzug."""
    tb = textbox(slide, x, y, w, h, [l.lstrip('•').strip() for l in lines], size, WEISS, font='Raleway', name=name)
    for p, l in zip(tb.text_frame.paragraphs, lines):
        p.space_after = Pt(6)
        if l.startswith('•'):
            ppr = p._p.get_or_add_pPr(); ppr.set('marL', '342900'); ppr.set('indent', '-285750')
            etree.SubElement(ppr, A + 'buFont', typeface='Arial')
            etree.SubElement(ppr, A + 'buChar', char='•')
    return tb


def gold_rahmen(shape):
    ln = shape.line; ln.color.rgb = RGBColor.from_string(GOLD); ln.width = Pt(1.5)


# ---------------------------------------------------------------- Basis: Kopie der verbindlichen Titelfolie
prs = Presentation(str(ref))
LAYOUT = prs.slides[0].slide_layout          # „Slide master 1“ – dasselbe Layout wie die Titelfolie
assert LAYOUT.name == 'Slide master 1' and len(prs.slide_masters) == 1

# 1 Titelfolie
s1 = prs.slides[0]
byname = {s.name: s for s in s1.shapes}
set_lines(byname['Text 0'], ['Ruhender Verkehr'])
set_lines(byname['Text 3'], ['Halten und Parken nach § 12 StVO · MUSTER zur Layoutentscheidung, kein freigegebener Unterricht'])
set_lines(byname['Text 1'], ['Theoretischer Unterricht – Klasse C/CE · Dauer: Testwert'])
set_sources(s1, [STVO_KURZ])
aufbau.append({'folie': 1, 'art': 'Titelfolie', 'layout': 'Slide master 1', 'master': 'Slide master 1 (Referenz)',
               'abweichung': 'keine; nur Thema, Untertitel, Klasse/Dauer (Testwert) und eine Hauptquelle; Leitung unverändert'})
notes(s1, 'MUSTER Phase 1.3 – Folie 1: verbindliche Titelfolie, nur variable Texte. Dauer = Testwert.')


def neue_folie(art, notiz):
    s = prs.slides.add_slide(LAYOUT)
    aufbau.append({'folie': len(prs.slides), 'art': art, 'layout': LAYOUT.name, 'master': 'Slide master 1 (Referenz)',
                   'abweichung': 'keine Master-/Layoutänderung; Textfelder im Inhaltsbereich (Anordnung = Vorschlag)'})
    notes(s, notiz)
    return s


# 2 Gliederung (Abfolge nach Musterunterrichten: Fahrplan nach Titel, Fallbeispiel nach Regelteil)
s2 = neue_folie('Gliederung', 'MUSTER – Folie 2 Gliederung. Abfolge-Idee aus GS 10 (Lernziele/Fahrplan nach dem Titel) und '
                'ZS C 6.1 (Fahrplan als Rücksprungfolie). Prüffrage: Soll die Gliederung als wiederkehrende Fahrplanfolie dienen?')
titel(s2, 'Gliederung')
punkte = ['Halten oder Parken? – § 12 Abs. 1 und 2 StVO', 'Parken mit Fahrzeugen über 7,5 t – § 12 Abs. 3a StVO',
          'Fallbeispiel im Lehrgespräch', 'Quellenverzeichnis']
for i, t in enumerate(punkte):
    y = 2000000 + i * 950000
    textbox(s2, X0, y, 1000000, 700000, ['%02d' % (i + 1)], 32, GOLD, bold=True, font='Prata', name='Nummer %d' % (i + 1))
    textbox(s2, X0 + 1150000, y + 90000, W - 1150000, 600000, [t], 22, WEISS, font='Raleway', name='Punkt %d' % (i + 1))

# 3 Textfolie
s3 = neue_folie('Textfolie', 'MUSTER – Folie 3: Wortlaut § 12 Abs. 1 und 2 StVO (gesetze-im-internet.de, abgerufen 16.12.2026). '
                'Altinhalt GS 10 nicht übernommen.')
titel(s3, 'Halten oder Parken?')
body(s3, X0, 1900000, W, 4200000,
     ['Wer sein Fahrzeug verlässt oder länger als drei Minuten hält, der parkt (§ 12 Abs. 2).',
      'Das Halten ist unzulässig (§ 12 Abs. 1):',
      '• an engen und an unübersichtlichen Straßenstellen', '• im Bereich von scharfen Kurven',
      '• auf Einfädelungs- und auf Ausfädelungsstreifen', '• auf Bahnübergängen',
      '• vor und in amtlich gekennzeichneten Feuerwehrzufahrten'], 20)
quelle(s3, STVO_KURZ)

# 4 Bild-Text-Folie
s4 = neue_folie('Bild-Text-Folie', 'MUSTER – Folie 4: Foto MIL-0002 aus dem Medienregister (SHA256 66d1b727…), Lizenz CC0 laut '
                'Register, Status dort „ungeprüft“, in Phase 1.3 nicht erneut an Commons geprüft. Inhalt: § 12 Abs. 3a StVO verkürzt.')
titel(s4, 'Parken mit Fahrzeugen über 7,5 t')
body(s4, X0, 1900000, 5300000, 4200000,
     ['§ 12 Abs. 3a StVO – Kfz über 7,5 t zGM und Kfz-Anhänger über 2 t zGM:',
      '• innerhalb geschlossener Ortschaften', '• in reinen und allgemeinen Wohngebieten, Erholungs-Sondergebieten, Kur- und Klinikgebieten',
      '• kein regelmäßiges Parken 22.00–06.00 Uhr und an Sonn- und Feiertagen',
      '• gilt nicht auf entsprechend gekennzeichneten Parkplätzen'], 18)
bw = 5000000; bh = round(bw * 607 / 1200)
bild = s4.shapes.add_picture(str(foto), Emu(XR - bw), Emu(2000000), Emu(bw), Emu(bh)); bild.name = 'Foto MIL-0002'
textbox(s4, XR - bw, 2000000 + bh + 60000, bw, 600000,
        ['Anschauungsbild schweres Nutzfahrzeug (Typ nicht belegt).', 'Bild: Fabien Tremoulinas, Wikimedia Commons, CC0 1.0'],
        11, WEISS, font='Raleway', name='Bildnachweis')
quelle(s4, STVO_KURZ + '; ' + FOTO_KURZ)

# 5 Fallbeispiel mit nativer Animation (Klickfolge-Idee GS 02 F. 14/15: Frage vor Auflösung)
s5 = neue_folie('Fallbeispiel mit nativer Animation',
                'MUSTER – Folie 5: native PowerPoint-Animation. Ablauf in der Bildschirmpräsentation: zunächst nur Überschrift und '
                'Fall. Klick 1: Frage blendet ein. Klick 2: Antwort blendet ein. Klick 3: nächste Folie. Lehrgesprächsimpuls, '
                'keine Lernerfolgskontrolle (dort V1.2 §11: Frage- und Lösungsfolien getrennt).')
titel(s5, 'Fallbeispiel')
body(s5, X0, 1900000, W, 1000000, ['Beispielfall (frei formuliert, Testinhalt): Ein Kraftfahrer hält mit dem Lkw am rechten '
                                   'Fahrbahnrand, steigt aus und bringt in zwei Minuten einen Lieferschein ins Büro.'], 20, name='Fall')
frage = textbox(s5, X0, 3100000, W, 700000, ['Frage: Hält oder parkt er?'], 24, GOLD, bold=True, font='Prata',
                name='Frage (Klick 1)', anchor='ctr')
gold_rahmen(frage)
antwort = body(s5, X0, 4000000, W, 1600000, ['Antwort: Er parkt.',
                                             'Wer sein Fahrzeug verlässt oder länger als drei Minuten hält, der parkt (§ 12 Abs. 2 StVO). '
                                             'Maßgeblich ist hier das Verlassen des Fahrzeugs, nicht die Dauer.'], 20, name='Antwort (Klick 2)')
antwort.text_frame.paragraphs[0].runs[0].font.bold = True
gold_rahmen(antwort)
quelle(s5, STVO_KURZ)
ids = [frage.shape_id, antwort.shape_id]
insert_timing(s5, anim_timing(ids))
aufbau[-1]['animation'] = {'trigger': 'Mausklick (Hauptsequenz, clickEffect)', 'reihenfolge': ['Frage (Klick 1)', 'Antwort (Klick 2)'],
                           'shape_ids': ids, 'effekt': 'Eingang Verblassen (presetID 10, filter fade, 500 ms)'}

# 6–7 Quellenverzeichnis (Überschrift ist jeweils erstes Textfeld)
verz = [('Quellenverzeichnis (1/2)', ['Titelgrundlage und Fachquelle', '[1] ' + STVO_VOLL]),
        ('Quellenverzeichnis (2/2)', ['Bild- und Gestaltungsnachweise (Fortsetzung)', '[2] ' + FOTO_VOLL, '[3] ' + TITEL_VOLL])]
for kopf, zeilen in verz:
    s = neue_folie(kopf, 'MUSTER – %s: vollständige Belege nach ENTSCHEIDUNG-005; Zitierform offen.' % kopf)
    titel(s, kopf)
    textbox(s, X0, 1850000, W, 450000, [zeilen[0]], 20, GOLD, bold=True, font='Raleway', name='Gruppe')
    body(s, X0, 2400000, W, 3900000, zeilen[1:], 16, name='Einträge')

name = out / 'MUSTER_Phase1.3_Inhalts_und_Schlussfolien.pptx'
prs.save(str(name))
(out / 'quellen.json').write_text(json.dumps(QUELLEN, ensure_ascii=False, indent=1), encoding='utf-8')
(out / 'muster_aufbau.json').write_text(json.dumps({'folien': aufbau}, ensure_ascii=False, indent=1), encoding='utf-8')
print(name)
