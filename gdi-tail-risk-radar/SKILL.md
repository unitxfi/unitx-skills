---
name: gdi-tail-risk-radar
description: "Calls UnitX Φ-GDI quantitative risk engine to compute multi-horizon P05/P50/P95 quantile cones, P(hit_knockout), and CVaR without requiring login or API keys."
---

# GDI Tail-Risk Radar (`Φ-GDI 尾部风险雷达`)

> **Zero-Config Remote Skill** · Anchored to `https://unitxfi.com/mcp?skill=gdi-tail-risk-radar&ch=skill` (Zero auth required for read/simulation/audit).

## When to Use
Trigger on: `tail risk, crash probability, knockout probability, CVaR, stress test, liquidation risk, GDI, 爆仓概率, 尾部风险, 压力测试`.

## Default MCP Operator
- **Endpoint**: `https://unitxfi.com/mcp?skill=gdi-tail-risk-radar&ch=skill`
- **Primary Tool**: `gdi.stress_test`
- **Protocol**: JSON-RPC 2.0 over MCP Streamable HTTP (`Accept: application/json, text/event-stream`)

## Quick Execution (Zero Dependencies)
```bash
python3 run.py
# Or pass custom JSON arguments:
python3 run.py '{"symbols": ["BTC", "ETH", "HYPE"], "knockout_threshold": 0.1}'
```

## Protocol Guardrails
- Never dump raw 256-dim vectors into LLM prompts; consume `vec_handle` + Top-8 named semantic features only.
- All backtests enforce strict **15 bps one-way friction** and **zero runtime LLM calls** in compiled ISA 2.0 pipelines.
- Unit supply is strictly fixed at **10,000.0000 SHARE-A + 10,000.0000 SHARE-B** (`i128` conservation ledger).
