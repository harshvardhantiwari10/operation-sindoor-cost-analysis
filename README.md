# 🇮🇳 Operation Sindoor — Military Cost Analysis Agent

> **Built on [huggingface/ml-intern](https://github.com/huggingface/ml-intern) architecture** · Powered by Anthropic Claude Sonnet 4

A full agentic analysis pipeline that dissects the **financial and strategic cost** of Operation Sindoor (May 7–10, 2025) — India's 88-hour precision strike campaign against Pakistan. The agent uses the `huggingface/ml-intern` tool-calling architecture to autonomously query, compare, and analyze military expenditure data sourced from think tanks and open-source intelligence.

---

## 📊 Key Findings

| Metric | India 🇮🇳 | Pakistan 🇵🇰 |
|--------|-----------|-------------|
| **Total Cost** | $407.75M | $1.5B – $3.36B |
| **Weapons Expended** | $197.6M | $165.4M |
| **Assets Lost** | $300M (3 aircraft) | $1.799B+ |
| **Cost as % of GDP** | 0.010% | 0.405% |
| **GDP-relative impact** | Negligible | Body blow (IMF-dependent) |
| **Missiles intercepted** | 0 (all reached targets) | 12/12 (all intercepted) |
| **Airbases struck** | 0 | 11 (still repairing May 2026) |

**Pakistan paid 3.7× more in absolute terms and 40× more relative to GDP.**

---

## 🏗️ Architecture (huggingface/ml-intern pattern)

```
operation_sindoor/
├── agent/
│   ├── agent_loop.py        # Agentic loop (ContextManager, ToolRouter, DoomLoopDetector)
│   └── core/
│       └── tools.py         # ToolSpec definitions + async handlers
├── data/
│   └── sindoor_data.py      # Scraped & sourced conflict cost data
├── outputs/
│   └── sindoor_dashboard.html  # Interactive LinkedIn showcase dashboard
├── pyproject.toml           # ml-intern-style project config
└── README.md
```

The architecture directly mirrors `huggingface/ml-intern`:
- **ContextManager** — multi-turn message history for the LLM
- **ToolRouter** — dispatches LLM tool calls to async Python handlers
- **DoomLoopDetector** — prevents the agent from repeating identical tool calls
- **Agentic Loop** — up to 20 iterations, streaming LLM output, tool execution
- **ToolSpec** — JSON Schema tool definitions in Anthropic function-calling format

---

## 🚀 Quick Start

```bash
git clone <your-repo>
cd operation_sindoor

# Install dependencies
pip install -e .

# Add your Anthropic API key
echo "ANTHROPIC_API_KEY=sk-ant-..." > .env

# Run the agent (interactive)
python agent/agent_loop.py

# Run with a specific query (headless)
python agent/agent_loop.py --query "What was Pakistan's total loss and how does it compare to GDP?"

# Open the dashboard
open outputs/sindoor_dashboard.html
```

---

## 🛠️ Available Tools

The agent has 5 tools registered in `ToolRouter`:

| Tool | Description |
|------|-------------|
| `get_weapons_data(side)` | Weapons + munitions data for India or Pakistan |
| `get_losses_data(side)` | Military assets lost per side |
| `cost_comparison(metric)` | Compare on total / weapons / losses / per_hour / gdp_percentage |
| `strategic_analysis(aspect)` | Deep-dive on air_defense / precision_strike / drone_war / outcome / doctrine |
| `get_summary()` | High-level conflict summary + key stats |

---

## 📦 Key Weapons Analyzed

**India Deployed:** BrahMos (Mach 2.8, $4.75M/unit) · SCALP-EG · IAI Harop SEAD · Crystal Maze · S-400 Triumf · Akash SRSAM · Warmate 5.0 · Spike ATGM · M777 Excalibur

**Pakistan Deployed:** Fatah-I/II ballistic missiles · Turkish Songar drones (400+) · HQ-9BE SAM · AMRAAM/SD-10 BVR missiles · HQ-16FE SAM

---

## 📚 Data Sources

- **ORF Online** — Primary cost analysis with weapon-by-weapon breakdown
- **Carnegie Endowment for International Peace** — Military lessons analysis
- **Stimson Center** — "Four Days in May" operational deep-dive
- **IDRW (Indian Defence Research Wing)** — Asset loss estimates
- **Wikipedia** — 2025 India–Pakistan conflict (cited & cross-referenced)
- **BASIC International** — Doctrine analysis
- **Maxar Technologies** — Satellite imagery confirming airbase damage

---

## ⚠️ Disclaimer

Cost figures are estimates derived from open-source intelligence. Where confirmed by satellite imagery, retired military officials, or government statements, items are marked `[Confirmed]`. All other figures are estimates cross-referenced across multiple sources. For research and educational purposes only.

---

*Built with ❤️ using the [huggingface/ml-intern](https://github.com/huggingface/ml-intern) agentic framework · Model: `claude-sonnet-4-20250514`*
