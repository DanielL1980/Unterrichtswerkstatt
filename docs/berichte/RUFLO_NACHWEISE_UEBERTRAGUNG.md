# Ruflo-Nachweise – Übertragung nach Google Drive

Datum: 2026-12-15 · Auftrag: `RUFLO_NACHWEISE.md` (Drive) · Quelle: Commit `28ad1d2`, `docs/berichte/phase_0.1_ruflo/`
Kein erneuter Agentenlauf, keine Installation, keine automatische Freigabe, kein Merge.

## Übertragene Dateien (Drive-Ordner `00 – Technische Einrichtung`)
| Datei | Bytes Git / Drive | SHA256 | Drive-ID | Rücklesen |
|---|---|---|---|---|
| ruflo_testpraesentation.pptx | 29951 / 29951 | `94da1e075328ff90b09d848cf9c02e76b9769bfc318f77d17652618a0e5c4005` | 1EmDo_O3aYaxUk7XdNvuDX6ztxk7mEhqr | identisch |
| PRUEFBERICHT.md | 3232 / 3232 | `9aed8e6e69ac618e1546c5976983edcc203e11beaabc4be4d8133695780fdf0d` | 1Dwg7WGgZHpVSqCPe-qRDLNk3WKs4tKa5 | identisch |
| WERKZEUGAUFRUFE.md | 24020 / 24020 | `244e320806d323e3a00bae5526562ae466d0fc786cf326a67f4def341d179d56` | 1gJltQn9yKa3QrIOJBl1aiBrpfQZXv6RH | identisch |
| ruflo_task_store_export.json | 5328 / 5328 | `33f2ddb9588fac5b62ff434f22d2fd7c02e709498a8e6499decffde8f7ef0f05` | 1UE7KGANMo05QAWuTAYsRVzub1UDLSxzy | identisch |

## Prüfung auf Zugangsdaten
- Suchmuster: api_key, secret, password, bearer, authorization, token, `sk-ant`, `ghp_`/`gho_`/`github_pat`, `AIza`, `-----BEGIN`, E-Mail-Adressen.
- Ergebnis: **keine Treffer**. Keine Schwärzung nötig; Dateien unverändert übertragen.
- PPTX-Metadaten: `lastModifiedBy = Steve Canny` – Standardwert der python-pptx-Vorlage, keine Projektdaten.

## Zählweise der Ruflo-Werkzeugaufrufe
`WERKZEUGAUFRUFE.md` enthält **29** Aufrufe `mcp__claude-flow__*`. Die Tabelle in `PHASE_0.1_RUFLO.md` ergibt nur 26, weil sie je Lauf nur die prägenden Aufrufe nannte.

| Lauf | Tabelle | Protokoll | Differenz |
|---|---|---|---|
| 1 Koordinator | 6 | 6 | – |
| 2 ersteller | 3 | 3 | – |
| 3 pruefer | 5 | 6 | 2. `task_update` (Markierung `failed`) fehlte |
| 4 pruefer (Retry 1) | 5 | 6 | 2. `task_update` (Markierung `failed`) fehlte |
| 5 pruefer (Retry 2) | 7 | 8 | 4. `task_status` fehlte (Tabelle nannte ×3) |
| **Summe** | **26** | **29** | 3 |

Nicht mitgezählt: `ToolSearch` (Laden der Werkzeugschemata) und native Werkzeuge (Bash, Read, Write).
Die Summe 29 im Bericht ist korrekt; die Tabellenzeilen waren unvollständig.
