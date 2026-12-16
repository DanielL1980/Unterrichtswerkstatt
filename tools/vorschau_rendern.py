"""vorschau_rendern.py – technische Vorschau aller Folien mit Kennzeichnung der Ersatzschriften (ENTSCHEIDUNG-005).

Aufruf: python3 tools/vorschau_rendern.py Unterricht.pptx AUSGABEORDNER [dpi]

Rendert mit LibreOffice; die PPTX wird nicht verändert. Unter jedes Folienbild – außerhalb der Folie –
wird eine Hinweisleiste gesetzt: Foliennummer, in der PPTX verwendete, aber nicht installierte Schriften
und deren tatsächlich gerenderter Ersatz (aus pdffonts, je Seite), Hinweis auf Sichtprüfung in PowerPoint.
Ausgabe: folie_NN.png je Folie und vorschau.json mit den Schriftbefunden.
"""
import json, re, subprocess, sys, tempfile, zipfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ZULAESSIG = {'BundesSans Office': 'Inter'}  # ENTSCHEIDUNG-005: einziger zulässiger Vorschau-Ersatz
key = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())


def pptx_fonts(pptx):
    fonts = set()
    with zipfile.ZipFile(pptx) as z:
        for n in z.namelist():
            if re.match(r'ppt/(slides|slideLayouts|slideMasters)/[^/]+\.xml$', n):
                fonts |= set(re.findall(r'<a:latin typeface="([^"+][^"]*)"', z.read(n).decode('utf-8', 'replace')))
    return fonts


def installed(font):
    out = subprocess.run(['fc-list', ':family=%s' % font, 'family'], capture_output=True, text=True).stdout
    return bool(out.strip())


def page_fonts(pdf, page):
    out = subprocess.run(['pdffonts', '-f', str(page), '-l', str(page), str(pdf)], capture_output=True, text=True).stdout
    return {re.sub(r'^[A-Z]{6}\+', '', l.split()[0]).split('-')[0] for l in out.splitlines()[2:] if l.strip()}


def main():
    pptx, out = Path(sys.argv[1]), Path(sys.argv[2])
    dpi = int(sys.argv[3]) if len(sys.argv) > 3 else 80
    out.mkdir(parents=True, exist_ok=True)
    used = pptx_fonts(pptx)
    missing = sorted(f for f in used if not installed(f))
    subst = {f: subprocess.run(['fc-match', '-f', '%{family[0]}', f], capture_output=True, text=True).stdout for f in missing}
    with tempfile.TemporaryDirectory() as td:
        subprocess.run(['soffice', '--headless', '--convert-to', 'pdf', '--outdir', td, str(pptx)], capture_output=True, timeout=600)
        pdf = Path(td) / (pptx.stem + '.pdf')
        n = int(re.search(r'Pages:\s+(\d+)', subprocess.run(['pdfinfo', str(pdf)], capture_output=True, text=True).stdout).group(1))
        subprocess.run(['pdftoppm', '-r', str(dpi), '-png', str(pdf), str(Path(td) / 'f')], check=True)
        pngs = sorted(Path(td).glob('f-*.png'))
        report = {'pptx': pptx.name, 'pptx_schriften': sorted(used), 'nicht_installiert': missing, 'ersatz': subst, 'folien': []}
        try:
            fnt = ImageFont.truetype(subprocess.run(['fc-match', '-f', '%{file}', 'DejaVu Sans'], capture_output=True, text=True).stdout, 14)
        except OSError:
            fnt = ImageFont.load_default()
        for i, png in enumerate(pngs, 1):
            rendered = page_fonts(pdf, i)
            hits = [(f, s) for f, s in subst.items() if key(s) in {key(r) for r in rendered}]
            unzul = [(f, s) for f, s in hits if ZULAESSIG.get(f) != s]
            im = Image.open(png).convert('RGB')
            lines = ['Folie %d – TECHNISCHE VORSCHAU (LibreOffice), nicht zur Freigabe. Sichtprüfung in PowerPoint.' % i]
            if hits:
                lines.append('Ersatzschrift nur in der Vorschau: ' + '; '.join('%s → %s' % h for h in hits) + ' – PPTX unverändert.')
            else:
                lines.append('Keine Ersatzschrift auf dieser Folie erkannt.')
            if unzul:
                lines.append('ACHTUNG: nicht zulässiger Ersatz: ' + '; '.join('%s → %s' % h for h in unzul))
            strip = 10 + 20 * len(lines)
            canvas = Image.new('RGB', (im.width, im.height + strip), (255, 236, 160) if hits else (225, 235, 225))
            canvas.paste(im, (0, 0))
            d = ImageDraw.Draw(canvas)
            for k, t in enumerate(lines):
                d.text((8, im.height + 6 + 20 * k), t, fill=(150, 0, 0) if t.startswith('ACHTUNG') else (0, 0, 0), font=fnt)
            target = out / ('folie_%02d.png' % i)
            canvas.save(target)
            report['folien'].append({'folie': i, 'gerenderte_schriften': sorted(rendered), 'ersatz': hits, 'unzulaessig': unzul})
    (out / 'vorschau.json').write_text(json.dumps(report, ensure_ascii=False, indent=2))
    print(json.dumps({'folien': len(report['folien']), 'ersatz': subst}, ensure_ascii=False))


if __name__ == '__main__':
    main()
