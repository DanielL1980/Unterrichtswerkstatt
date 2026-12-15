#!/usr/bin/env python3
"""Extrahiert Werkzeugaufrufe und -ergebnisse aus `claude -p --output-format stream-json --verbose`.

Aufruf: python3 tools/claude_stream_toolcalls.py <lauf.jsonl> [maxlaenge]
"""
import json
import sys

n = int(sys.argv[2]) if len(sys.argv) > 2 else 300
for line in open(sys.argv[1], encoding="utf-8"):
    try:
        d = json.loads(line)
    except ValueError:
        continue
    msg = d.get("message") if isinstance(d.get("message"), dict) else {}
    content = msg.get("content") if isinstance(msg.get("content"), list) else []
    if d.get("type") == "assistant":
        for c in content:
            if c.get("type") == "tool_use":
                print("CALL", c["name"], json.dumps(c["input"], ensure_ascii=False)[:n])
    elif d.get("type") == "user":
        for c in content:
            if c.get("type") == "tool_result":
                x = c.get("content")
                x = x if isinstance(x, str) else json.dumps(x, ensure_ascii=False)
                print("  ->", "ERR" if c.get("is_error") else "OK ", x[:n].replace("\n", " "))
    elif d.get("type") == "result":
        print("RESULT", d.get("subtype"), "turns", d.get("num_turns"), "cost_usd", d.get("total_cost_usd"))
