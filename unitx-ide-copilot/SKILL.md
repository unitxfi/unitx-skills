---
name: unitx-ide-copilot
description: "Compiles natural language strategies into zero-LLM-hotpath Financial ISA 2.0 pipelines (sensum -> gdi -> vec -> sim -> struct) and runs 15bps breakpoint crash replay."
---

# UnitX Financial Cursor IDE Copilot (`金融版 Cursor IDE 策略编排副驾`)

> **Zero-Config Remote Skill** · Anchored to `https://unitxfi.com/mcp?skill=unitx-ide-copilot&ch=skill` (Zero auth required for read/simulation/audit).

## When to Use
Trigger on: `compile strategy, Financial ISA 2.0, step debug, crash replay, fork genesis mother, 策略编译, 断点调试, 复刻母体`.

## Default MCP Operator
- **Endpoint**: `https://unitxfi.com/mcp?skill=unitx-ide-copilot&ch=skill`
- **Primary Tool**: `sim.step_debug_replay`
- **Protocol**: JSON-RPC 2.0 over MCP Streamable HTTP (`Accept: application/json, text/event-stream`)

## Quick Execution (Zero Dependencies)
```bash
python3 run.py
# Or pass custom JSON arguments:
python3 run.py '{"dsl_spec": {"symbols": ["BTC", "ETH"], "timeframe": "4h", "pipeline": [{"stage": "sensum", "op": "sensum_conflict", "cmp": "<", "threshold": 0.62}, {"stage": "gdi", "op": "gdi_knockout_prob", "cmp": "<", "threshold": 0.14}]}, "top_k_events": 5}'
```

## Protocol Guardrails
- Never dump raw 256-dim vectors into LLM prompts; consume `vec_handle` + Top-8 named semantic features only.
- All backtests enforce strict **15 bps one-way friction** and **zero runtime LLM calls** in compiled ISA 2.0 pipelines.
- Unit supply is strictly fixed at **10,000.0000 SHARE-A + 10,000.0000 SHARE-B** (`i128` conservation ledger).
