---
name: agent-wallet-liquidation-shield
description: "Audits any EVM/Hyperliquid wallet address (honest NO_ACTIVITY when 0 fills) and recommends zero-liquidation SHARE-B / uAnchor / SHARE-A structured allocations via AV256."
---

# Agent Wallet Liquidation Shield (`Agent 钱包爆仓护盾与配置顾问`)

> **Zero-Config Remote Skill** · Anchored to `https://unitxfi.com/mcp?skill=agent-wallet-liquidation-shield&ch=skill` (Zero auth required for read/simulation/audit).

## When to Use
Trigger on: `wallet audit, liquidation shield, idle USDC, treasury allocation, agent wallet, 钱包诊断, 防爆仓, 闲置资金配置`.

## Default MCP Operator
- **Endpoint**: `https://unitxfi.com/mcp?skill=agent-wallet-liquidation-shield&ch=skill`
- **Primary Tool**: `vec.recommend_for_wallet`
- **Protocol**: JSON-RPC 2.0 over MCP Streamable HTTP (`Accept: application/json, text/event-stream`)

## Quick Execution (Zero Dependencies)
```bash
python3 run.py
# Or pass custom JSON arguments:
python3 run.py '{"wallet_address": "0x000000000000000000000000000000000000dEaD", "risk_profile": "balanced"}'
```

## Protocol Guardrails
- Never dump raw 256-dim vectors into LLM prompts; consume `vec_handle` + Top-8 named semantic features only.
- All backtests enforce strict **15 bps one-way friction** and **zero runtime LLM calls** in compiled ISA 2.0 pipelines.
- Unit supply is strictly fixed at **10,000.0000 SHARE-A + 10,000.0000 SHARE-B** (`i128` conservation ledger).
