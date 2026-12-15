# TEST-ENTSCHEIDUNG-001

| Feld | Wert |
|---|---|
| Kennung | TEST-ENTSCHEIDUNG-001 |
| Status | Test – keine fachliche Gültigkeit |
| Datum | 2026-12-15 |
| Phase | 0.1 – Infrastrukturtest |
| Branch | `claude/funny-heisenberg-q3tu92` |

## Zweck
Nachweis, dass eine im Repository versionierte Entscheidung in einer späteren,
unabhängigen Cloud-Sitzung wiedergefunden werden kann.

## Testinhalt
„Projektentscheidungen werden als Markdown-Dateien unter `docs/entscheidungen/`
mit eindeutiger Kennung abgelegt.“

## Prüfanweisung für eine spätere Sitzung
```bash
git fetch origin claude/funny-heisenberg-q3tu92
git show FETCH_HEAD:docs/entscheidungen/TEST-ENTSCHEIDUNG-001.md
# alternativ nach Merge in main:
grep -r "TEST-ENTSCHEIDUNG-001" docs/
```
Hinweis: Neue Sitzungen klonen den Standardbranch `main`. Ohne Merge ist die Datei
nur über den Arbeitsbranch auffindbar.
