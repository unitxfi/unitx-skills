---
name: sensum-pit-factcheck
description: "Queries Sensum point-in-time truth field calibrated with Φ-GDI, returning conflict_entropy, risk light, truth_vec_handle, and auditable evidence_ids."
---

# Sensum PIT Fact-Check (`Sensum PIT 冲突熵与新闻事实核查器`)

> **Zero-Config Remote Skill** · Anchored to `https://unitxfi.com/mcp?skill=sensum-pit-factcheck&ch=skill` (Zero auth required for read/simulation/audit).

## When to Use
Trigger on: `fact check, conflict entropy, crypto news truth, Sensum, Sensum, PIT evidence, 事实核查, 冲突熵, Sensum 真值场`.

## Default MCP Operator
- **Endpoint**: `https://unitxfi.com/mcp?skill=sensum-pit-factcheck&ch=skill`
- **Primary Tool**: `sensum.query_truth`
- **Protocol**: JSON-RPC 2.0 over MCP Streamable HTTP (`Accept: application/json, text/event-stream`)

## Quick Execution (Zero Dependencies)
```bash
python3 run.py
# Or pass custom JSON arguments:
python3 run.py '{"assets": ["BTC", "ETH", "HYPE"], "tau_max": 24, "include_evidence": true}'
```

## Protocol Guardrails
- Never dump raw 256-dim vectors into LLM prompts; consume `vec_handle` + Top-8 named semantic features only.
- All backtests enforce strict **15 bps one-way friction** and **zero runtime LLM calls** in compiled ISA 2.0 pipelines.
- Unit supply is strictly fixed at **10,000.0000 SHARE-A + 10,000.0000 SHARE-B** (`i128` conservation ledger).
