"""Phase 1 – Gegenprüfung der verbindlichen Titelfolie (nur Testkopien, keine Unterrichtsdateien).

Aufruf: python3 tools/titelfolie_gegenpruefung.py REFERENZ.pptx PRUEFPROGRAMM.py AUSGABEORDNER

Erzeugt im Ausgabeordner (außerhalb des Repositorys verwenden):
  T1_kopie_unveraendert.pptx   – Bytekopie der Referenz
  T2_kopie_angepasst.pptx      – nur Texte für Thema, Klasse/Dauer, Quellen, Leitung geändert
  T3_gegenprobe_ohne_lkw.pptx  – Lkw-Bild (Folie 1) entfernt
  T4_gegenprobe_ohne_wappen.pptx – Wappen (Master) entfernt
und ruft für jede Kopie das Prüfprogramm mit der Referenz auf. Ergebnis als JSON auf stdout.
"""
import hashlib, json, shutil, subprocess, sys
from pathlib import Path
from pptx import Presentation

ref, checker, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
out.mkdir(parents=True, exist_ok=True)
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()

TEST = {  # deutlich markierte Testwerte, kein Unterrichtsinhalt
    "Text 0": "TESTTHEMA",
    "Text 3": "TEST-Untertitel",
    "Text 1": "Theoretischer Unterricht – TEST C/CE · 90 Minuten",
    "Textfeld 8": "Quellen: \t- TESTQUELLE A\t- TESTQUELLE B",
    "Textfeld 9": "Leitung: TESTLEITUNG",
}

def set_text(shape, text):
    runs = [r for p in shape.text_frame.paragraphs for r in p.runs]
    runs[0].text = text           # Formatierung des ersten Laufs bleibt
    for r in runs[1:]:
        r._r.getparent().remove(r._r)

def remove_shape(shapes, name):
    sh = next(s for s in shapes if s.name == name)
    sh._element.getparent().remove(sh._element)

cases = {}
t1 = out / "T1_kopie_unveraendert.pptx"; shutil.copyfile(ref, t1); cases["T1"] = t1

p = Presentation(ref)
for s in p.slides[0].shapes:
    if s.name in TEST: set_text(s, TEST[s.name])
t2 = out / "T2_kopie_angepasst.pptx"; p.save(t2); cases["T2"] = t2

p = Presentation(ref); remove_shape(p.slides[0].shapes, "Image 0")
t3 = out / "T3_gegenprobe_ohne_lkw.pptx"; p.save(t3); cases["T3"] = t3

p = Presentation(ref); remove_shape(p.slide_masters[0].shapes, "Grafik 9")
t4 = out / "T4_gegenprobe_ohne_wappen.pptx"; p.save(t4); cases["T4"] = t4

result = {"referenz_sha256": sha(ref), "pruefprogramm_sha256": sha(checker), "faelle": {}}
for key, f in cases.items():
    r = subprocess.run([sys.executable, str(checker), str(f), str(ref)], capture_output=True, text=True)
    result["faelle"][key] = {"datei": f.name, "sha256": sha(f), "exit": r.returncode,
                             "ausgabe": (r.stdout + r.stderr).strip()}
print(json.dumps(result, ensure_ascii=False, indent=2))
