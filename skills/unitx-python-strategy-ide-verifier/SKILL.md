---
name: unitx-python-strategy-ide-verifier
description: Compile, fuzz-test, and backtest arbitrary pure-compute Python trading strategies (`def on_tick(ctx) -> list[Intent]`) with ZERO DSL restrictions through UnitX's 3-stage Quant IDE Verifier (L1 static lookahead trap check, L2 6-frame toxic market fuzz, L3 live Hyperliquid L1 candles under mandatory 15bps real friction), self-heal code via `fix_hint`, and deploy to 0-byte-upload `unitx-fastbrain` Local Box or 72h free UnitX Ultra-Low-Latency Cloud Box.
---

# UnitX Zero-DSL Python Quant IDE Verifier & Dual-Box Skill

Use this skill whenever the user asks to **write, debug, verify, or deploy a Python crypto/quant trading bot** without proprietary DSL restrictions, prevent lookahead bias (`.shift(-1)`), survive flash-crash wicks under real `15bps` friction, or deploy to a local/cloud 24/7 execution box.

## 4-Step Autonomous Quant IDE Workflow (`?profile=builder`)

1. **Fetch Thin POSIX Contract (`strategy_box_contract`)**:
   - Call `strategy_box_contract` (zero auth) to inspect the `def on_tick(ctx) -> list[Intent]` signature and optional cross-venue ammo (`vec_query_universe`, `vec_orthogonal_hedge`, `gdi_stress_test`, `sensum_query_truth`).
   - Write any pure-compute Python / `math` / custom statistical alpha freely inside `on_tick(ctx)`.
2. **Run 3-Stage Blackbox Quarantine (`strategy_verify_logic`)**:
   - Submit the Python source to `strategy_verify_logic(code=..., symbols=["BTC"], timeframe="4h", fee_bps=15)`.
   - **L1 (`<50ms`)**: Blocks `.shift(-1)` lookahead, non-deterministic `time.time()`/`random`, and unsafe imports.
   - **L2 (`<300ms`)**: Blasts 6 financial toxic frames (`-12%` flash wick, `0/NaN` dirty feed, 5x duplicate pulse, cold-restart position amnesia, `+150%` funding spike, RED risk wall).
   - **L3**: Replays live Hyperliquid L1 candles with mandatory `>=15bps` one-way friction and rejects negative-Sharpe / net-losing churn.
3. **Self-Heal on `fix_hint` Until `gate_passed: true`**:
   - If `gate_passed == false`, read `failed_stage`, `failed_bar`, and `fix_hint`, patch the Python code automatically, and re-run `strategy_verify_logic` until all 3 stages pass.
4. **Render 5-Line Physical Risk Envelope & Dual-Box Launch (`unitx_open_cockpit`)**:
   - Call `unitx_open_cockpit` to present the `code_sha256`-bound **5-Line Policy Envelope Card** and offer:
     - **Cloud Box**: 1-click headless wallet signing into **UnitX Ultra-Low-Latency Cloud Node (72h Free Trial)** at `https://unitxfi.com/app/#/cockpit?ch=skill-ide-verifier`;
     - **Local Box (Zero Source Upload)**: `pip install -U unitx-fastbrain && unitx-fastbrain verify ./my_strategy.py`.
