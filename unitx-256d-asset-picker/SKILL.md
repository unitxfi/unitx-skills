---
name: unitx-256d-asset-picker
description: "Runs 1ms Subspace-Weighted Cosine search over UnitX AV256 (av256.v1) 256-dim vectors (128d finance + 128d GDI/Sensum latent) and returns compact vec_handle + Top-8 named drivers (Dual-Bus compliant)."
---

# UnitX AV256 256D Asset Picker (`AV256 256维双频资产检索器`)

> **Zero-Config Remote Skill** · Anchored to `https://unitxfi.com/mcp?skill=unitx-256d-asset-picker&ch=skill` (Zero auth required for read/simulation/audit).

## When to Use
Trigger on: `pick asset, find unit, pareto yield, AV256, 256d vector, similar regime, 选标的, 帕累托选基, 相似行情检索`.

## Default MCP Operator
- **Endpoint**: `https://unitxfi.com/mcp?skill=unitx-256d-asset-picker&ch=skill`
- **Primary Tool**: `vec.search_units`
- **Protocol**: JSON-RPC 2.0 over MCP Streamable HTTP (`Accept: application/json, text/event-stream`)

## Quick Execution (Zero Dependencies)
```bash
python3 run.py
# Or pass custom JSON arguments:
python3 run.py '{"weights": {"yield": 0.4, "safety": 0.4, "low_conflict": 0.2}, "min_executable_usdc": 100, "limit": 5}'
```

## Protocol Guardrails
- Never dump raw 256-dim vectors into LLM prompts; consume `vec_handle` + Top-8 named semantic features only.
- All backtests enforce strict **15 bps one-way friction** and **zero runtime LLM calls** in compiled ISA 2.0 pipelines.
- Unit supply is strictly fixed at **10,000.0000 SHARE-A + 10,000.0000 SHARE-B** (`i128` conservation ledger).
