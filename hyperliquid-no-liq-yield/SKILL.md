---
name: hyperliquid-no-liq-yield
description: "Scans UnitX SpotUnitVault A+B pair-merge parity opportunities gated by real executable orderbook depth (max_executable_usdc >= 100) and Φ-GDI risk-constrained optimal sizing."
---

# Hyperliquid No-Liquidation Yield Scanner (`Hyperliquid 零强平套利与生息扫描器`)

> **Zero-Config Remote Skill** · Anchored to `https://unitxfi.com/mcp?skill=hyperliquid-no-liq-yield&ch=skill` (Zero auth required for read/simulation/audit).

## When to Use
Trigger on: `hyperliquid yield, pair parity, arbitrage, no liquidation, SHARE-A SHARE-B merge, 无强平收益, 成对套利, 盘口深度`.

## Default MCP Operator
- **Endpoint**: `https://unitxfi.com/mcp?skill=hyperliquid-no-liq-yield&ch=skill`
- **Primary Tool**: `sense.pair_parity_scan`
- **Protocol**: JSON-RPC 2.0 over MCP Streamable HTTP (`Accept: application/json, text/event-stream`)

## Quick Execution (Zero Dependencies)
```bash
python3 run.py
# Or pass custom JSON arguments:
python3 run.py '{"min_executable_usdc": 100}'
```

## Protocol Guardrails
- Never dump raw 256-dim vectors into LLM prompts; consume `vec_handle` + Top-8 named semantic features only.
- All backtests enforce strict **15 bps one-way friction** and **zero runtime LLM calls** in compiled ISA 2.0 pipelines.
- Unit supply is strictly fixed at **10,000.0000 SHARE-A + 10,000.0000 SHARE-B** (`i128` conservation ledger).
