"""pruefe_masterbindung.py – Masterbindung, Überdeckung, Lesbarkeit und Animationen aller Folien (Phase 1.3).

Aufruf: python3 tools/pruefe_masterbindung.py Unterricht.pptx Referenz.pptx [--json]

Prüft gegen die verbindliche Titelfolie (Klarstellung Daniel 16.12.2026):
  M1 Paket enthält genau die Master/Layouts der Referenz (Teile byte-gleich bzw. XML-gleich, gleiche Bilder per SHA256).
  M2 Jede Folie nutzt einen Layout der Referenz und dessen Master (Layoutzuordnung je Folie).
  M3 Keine Folienform verdeckt Kopfband (y < 911052) oder Fußband (y + h > 6677893) – ausgenommen Folie 1 (Referenz).
  M4 Keine weißen Ersatzflächen: keine Form-/Hintergrundfüllung mit Weiß (FFFFFF, bg1/lt1); gerenderte Folie: Anteil
     nahezu weißer Pixel im Inhaltsbereich < 2 %.
  L1 Jede Schriftgröße auf Folien ≥ 10 pt (Masterstandard V1.2 §8).
  L2 Kein Textüberlauf: gerenderte Wortboxen (pdftotext -bbox) liegen in ihrer Form und im Folienbereich.
  L3 Keine Überlappung zwischen Textformen/Bildern auf derselben Folie (Folie 1 ausgenommen).
  A1 Animationen: jede spTgt-ID existiert auf der Folie; Klickfolge wird ausgegeben.
  A2 Lernerfolgskontrolle (ENTSCHEIDUNG-006): Stehen Frage und Antwort/Lösung auf einer Folie (Form, deren Name oder Text
     mit „Frage“ bzw. „Antwort“/„Lösung“ beginnt), muss die Antwort per nativem Eingangseffekt auf einem eigenen Klick
     erscheinen – nicht von Anfang an sichtbar, nicht mit/nach einem anderen Effekt automatisch, nicht im Klick der Frage.
     Getrennte Frage- und Lösungsfolien sind ebenso zulässig und werden nicht beanstandet.
Exit 0 = ohne Befund, 1 = Befunde. Keine fachliche oder gestalterische Freigabe.
"""
import hashlib, json, posixpath, re, subprocess, sys, tempfile, zipfile
from pathlib import Path
from lxml import etree

NS = {'a': 'http://schemas.openxmlformats.org/drawingml/2006/main',
      'p': 'http://schemas.openxmlformats.org/presentationml/2006/main',
      'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'}
KOPF_UNTEN, FUSS_OBEN = 911052, 6677893
EMU_PT = 12700


def rels(z, part):
    rp = posixpath.join(posixpath.dirname(part), '_rels', posixpath.basename(part) + '.rels')
    if rp not in z.namelist():
        return {}
    return {r.get('Id'): (r.get('Type').rsplit('/', 1)[-1], posixpath.normpath(posixpath.join(posixpath.dirname(part), r.get('Target'))))
            for r in etree.fromstring(z.read(rp))}


def canon(z, part):
    """Teil-Signatur: XML ohne Relationship-IDs/Kennungen + Bilder per SHA256."""
    x = etree.fromstring(z.read(part))
    for el in x.iter():
        for k in list(el.attrib):
            if k.startswith('{%s}' % NS['r']) or k in ('id', 'val') and el.tag.endswith('creationId'):
                del el.attrib[k]
    imgs = sorted(hashlib.sha256(z.read(t)).hexdigest() for k, t in rels(z, part).values() if k == 'image')
    return hashlib.sha256(etree.tostring(x, method="c14n")).hexdigest(), tuple(imgs)


def slide_parts(z):
    pres = etree.fromstring(z.read('ppt/presentation.xml'))
    pr = rels(z, 'ppt/presentation.xml')
    return [pr[s.get('{%s}id' % NS['r'])][1] for s in pres.find('p:sldIdLst', NS)]


def shapes(x):
    out = []
    for el in x.find('p:cSld/p:spTree', NS):
        nv = el.find('.//p:cNvPr', NS); off = el.find('.//a:xfrm/a:off', NS); ext = el.find('.//a:xfrm/a:ext', NS)
        if nv is None or off is None or ext is None:
            continue
        txt = ''.join(t.text or '' for t in el.iter('{%s}t' % NS['a']))
        out.append({'id': nv.get('id'), 'name': nv.get('name'), 'x': int(off.get('x')), 'y': int(off.get('y')),
                    'w': int(ext.get('cx')), 'h': int(ext.get('cy')), 'text': txt, 'pic': el.tag.endswith('}pic'), 'el': el})
    return out


def main():
    pptx, ref = sys.argv[1], sys.argv[2]
    err, info = [], {'folien': []}
    z, zr = zipfile.ZipFile(pptx), zipfile.ZipFile(ref)
    # M1 Master/Layouts
    def ml(zz):
        ms = [p for p in zz.namelist() if re.fullmatch(r'ppt/slideMasters/slideMaster\d+\.xml', p)]
        ls = [p for p in zz.namelist() if re.fullmatch(r'ppt/slideLayouts/slideLayout\d+\.xml', p)]
        return sorted(canon(zz, p) for p in ms), sorted(canon(zz, p) for p in ls), ms, ls
    mt, lt, mst, lst_ = ml(z); mr, lr, _, _ = ml(zr)
    if mt != mr:
        err.append('M1: Master weicht von der Referenz ab (Anzahl %d, Referenz %d)' % (len(mt), len(mr)))
    if lt != lr:
        err.append('M1: Layouts weichen von der Referenz ab (Anzahl %d, Referenz %d)' % (len(lt), len(lr)))
    ref_layouts = {canon(zr, p) for p in [q for q in zr.namelist() if re.fullmatch(r'ppt/slideLayouts/slideLayout\d+\.xml', q)]}
    # Rendern für M4/L2
    tmp = Path(tempfile.mkdtemp())
    subprocess.run(['soffice', '--headless', '--convert-to', 'pdf', '--outdir', str(tmp), pptx], capture_output=True, timeout=300)
    pdf = tmp / (Path(pptx).stem + '.pdf')
    subprocess.run(['pdftotext', '-bbox', str(pdf), str(tmp / 'bbox.html')], check=True)
    pages = etree.parse(str(tmp / 'bbox.html'), etree.HTMLParser()).findall('.//page')
    subprocess.run(['pdftoppm', '-r', '40', '-png', str(pdf), str(tmp / 'r')], check=True)
    pngs = sorted(tmp.glob('r-*.png'))
    sw, sh = 12192000, 6858000
    for i, part in enumerate(slide_parts(z), start=1):
        x = etree.fromstring(z.read(part)); r = rels(z, part)
        lay = next(t for k, t in r.values() if k == 'slideLayout')
        lname = etree.fromstring(z.read(lay)).find('p:cSld', NS).get('name')
        f = {'folie': i, 'layout': lname, 'layout_wie_referenz': canon(z, lay) in ref_layouts}
        if not f['layout_wie_referenz']:
            err.append('M2: Folie %d nutzt Layout „%s“, das nicht der Referenz entspricht' % (i, lname))
        shp = shapes(x)
        if i > 1:
            for s in shp:
                if s['y'] < KOPF_UNTEN or s['y'] + s['h'] > FUSS_OBEN:
                    err.append('M3: Folie %d „%s“ ragt in Kopf-/Fußband' % (i, s['name']))
        for el in x.iter('{%s}solidFill' % NS['a']):
            par = el.getparent().tag.rsplit('}', 1)[-1]
            c = el[0] if len(el) else None
            if par in ('spPr', 'bgPr') and c is not None and (c.get('val') or '').upper() in ('FFFFFF', 'BG1', 'LT1'):
                err.append('M4: Folie %d: weiße Flächenfüllung' % i)
        # gerenderter Weißanteil im Inhaltsbereich
        from PIL import Image
        im = Image.open(pngs[i - 1]).convert('L'); W, H = im.size
        box = im.crop((0, int(H * KOPF_UNTEN / sh), W, int(H * FUSS_OBEN / sh)))
        px = list(box.getdata()); weiss = sum(1 for v in px if v > 235) / len(px)
        f['weissanteil_inhaltsbereich'] = round(weiss, 4)
        if i > 1 and weiss >= 0.02:
            err.append('M4: Folie %d: %.1f %% nahezu weiße Pixel im Inhaltsbereich' % (i, weiss * 100))
        # L1 Schriftgrößen
        sizes = [int(e.get('sz')) / 100 for e in x.iter() if e.tag.rsplit('}', 1)[-1] in ('rPr', 'defRPr', 'endParaRPr') and e.get('sz')]
        f['schrift_min_pt'] = min(sizes) if sizes else None
        if sizes and min(sizes) < 10:
            err.append('L1: Folie %d: Schrift %.1f pt < 10 pt' % (i, min(sizes)))
        # L2 Überlauf
        pg = pages[i - 1]; pw, ph_ = float(pg.get('width')), float(pg.get('height'))
        words = [(float(w.get('xmin')) / pw * sw, float(w.get('ymin')) / ph_ * sh, float(w.get('xmax')) / pw * sw,
                  float(w.get('ymax')) / ph_ * sh, w.text or '') for w in pg.iter('word')]
        if i > 1:
            tol = 60000
            for wx0, wy0, wx1, wy1, wt in words:
                if wy0 < KOPF_UNTEN:
                    continue  # Masterschrift im Kopfband
                inside = any(s['x'] - tol <= wx0 and wx1 <= s['x'] + s['w'] + tol and s['y'] - tol <= wy0 and wy1 <= s['y'] + s['h'] + tol
                             for s in shp if s['text'])
                if not inside or wx1 > sw or wy1 > FUSS_OBEN:
                    err.append('L2: Folie %d: Text „%s“ außerhalb seiner Form' % (i, wt)); break
            # L3 Überlappung
            for a_ in range(len(shp)):
                for b_ in range(a_ + 1, len(shp)):
                    A_, B_ = shp[a_], shp[b_]
                    if min(A_['x'] + A_['w'], B_['x'] + B_['w']) > max(A_['x'], B_['x']) and \
                       min(A_['y'] + A_['h'], B_['y'] + B_['h']) > max(A_['y'], B_['y']):
                        err.append('L3: Folie %d: „%s“ überlappt „%s“' % (i, A_['name'], B_['name']))
        # A1 Animationen
        tm = x.find('p:timing', NS)
        if tm is not None:
            ids = {s['id'] for s in shp}; names = {s['id']: s['name'] for s in shp}; seq = []; klick = 0
            for c in tm.iter('{%s}cTn' % NS['p']):
                if c.get('presetClass'):
                    if c.get('nodeType') == 'clickEffect':
                        klick += 1
                    t = c.find('.//p:spTgt', NS).get('spid')
                    if t not in ids:
                        err.append('A1: Folie %d: Animation auf fehlende Form %s' % (i, t))
                    seq.append({'klick': klick, 'ausloeser': c.get('nodeType'), 'klasse': c.get('presetClass'),
                                'preset': c.get('presetID'), 'form': names.get(t)})
            f['animation'] = seq
        # A2 Frage und Antwort auf einer Folie (ENTSCHEIDUNG-006)
        def rolle(s_):
            for n_ in (s_['name'].lower(), s_['text'].strip().lower()):
                if n_.startswith(('antwort', 'lösung', 'loesung')):
                    return 'antwort'
                if n_.startswith('frage'):
                    return 'frage'
            return None
        fr = [s_ for s_ in shp if rolle(s_) == 'frage']; an = [s_ for s_ in shp if rolle(s_) == 'antwort']
        if fr and an:
            eing = {}
            for e_ in f.get('animation', []):
                if e_['klasse'] == 'entr' and e_['form'] not in eing:
                    eing[e_['form']] = e_
            kf = max((eing[q['name']]['klick'] if q['name'] in eing else 0) for q in fr)
            for a2 in an:
                e_ = eing.get(a2['name'])
                if e_ is None:
                    err.append('A2: Folie %d: Antwort „%s“ ist von Anfang an sichtbar (kein Eingangseffekt)' % (i, a2['name']))
                elif e_['ausloeser'] != 'clickEffect':
                    err.append('A2: Folie %d: Antwort „%s“ erscheint automatisch (%s) statt auf eigenen Klick' % (i, a2['name'], e_['ausloeser']))
                elif e_['klick'] <= kf:
                    err.append('A2: Folie %d: Antwort „%s“ erscheint nicht nach der Frage (Klick %d, Frage Klick %d)' % (i, a2['name'], e_['klick'], kf))
            f['frage_antwort'] = 'gemeinsame Folie'
        info['folien'].append(f)
    if '--json' in sys.argv:
        print(json.dumps({'befunde': err, **info}, ensure_ascii=False, indent=1))
    else:
        for f in info['folien']:
            print(f)
        print('BEFUNDE (%d):' % len(err) if err else 'Masterbindung, Lesbarkeit und Animationen ohne Befund.')
        for e in err:
            print(' - ' + e)
    sys.exit(1 if err else 0)


if __name__ == '__main__':
    main()
