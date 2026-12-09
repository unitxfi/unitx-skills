# UnitX External Agent Skills (`unitx-skills` v2.0)

8 standalone, zero-dependency external skills anchored directly to UnitX MCP Streamable HTTP (`https://unitxfi.com/mcp?skill=<id>&ch=skill`). Compatible with Claude Code, Cursor, OpenClaw, Codex, and Antigravity.

| Skill ID | 中文名称 | Primary MCP Tool | Remote Endpoint |
| --- | --- | --- | --- |
| `gdi-tail-risk-radar` | Φ-GDI 尾部风险雷达 | `gdi.stress_test` | `https://unitxfi.com/mcp?skill=gdi-tail-risk-radar&ch=skill` |
| `unitx-15bps-bs-detector` | 15bps 真实摩擦策略验伪器 | `sim.backtest_pipeline` | `https://unitxfi.com/mcp?skill=unitx-15bps-bs-detector&ch=skill` |
| `unitx-256d-asset-picker` | AV256 256维双频资产检索器 | `vec.search_units` | `https://unitxfi.com/mcp?skill=unitx-256d-asset-picker&ch=skill` |
| `agent-wallet-liquidation-shield` | Agent 钱包爆仓护盾与配置顾问 | `vec.recommend_for_wallet` | `https://unitxfi.com/mcp?skill=agent-wallet-liquidation-shield&ch=skill` |
| `hyperliquid-no-liq-yield` | Hyperliquid 零强平套利与生息扫描器 | `sense.pair_parity_scan` | `https://unitxfi.com/mcp?skill=hyperliquid-no-liq-yield&ch=skill` |
| `unitx-ai-fund-issuer` | AI 基金发行与 Builder Code 确权器 | `econ.opportunity_board` | `https://unitxfi.com/mcp?skill=unitx-ai-fund-issuer&ch=skill` |
| `unitx-ide-copilot` | 金融版 Cursor IDE 策略编排副驾 | `sim.step_debug_replay` | `https://unitxfi.com/mcp?skill=unitx-ide-copilot&ch=skill` |
| `sensum-pit-factcheck` | Sensum PIT 冲突熵与新闻事实核查器 | `sensum.query_truth` | `https://unitxfi.com/mcp?skill=sensum-pit-factcheck&ch=skill` |

## Usage
```bash
python3 packages/unitx-skills/gdi-tail-risk-radar/run.py
python3 packages/unitx-skills/unitx-256d-asset-picker/run.py
```
