"""pruefe_unterricht.py – Gesamtprüfung vor Übergabe (ENTSCHEIDUNG-003/-004/-005).

Aufruf: python3 tools/pruefe_unterricht.py Unterricht.pptx quellen.json Referenz.pptx

Führt nacheinander aus und meldet jedes Ergebnis:
  1. pruefe_titelfolie_v2.py   – Gestaltung, Master, Layouts, Bilder, Originalschriften in der PPTX
  2. pruefe_quellenfeld.py     – höchstens 3 Titelzeilen, kein Überlauf, keine Überdeckung
  3. pruefe_quellenverzeichnis.py – nur Hauptquellen auf dem Titel, vollständiges Schlussverzeichnis
Exit 0 nur, wenn alle drei bestehen. Ersetzt nicht die Sichtprüfung in PowerPoint und keine Freigabe.
"""
import json, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def run(script, *args):
    r = subprocess.run([sys.executable, str(HERE / script), *map(str, args)], capture_output=True, text=True)
    return r.returncode, (r.stdout + r.stderr).strip()


def main():
    pptx, manifest, ref = sys.argv[1:4]
    res = {
        'gestaltung_v2': run('pruefe_titelfolie_v2.py', pptx, ref),
        'quellenfeld': run('pruefe_quellenfeld.py', pptx),
        'quellenverzeichnis': run('pruefe_quellenverzeichnis.py', pptx, manifest),
    }
    ok = all(code == 0 for code, _ in res.values())
    for k, (code, out) in res.items():
        print('[%s] %s – %s' % ('OK' if code == 0 else 'FEHLER', k, out.replace('\n', ' ')))
    print('GESAMT: %s (keine Freigabe – Sichtprüfung in PowerPoint durch Daniel)' % ('bestanden' if ok else 'NICHT bestanden'))
    if '--json' in sys.argv:
        print(json.dumps({k: {'exit': c, 'ausgabe': o} for k, (c, o) in res.items()}, ensure_ascii=False))
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
