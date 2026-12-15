#!/usr/bin/env python3
"""Einfache automatische QS-Prüfung für PPTX-Dateien (Phase 0.1, Ursprung: Subagent B, bereinigt).

Aufruf: python3 tools/pptx_qs_check.py <datei.pptx> [png-verzeichnis]
Prüft: Formen außerhalb der Folie, Schrift < 18 pt, Kontrast < 4,5:1 (nur gegen Weiß),
Bounding-Box-Überlappung, optional nicht-weiße Pixel am Bildrand (pdftoppm-PNGs slide-*.png).
Grenzen: geerbte Positionen/Farben aus Master/Layout werden nicht ausgewertet.
Exit-Code 1, wenn Befunde vorliegen.
"""
import glob
import sys

from pptx import Presentation


def _lum(c):
    def f(v):
        v /= 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = c
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def contrast(a, b):
    l1, l2 = sorted([_lum(a), _lum(b)], reverse=True)
    return (l1 + 0.05) / (l2 + 0.05)


def label(shape):
    return shape.text_frame.text[:25] if shape.has_text_frame else shape.name


def check(path, png_dir=None):
    findings = []
    p = Presentation(path)
    W, H = p.slide_width, p.slide_height
    for i, s in enumerate(p.slides, 1):
        shapes = [x for x in s.shapes if None not in (x.left, x.top, x.width, x.height)]
        for x in shapes:
            if x.left < 0 or x.top < 0 or x.left + x.width > W or x.top + x.height > H:
                findings.append(f"S{i} RAND: '{label(x)}' außerhalb der Folie")
            if not x.has_text_frame:
                continue
            for para in x.text_frame.paragraphs:
                for r in para.runs:
                    if r.font.size and r.font.size.pt < 18:
                        findings.append(f"S{i} SCHRIFT: '{label(x)}' {r.font.size.pt} pt < 18")
                    try:
                        c = r.font.color.rgb
                    except AttributeError:
                        c = None
                    if c is not None and contrast(tuple(c), (255, 255, 255)) < 4.5:
                        findings.append(f"S{i} KONTRAST: '{label(x)}' {contrast(tuple(c), (255, 255, 255)):.2f}:1 < 4,5 (gegen Weiß)")
        for a in range(len(shapes)):
            for b in range(a + 1, len(shapes)):
                A, B = shapes[a], shapes[b]
                if A.left < B.left + B.width and B.left < A.left + A.width and A.top < B.top + B.height and B.top < A.top + A.height:
                    findings.append(f"S{i} ÜBERLAPPUNG: '{label(A)[:15]}' / '{label(B)[:15]}' (Bounding-Box)")
    if png_dir:
        from PIL import Image
        for f in sorted(glob.glob(f"{png_dir}/slide-*.png")):
            im = Image.open(f).convert("L")
            w, h = im.size
            edge = [im.getpixel((w - 1, y)) for y in range(h)] + [im.getpixel((x, h - 1)) for x in range(w)]
            if min(edge) < 200:
                findings.append(f"{f}: PIXEL-RAND: Inhalt berührt Bildrand (rechts/unten)")
    return findings


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    res = check(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
    print("\n".join(res) if res else "Keine Befunde.")
    sys.exit(1 if res else 0)
