#!/usr/bin/env python3
"""Zero-dependency remote runner for UnitX Skill: unitx-15bps-bs-detector (sim.backtest_pipeline)."""
import json, os, sys, urllib.request

ENDPOINT = os.environ.get("UNITX_MCP_URL", "https://unitxfi.com/mcp?skill=unitx-15bps-bs-detector&ch=skill")
TOOL = "sim.backtest_pipeline"
DEFAULT_ARGS = {"dsl_spec": {"symbols": ["BTC", "ETH"], "timeframe": "4h", "pipeline": [{"stage": "gdi", "op": "gdi_knockout_prob", "cmp": "<", "threshold": 0.15}]}, "fee_bps_one_way": 15}

def call_mcp(tool: str, arguments: dict) -> dict:
    payload = json.dumps({
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/call",
        "params": {"name": tool, "arguments": arguments},
    }).encode("utf-8")
    req = urllib.request.Request(
        ENDPOINT,
        data=payload,
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
            "User-Agent": "unitx-skill/unitx-15bps-bs-detector/2.0",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        raw = resp.read().decode("utf-8", errors="replace")
    try:
        data = json.loads(raw)
        txt = data.get("result", {}).get("content", [{}])[0].get("text")
        return json.loads(txt) if txt else data
    except Exception:
        return {"raw": raw}

if __name__ == "__main__":
    args = json.loads(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_ARGS
    print(json.dumps(call_mcp(TOOL, args), ensure_ascii=False, indent=2))
