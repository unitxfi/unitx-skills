> **[⚡ Open UnitX Live Cockpit (Zero Install) → `https://unitxfi.com/app/#/cockpit?ch=github-skills`](https://unitxfi.com/app/#/cockpit?ch=github-skills)**

# UnitX Agent Skills (`unitx-skills` v3.0) — Hyperliquid, Polymarket, 15bps Backtesting & Cross-Market Quant

[![Install Skills](https://img.shields.io/badge/npx%20skills%20add-unitxfi%2Funitx--skills-brightgreen)](https://skills.sh/unitxfi/unitx-skills)
[![MCP Endpoint](https://img.shields.io/badge/MCP%20Streamable%20HTTP-unitxfi.com%2Fmcp-blue)](https://unitxfi.com/mcp)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://github.com/unitxfi/unitx-mcp/blob/main/LICENSE)

5 zero-dependency, zero-binary-download atomic AI Agent Skills anchored directly to **UnitX MCP (`https://unitxfi.com/mcp`, 66 live tools)**. Built for **Claude Code, Cursor, Codex, Antigravity, OpenClaw, Windsurf, Cline, and OKX Agentic Wallet** workflows.

- **Zero Login / Zero API Keys for Read & Diagnostics**: Wallet PnL/fee leak audits, 15bps real-friction strategy backtesting, flash-crash stress tests, Polymarket CLOB V2 mispricing scans, and Base B20 programmable stock proofs work immediately out of the box.
- **Strictly Non-Custodial Execution**: Live Hyperliquid protection uses L1 `approveAgent` keys that physically prohibit withdrawals; headless agent wallets (e.g. OKX Agentic Wallet) sign locally in 0.3s via gasless EIP-191 and launch pre-authenticated web sessions via 180s one-time Magic Links (`auth_create_web_handoff`) with zero browser extensions.

## One-Command Install

```bash
# Install all 5 atomic skills across Claude Code, Cursor, Codex, Antigravity, Cline & OpenClaw:
npx skills add unitxfi/unitx-skills

# Connect the remote UnitX Streamable HTTP MCP server (66 live operators):
claude mcp add --transport http unitx https://unitxfi.com/mcp
```

## Included Atomic Skills (v3.0.0)

| Skill Directory | Focus & High-Intent Triggers | Primary Zero-Auth MCP Operator |
| :--- | :--- | :--- |
| [`unitx-hyperliquid-liquidation-shield`](./unitx-hyperliquid-liquidation-shield/SKILL.md) | 90-day `0x` Hyperliquid wallet 6D loss/fee leak audit, liquidation cushion check, 24/7 two-phase breakeven profit-ratchet L1 stop-loss (`合约防爆仓 / 保本棘轮 / 钱包体检`) | `sense_audit_wallet`, `hl_guard_status` |
| [`unitx-crypto-strategy-backtester`](./unitx-crypto-strategy-backtester/SKILL.md) | Mandatory `>=15 bps` real-slippage crypto bot backtesting, crash-bar breakpoint replay, and Phi-GDI `CVaR(95%)` tail-risk stress tests (`量化回测 / AI 脚本验真 / 暴跌压测`) | `simulate_backtest_policy`, `gdi_stress_test` |
| [`unitx-polymarket-ev-radar`](./unitx-polymarket-ev-radar/SKILL.md) | Live Polymarket CLOB V2 L2 orderbooks, Black-Scholes `N(d2)` fair value vs odds, 0.25x Kelly sizing, combo correlation trap audit & Sensum rumor check (`预测市场套利 / 凯利算仓`) | `poly_scan_radar`, `poly_evaluate_bet` |
| [`unitx-cross-market-alpha-cockpit`](./unitx-cross-market-alpha-cockpit/SKILL.md) | 970+ cross-venue scanner (Hyperliquid perps, Base 0bps spot & B20 tokenized US stocks `NVDAc`/`TSLAc`/`AAPLc`, perp-hedged DeFi net yield) + Cockpit & Magic Link (`跨市场净收益 / 链上美股`) | `sense_pixel_universe`, `base_programmable_stock_portfolio` |
| [`unitx-builder-genesis-monetize`](./unitx-builder-genesis-monetize/SKILL.md) | Zero-approval EIP-712 Builder Code registration (30%–50% real `USDC` protocol fee rev-share) & Genesis 1,000 Pioneer Pass tracker (`AI Agent 变现 / Builder 分润`) | `econ_opportunity_board`, `econ_genesis_quest_board` |

## Machine Discovery
- **Remote MCP Endpoint**: `POST https://unitxfi.com/mcp`
- **Live Skills Manifest**: `https://unitxfi.com/skills/index.json`
- **Live Operator Catalog**: `https://unitxfi.com/api/v2/mcp/catalog`
- **LLMs Guide**: `https://unitxfi.com/llms.txt`

## Open-Source Runner & Public Hugging Face Benchmarks
- **Open-Source Split-Zone Python Runner (`unitx-fastbrain`)**: https://github.com/unitxfi/unitx-fastbrain
- **20-Scenario Crypto Flash Crash & DeFi Depeg Benchmark Dataset**: https://huggingface.co/datasets/UnitX/crypto-20-flash-crash-benchmark
- **15bps Real-Friction AI Trading Policy & Provenance Ledger**: https://huggingface.co/datasets/UnitX/llm-live-trading-arena-ledger

- **`unitx-python-strategy-ide-verifier`**: Zero-DSL Python `on_tick(ctx)` L1/L2/L3 `15bps` strategy verifier with autonomous `fix_hint` self-healing and UnitX Ultra-Low-Latency Cloud / Local Box launch.
