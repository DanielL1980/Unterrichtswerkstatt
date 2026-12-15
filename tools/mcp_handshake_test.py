#!/usr/bin/env python3
"""Startet einen stdio-MCP-Server aus .mcp.json und prüft Handshake + einen Ruflo-Aufruf.

Aufruf: python3 tools/mcp_handshake_test.py <projektverzeichnis> [server=claude-flow] [timeout_s=120]
Ausgabe: Zeit bis initialize-Antwort, Anzahl Werkzeuge, Ergebnis task_summary.
"""
import json
import os
import re
import subprocess
import sys
import threading
import time

root = os.path.abspath(sys.argv[1])
name = sys.argv[2] if len(sys.argv) > 2 else "claude-flow"
limit = float(sys.argv[3]) if len(sys.argv) > 3 else 120.0
cfg = json.load(open(os.path.join(root, ".mcp.json"), encoding="utf-8"))["mcpServers"][name]
env = dict(os.environ, CLAUDE_PROJECT_DIR=root, **cfg.get("env", {}))


def expand(s):
    return re.sub(r"\$\{(\w+)(?::-([^}]*))?\}", lambda m: env.get(m.group(1), m.group(2) or ""), s)


cmd = [expand(cfg["command"])] + [expand(a) for a in cfg.get("args", [])]
t0 = time.time()
p = subprocess.Popen(cmd, cwd=root, env=env, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                     stderr=open(os.path.join(os.environ.get("TMPDIR", "/tmp"), "uw-mcp-handshake.log"), "w"), text=True)
lines = []
threading.Thread(target=lambda: [lines.append(l) for l in p.stdout], daemon=True).start()


def call(i, method, params):
    p.stdin.write(json.dumps({"jsonrpc": "2.0", "id": i, "method": method, "params": params}) + "\n")
    p.stdin.flush()
    while time.time() - t0 < limit:
        for l in list(lines):
            try:
                d = json.loads(l)
            except ValueError:
                continue
            if d.get("id") == i:
                return d
        if p.poll() is not None:
            sys.exit(f"FAIL Server beendet (Code {p.returncode})")
        time.sleep(0.05)
    sys.exit(f"FAIL Timeout {limit}s bei {method}")


print("CMD", " ".join(cmd))
r = call(1, "initialize", {"protocolVersion": "2025-06-18", "capabilities": {},
                           "clientInfo": {"name": "uw-test", "version": "1"}})
print(f"initialize OK nach {time.time() - t0:.1f}s:", r["result"].get("serverInfo"))
p.stdin.write(json.dumps({"jsonrpc": "2.0", "method": "notifications/initialized"}) + "\n")
p.stdin.flush()
r = call(2, "tools/list", {})
print("tools/list:", len(r["result"]["tools"]), "Werkzeuge")
r = call(3, "tools/call", {"name": "task_summary", "arguments": {}})
if "result" not in r:
    sys.exit(f"FAIL task_summary: {json.dumps(r.get('error'), ensure_ascii=False)[:300]}")
print("task_summary:", r["result"]["content"][0]["text"].replace("\n", " "))
print(f"GESAMT OK {time.time() - t0:.1f}s")
p.terminate()
