# Ruflo-Integration in Claude Code

Stand: 2026-12-15 · Ruflo 3.88.0 · Claude Code 2.1.347

## Komponenten im Repository
| Datei | Zweck |
|---|---|
| `package.json`, `package-lock.json` | `ruflo` 3.88.0 exakt gepinnt (devDependency), reproduzierbar mit `npm ci` |
| `.mcp.json` | Projekt-MCP-Server `claude-flow` → `npx -y ruflo@3.88.0 mcp start` |
| `.gitignore` | `node_modules/`, Ruflo-Laufzeitdaten (`.claude-flow/`, `.swarm/`) |

Bewusst **nicht** übernommen (Prinzip „nur erforderliche Komponenten“):
- `ruflo init` (würde `CLAUDE.md` und `~/.claude/CLAUDE.md` ändern, Plugins installieren, Statusline/Hooks/Permissions setzen).
- Ruflo-Hooks: für MCP-Koordination nicht erforderlich.
- `permissions.allow: mcp__claude-flow__*` (Rechteausweitung auf 400 Werkzeuge).
- Automatische Freigabe des MCP-Servers (`enabledMcpjsonServers`) und SessionStart-Hook mit `npm ci`: Wurden von der Sicherheitsprüfung dieser Sitzung blockiert und nicht angelegt.

## Neue Cloud-Sitzung – Ablauf
1. `npm ci --no-audit --no-fund` (≈ 45 s, 625 Pakete, ≈ 1,5 GB).
2. Claude Code meldet den Projekt-MCP-Server `claude-flow` als „Pending approval“ → einmalig bestätigen.
3. Prüfen: Werkzeug `mcp__claude-flow__task_summary` aufrufen.
4. Headless ohne Bestätigung: `claude -p "<auftrag>" --mcp-config .mcp.json --strict-mcp-config --allowedTools "mcp__claude-flow__task_list,..."`.

## Nachweis
Siehe `docs/berichte/phase_0.1_ruflo/` (Werkzeugaufrufe, Ruflo-Aufgabenexport, Ergebnisdatei, Prüfbericht).
