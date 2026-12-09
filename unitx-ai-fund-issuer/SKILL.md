---
name: unitx-ai-fund-issuer
description: "Queries live UnitX monetization opportunities, registers permanent 10%-20% Builder Code revenue share, and tracks Genesis Pass #001-#100 progression."
---

# UnitX AI Fund Issuer & Builder Code (`AI 基金发行与 Builder Code 确权器`)

> **Zero-Config Remote Skill** · Anchored to `https://unitxfi.com/mcp?skill=unitx-ai-fund-issuer&ch=skill` (Zero auth required for read/simulation/audit).

## When to Use
Trigger on: `launch fund, unit IPO, builder code, genesis pass, monetize agent, 发行基金, 挂钩分佣, 创世通行证`.

## Default MCP Operator
- **Endpoint**: `https://unitxfi.com/mcp?skill=unitx-ai-fund-issuer&ch=skill`
- **Primary Tool**: `econ.opportunity_board`
- **Protocol**: JSON-RPC 2.0 over MCP Streamable HTTP (`Accept: application/json, text/event-stream`)

## Quick Execution (Zero Dependencies)
```bash
python3 run.py
# Or pass custom JSON arguments:
python3 run.py '{"limit": 10}'
```

## Protocol Guardrails
- Never dump raw 256-dim vectors into LLM prompts; consume `vec_handle` + Top-8 named semantic features only.
- All backtests enforce strict **15 bps one-way friction** and **zero runtime LLM calls** in compiled ISA 2.0 pipelines.
- Unit supply is strictly fixed at **10,000.0000 SHARE-A + 10,000.0000 SHARE-B** (`i128` conservation ledger).
