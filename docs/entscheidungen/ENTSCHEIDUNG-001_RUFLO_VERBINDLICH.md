# ENTSCHEIDUNG-001 – Ruflo ist das verbindliche Agentensystem

| Feld | Wert |
|---|---|
| Kennung | ENTSCHEIDUNG-001 |
| Status | **verbindlich** |
| Datum | 2026-12-15 |
| Entscheider | Daniel (Projektverantwortlicher) |
| Quelle | Drive: `00 – Technische Einrichtung/PHASE_0.1_PRUEFUNG_UND_AUFTRAG.md` |

## Entscheidung
- Ruflo ist das verbindliche Agentensystem der Unterrichtswerkstatt 3.0.
- Die Empfehlung aus `docs/AGENTENTEST_PHASE_0_1.md` (Ruflo zurückstellen, nur native Subagenten) ist **aufgehoben**. Der Bericht bleibt als historischer Befund erhalten.
- Keine Architekturänderung ohne Daniels ausdrückliche Entscheidung.
- Keine automatische Umstellung auf ein anderes Agentensystem, auch nicht bei technischen Sperren.

## Technische Umsetzung (Stand Phase 0.1)
- Version: `ruflo` 3.88.0, exakt gepinnt in `package.json` / `package-lock.json`.
- Einbindung: projektlokaler MCP-Server `claude-flow` in `.mcp.json` (`npx -y ruflo@3.88.0 mcp start`).
- Keine Ruflo-Hooks, keine globalen Änderungen, keine Rechteausweitung, keine Zugangsdaten.
- Laufzeitdaten (`.claude-flow/`, `.swarm/`) werden nicht versioniert.
