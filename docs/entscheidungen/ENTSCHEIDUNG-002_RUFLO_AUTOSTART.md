# ENTSCHEIDUNG-002 – Ruflo-Autostart in interaktiven Cloudsitzungen

| Feld | Wert |
|---|---|
| Kennung | ENTSCHEIDUNG-002 |
| Status | **verbindlich** |
| Datum | 2026-12-15 |
| Entscheider | Daniel (Projektverantwortlicher) |
| Quelle | Drive: `00 – Technische Einrichtung/PHASE_0.3_RUFLO_AUTOSTART.md` |
| Bezug | ENTSCHEIDUNG-001 (Ruflo verbindlich) bleibt unverändert gültig |

## Entscheidung
Genehmigt sind ausschließlich für `DanielL1980/Unterrichtswerkstatt`:
1. **Automatische Bereitstellung** der festgelegten Abhängigkeiten (Ruflo 3.88.0 aus `package-lock.json`) vor dem MCP-Start.
2. **Automatische Verbindungsfreigabe** ausschließlich für den geprüften Projektserver `claude-flow`.

Nicht genehmigt: pauschale Werkzeugfreigaben (`mcp__claude-flow__*`), `enableAllProjectMcpServers`,
globale Freigaben oder Installationen, Änderung anderer Projekte, Umgehung von Sicherheitsvorgaben.

## Technische Umsetzung
| Baustein | Inhalt |
|---|---|
| Cloudumgebung | persönliche Umgebung „Unterrichtswerkstatt“, Setup-Skript = `tools/setup.sh` (`npm ci` aus Lockdatei, Lock gegen Parallelläufe, Überspringen bei vorhandener Version 3.88.0; ohne Repository: isoliert in `/opt/uw-ruflo`) |
| `.mcp.json` | `claude-flow` startet über `tools/ruflo-mcp.sh` (lokales `node_modules/.bin/ruflo`, kein `npx`-Download) |
| `.claude/settings.json` | `"enabledMcpjsonServers": ["claude-flow"]` – projektbezogene Freigabe nur dieses Servers |

## Plattformgrenze (offizielle Doku, Claude Code 2.1.348)
`enabledMcpjsonServers` in der eingecheckten `.claude/settings.json` wird nur in einem **vertrauten**
Arbeitsordner angewendet; ein geklontes Repository kann seine Server nicht selbst freigeben.
Gilt ein Ordner als nicht vertraut, bleibt eine einmalige persönliche Bestätigung nötig.
