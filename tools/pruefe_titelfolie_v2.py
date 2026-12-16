"""pruefe_titelfolie_v2.py – erweiterte Gestaltungsprüfung der verbindlichen Titelfolie (ENTSCHEIDUNG-004).

Aufruf: python3 pruefe_titelfolie_v2.py Unterricht.pptx [Referenz.pptx]

Ausgangsstand: pruefe_titelfolie.py (Drive, Ordner 09, SHA256 f24d8649…) bleibt unverändert gültig.
v2 prüft zusätzlich zum Format und zu den Textfeldpositionen von Folie 1:
  * den tatsächlich genutzten Master und dessen Layouts, das von Folie 1 genutzte Layout,
  * alle Bilder (Bildinhalt per SHA256, Position, Zuschnitt) auf Folie, Layouts und Master –
    beide Wappen, Lkw, Kopf- und Fußband, Hintergrundbild,
  * Folien-/Layout-/Master-Hintergrund, Formen, Füllungen und Textrahmen,
  * die wirksame Schrift je Textlauf (Schriftart, Größe, Farbe aufgelöst über Theme/clrMap,
    fett/kursiv/unterstrichen) über die Vererbungskette Lauf → Textfeld-lstStyle → Master/Präsentation.
Erlaubt (kein Fehler): anderer Text in den Textfeldern der Folie, andere Aufteilung in Läufe/Absätze,
neue interne IDs, Namen oder Relationship-IDs, XML-Neuspeicherung. Keine inhaltliche Freigabe.
Rückgabe: Exit 0 = Gestaltung stimmt, Exit 1 = Abweichungen (einzeln gelistet), Exit 2 = Referenz falsch.
"""
from pathlib import Path
import hashlib, posixpath, sys, zipfile
from lxml import etree

REF_SHA = '6faed122c2abb8f517d7315035f1cf924c1b129c1d32569c9d850fccaf4c80ed'
NS = {'a': 'http://schemas.openxmlformats.org/drawingml/2006/main',
      'p': 'http://schemas.openxmlformats.org/presentationml/2006/main',
      'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'}
R = '{%s}' % NS['r']
IGNORE_ATTR = {'dirty', 'err', 'lang', 'altLang', 'smtClean', 'noProof', 'spc', 'kern', 'bmk'}
ROLES = {  # Klartext für Meldungen (Bild-SHA256 der Referenz → Rolle)
    'master:Grafik 9': 'Wappen klein (Master)', 'slide:Grafik 7': 'Wappen groß (Folie 1)',
    'slide:Image 0': 'Lkw-Bild (Folie 1)', 'master:Grafik 8': 'Kopfband (Master)',
    'master:Grafik 12': 'Fußband (Master)', 'master:Grafik 10': 'Hintergrund (Master)',
    'layout1:Grafik 3': 'Hintergrund (Layout)', 'layout1:Grafik 4': 'Fußband (Layout)'}
sha = lambda b: hashlib.sha256(b).hexdigest()


class Pkg:
    def __init__(self, path):
        self.z = zipfile.ZipFile(path)
        self.cache = {}

    def xml(self, name):
        if name not in self.cache:
            self.cache[name] = etree.fromstring(self.z.read(name))
        return self.cache[name]

    def rels(self, name):
        folder, base = posixpath.split(name)
        rp = folder + '/_rels/' + base + '.rels'
        if rp not in self.z.namelist():
            return {}
        out = {}
        for r in etree.fromstring(self.z.read(rp)):
            if r.get('TargetMode') == 'External':
                out[r.get('Id')] = ('extern', r.get('Target'), r.get('Type'))
            else:
                out[r.get('Id')] = (posixpath.normpath(posixpath.join(folder, r.get('Target'))).lstrip('/'),
                                    None, r.get('Type'))
        return out

    def rel_of_type(self, name, kind):
        return [t for t, _, ty in self.rels(name).values() if ty.endswith('/' + kind)]


def canon(el, rels=None):
    """Kanonische Darstellung ohne IDs/Namen/Relationship-IDs; Bildverweise als Inhalt-SHA256."""
    if el is None:
        return ''
    el = etree.fromstring(etree.tostring(el))
    for e in el.iter():
        if not isinstance(e.tag, str):
            continue
        if etree.QName(e).localname == 'extLst':
            e.getparent().remove(e); continue
        for k in list(e.attrib):
            lk = etree.QName(k).localname
            if k.startswith(R) and rels is not None:
                tgt = rels.get(e.attrib[k])
                e.attrib[k] = ('media:' + tgt[0]) if tgt else 'fehlt'
            elif lk in IGNORE_ATTR or lk in ('id', 'name', 'descr', 'title'):
                del e.attrib[k]
    return etree.tostring(el, method='c14n').decode()


class Doc:
    def __init__(self, path):
        self.p = Pkg(path)
        pres_name = 'ppt/presentation.xml'
        pres = self.p.xml(pres_name)
        sz = pres.find('p:sldSz', NS)
        self.size = (sz.get('cx'), sz.get('cy'))
        self.dts = pres.find('p:defaultTextStyle', NS)
        first = pres.find('p:sldIdLst', NS)[0].get(R + 'id')
        self.slide = self.p.rels(pres_name)[first][0]
        self.layout = self.p.rel_of_type(self.slide, 'slideLayout')[0]
        self.master = self.p.rel_of_type(self.layout, 'slideMaster')[0]
        self.layouts = sorted(self.p.rel_of_type(self.master, 'slideLayout'))
        self.theme = self.p.rel_of_type(self.master, 'theme')[0]
        th = self.p.xml(self.theme)
        cm = self.p.xml(self.master).find('p:clrMap', NS).attrib
        scheme = {}
        for c in th.find('.//a:clrScheme', NS):
            v = c[0]
            scheme[etree.QName(c).localname] = v.get('val') if v.get('lastClr') is None else v.get('lastClr')
        self.colors = {k: scheme.get(v, v) for k, v in cm.items()}
        self.colors.update(scheme)
        self.fonts = {'+mn-lt': th.find('.//a:minorFont/a:latin', NS).get('typeface'),
                      '+mj-lt': th.find('.//a:majorFont/a:latin', NS).get('typeface')}

    # ---------- Bilder und Formen ----------
    def part_shapes(self, part, tag):
        rels = self.p.rels(part)
        root = self.p.xml(part)
        pics, shapes = [], []
        for pic in root.iter('{%s}pic' % NS['p']):
            x = pic.find('p:spPr/a:xfrm', NS)
            box = tuple(int(v) for v in (x.find('a:off', NS).get('x'), x.find('a:off', NS).get('y'),
                                         x.find('a:ext', NS).get('cx'), x.find('a:ext', NS).get('cy'))) if x is not None else None
            blip = pic.find('.//a:blip', NS)
            rid = blip.get(R + 'embed') if blip is not None else None
            tgt = rels.get(rid)
            data = sha(self.p.z.read(tgt[0])) if tgt and tgt[0] in self.p.z.namelist() else 'fehlt'
            src = pic.find('.//a:srcRect', NS)
            name = pic.find('.//p:cNvPr', NS).get('name')
            pics.append({'sha': data, 'box': box, 'crop': canon(src), 'name': name, 'part': tag,
                         'look': canon(pic.find('p:spPr', NS)) + canon(blip, rels)})
        for sp in root.iter('{%s}sp' % NS['p'], '{%s}cxnSp' % NS['p']):
            spPr = sp.find('p:spPr', NS)
            body = sp.find('p:txBody/a:bodyPr', NS)
            ph = sp.find('.//p:nvPr/p:ph', NS)
            shapes.append((canon(spPr), canon(body), canon(ph), canon(sp.find('p:style', NS))))
        bg = root.find('p:cSld/p:bg', NS)
        return pics, sorted(shapes), canon(bg, rels)

    # ---------- wirksame Schrift ----------
    def eff_runs(self, part):
        root = self.p.xml(part)
        out = []
        for sp in root.iter('{%s}sp' % NS['p']):
            x = sp.find('p:spPr/a:xfrm', NS)
            tb = sp.find('p:txBody', NS)
            if tb is None:
                continue
            key = (int(x.find('a:off', NS).get('x')), int(x.find('a:off', NS).get('y'))) if x is not None else None
            lst = tb.find('a:lstStyle', NS)
            styles = []
            for para in tb.findall('a:p', NS):
                ppr = para.find('a:pPr', NS)
                lvl = int(ppr.get('lvl', 0)) + 1 if ppr is not None else 1
                chain = [lst.find('a:lvl%dpPr/a:defRPr' % lvl, NS) if lst is not None else None,
                         self.dts.find('a:lvl%dpPr/a:defRPr' % lvl, NS) if self.dts is not None else None]
                for r in para.findall('a:r', NS):
                    if not (r.findtext('a:t', default='', namespaces=NS).strip()):
                        continue
                    styles.append(self.resolve([r.find('a:rPr', NS)] + chain))
            out.append((key, sp.find('.//p:cNvPr', NS).get('name'), styles))
        return out

    def resolve(self, chain):
        def first(fn):
            for el in chain:
                if el is not None:
                    v = fn(el)
                    if v is not None:
                        return v
            return None
        font = first(lambda e: e.find('a:latin', NS).get('typeface') if e.find('a:latin', NS) is not None else None)
        font = self.fonts.get(font, font)

        def color(e):
            f = e.find('a:solidFill', NS)
            if f is None or len(f) == 0:
                return None
            c = f[0]
            base = c.get('val')
            if etree.QName(c).localname == 'schemeClr':
                base = self.colors.get(base, base)
            mods = ''.join('%s=%s;' % (etree.QName(m).localname, m.get('val')) for m in c)
            return base.upper() + ('[' + mods + ']' if mods else '')
        return (font, first(lambda e: e.get('sz')), first(color),
                first(lambda e: e.get('b')) in ('1', 'true'), first(lambda e: e.get('i')) in ('1', 'true'),
                (first(lambda e: e.get('u')) or 'none'))


def label(part_tag, pic):
    return ROLES.get('%s:%s' % (part_tag, pic['name']), '%s-Bild „%s“' % (part_tag, pic['name']))


def compare(ref, tgt):
    err = []
    if ref.size != tgt.size:
        err.append('Folienformat %s statt %s' % (tgt.size, ref.size))
    # genutztes Layout und Master
    parts = [('slide', ref.slide, tgt.slide), ('layout1', ref.layout, tgt.layout), ('master', ref.master, tgt.master)]
    if len(ref.layouts) != len(tgt.layouts):
        err.append('Anzahl Layouts im Master %d statt %d' % (len(tgt.layouts), len(ref.layouts)))
    def sig(doc, part):
        pics, shapes, bg = doc.part_shapes(part, 'layout')
        return repr((sorted((q['sha'], q['box'], q['crop'], q['look']) for q in pics), shapes, bg))
    if sorted(sig(ref, l) for l in ref.layouts) != sorted(sig(tgt, l) for l in tgt.layouts):
        err.append('Layouts des Masters verändert (Bilder, Formen, Platzhalter oder Hintergrund)')
    if sig(ref, ref.layout) != sig(tgt, tgt.layout):
        err.append('Folie 1 nutzt ein anderes oder verändertes Layout')
    for tag, rp, tp in parts:
        rpics, rshapes, rbg = ref.part_shapes(rp, tag)
        tpics, tshapes, tbg = tgt.part_shapes(tp, tag)
        where = {'slide': 'Folie 1', 'layout1': 'genutztes Layout', 'master': 'Master'}[tag]
        if rbg != tbg:
            err.append('%s: Hintergrund verändert' % where)
        rest = list(tpics)
        for p in rpics:
            same = [q for q in rest if q['sha'] == p['sha'] and q['box'] == p['box']]
            if same:
                q = same[0]; rest.remove(q)
                if q['crop'] != p['crop'] or q['look'] != p['look']:
                    err.append('%s: %s – Zuschnitt/Bildeffekt verändert' % (where, label(tag, p)))
                continue
            moved = [q for q in rest if q['sha'] == p['sha']]
            swapped = [q for q in rest if q['box'] == p['box']]
            if moved:
                rest.remove(moved[0])
                err.append('%s: %s verschoben/skaliert %s → %s' % (where, label(tag, p), p['box'], moved[0]['box']))
            elif swapped:
                rest.remove(swapped[0])
                err.append('%s: %s ausgetauscht (Bildinhalt SHA256 %s… statt %s…)' % (where, label(tag, p), swapped[0]['sha'][:12], p['sha'][:12]))
            else:
                err.append('%s: %s fehlt' % (where, label(tag, p)))
        for q in rest:
            err.append('%s: zusätzliches Bild „%s“ an %s' % (where, q['name'], q['box']))
        if tag != 'slide' and rshapes != tshapes:
            err.append('%s: Formen/Textrahmen verändert' % where)
        if tag == 'slide':
            if sorted(s[0] + s[1] + s[3] for s in rshapes) != sorted(s[0] + s[1] + s[3] for s in tshapes):
                err.append('Folie 1: Textfeldpositionen, Formen oder Füllungen verändert')
    # wirksame Schrift: Folie (Text frei, Stil fest) und Master (Text und Stil fest)
    for tag, rp, tp in parts:
        rr, tr = ref.eff_runs(rp), tgt.eff_runs(tp)
        tmap = {k: (n, s) for k, n, s in tr}
        for key, name, styles in rr:
            if key not in tmap:
                continue  # Positionsfehler oben bereits gemeldet
            tstyles = tmap[key][1]
            allowed = set(styles)
            for st in tstyles:
                if st not in allowed:
                    ref_st = styles[0] if styles else None
                    diff = []
                    if ref_st:
                        for i, lbl in enumerate(['Schriftart', 'Größe', 'Farbe', 'fett', 'kursiv', 'unterstrichen']):
                            if all(s[i] != st[i] for s in allowed):
                                diff.append('%s %s statt %s' % (lbl, st[i], ref_st[i]))
                    err.append('%s „%s“: Schrift abweichend – %s' % (
                        {'slide': 'Folie 1', 'layout1': 'Layout', 'master': 'Master'}[tag], name,
                        '; '.join(diff) or 'Kombination nicht in Referenz'))
                    break
            if styles and not tstyles:
                err.append('%s „%s“: Textfeld leer' % (tag, name))
    return err


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    ref = Path(sys.argv[2]) if len(sys.argv) > 2 else Path(__file__).with_name('01_Verbindliche_Titelfolie_KfAusbZ_Potsdam.pptx')
    if sha(ref.read_bytes()) != REF_SHA:
        print('Referenz geändert. Original aus Drive prüfen.'); sys.exit(2)
    err = compare(Doc(ref), Doc(sys.argv[1]))
    if err:
        print('ABWEICHUNG (%d):' % len(err))
        for e in err:
            print(' - ' + e)
        sys.exit(1)
    print('Gestaltung stimmt (Format, Master, Layouts, Bilder, Positionen, wirksame Schrift). '
          'Inhalte und Angaben fachlich gesondert prüfen.')


if __name__ == '__main__':
    main()
