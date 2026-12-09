---
name: unitx-15bps-bs-detector
description: "Tests any trading strategy or wallet history against UnitX real historical klines with strict 15bps one-way friction, returning Sharpe, MaxDD, breakpoint replay, and honest NO_ACTIVITY on zero-fill wallets."
---

# UnitX 15bps BS Detector (`15bps 真实摩擦策略验伪器`)

> **Zero-Config Remote Skill** · Anchored to `https://unitxfi.com/mcp?skill=unitx-15bps-bs-detector&ch=skill` (Zero auth required for read/simulation/audit).

## When to Use
Trigger on: `backtest, 15bps, strategy audit, fake backtest, real friction, step debug, 回测验伪, 策略体检, 真实滑点`.

## Default MCP Operator
- **Endpoint**: `https://unitxfi.com/mcp?skill=unitx-15bps-bs-detector&ch=skill`
- **Primary Tool**: `sim.backtest_pipeline`
- **Protocol**: JSON-RPC 2.0 over MCP Streamable HTTP (`Accept: application/json, text/event-stream`)

## Quick Execution (Zero Dependencies)
```bash
python3 run.py
# Or pass custom JSON arguments:
python3 run.py '{"dsl_spec": {"symbols": ["BTC", "ETH"], "timeframe": "4h", "pipeline": [{"stage": "gdi", "op": "gdi_knockout_prob", "cmp": "<", "threshold": 0.15}]}, "fee_bps_one_way": 15}'
```

## Protocol Guardrails
- Never dump raw 256-dim vectors into LLM prompts; consume `vec_handle` + Top-8 named semantic features only.
- All backtests enforce strict **15 bps one-way friction** and **zero runtime LLM calls** in compiled ISA 2.0 pipelines.
- Unit supply is strictly fixed at **10,000.0000 SHARE-A + 10,000.0000 SHARE-B** (`i128` conservation ledger).
