"""
agent/core/tools.py
───────────────────
Tool specifications following the huggingface/ml-intern ToolSpec pattern.
Each tool has: name, description, parameters (JSON Schema), and an async handler.

These tools are registered with the ToolRouter and called by the LLM
in the agentic loop (see agent_loop.py).
"""

from __future__ import annotations
import json
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))

from data.sindoor_data import (
    INDIA_WEAPONS_FIRED,
    INDIA_LOSSES,
    PAKISTAN_WEAPONS_FIRED,
    PAKISTAN_LOSSES,
    SUMMARY,
)


# ─────────────────────────────────────────────
# ToolSpec dataclass (mirrors ml-intern pattern)
# ─────────────────────────────────────────────
class ToolSpec:
    def __init__(self, name: str, description: str, parameters: dict, handler):
        self.name = name
        self.description = description
        self.parameters = parameters
        self.handler = handler

    def to_llm_spec(self) -> dict:
        """Return the tool spec in Anthropic/OpenAI function-calling format."""
        return {
            "name": self.name,
            "description": self.description,
            "input_schema": self.parameters,
        }


# ─────────────────────────────────────────────
# Tool Handlers (all async)
# ─────────────────────────────────────────────

async def handle_get_weapons_data(side: str) -> str:
    """Return weapons fired by a given side."""
    side = side.lower()
    if side == "india":
        data = INDIA_WEAPONS_FIRED
    elif side in ("pakistan", "pak"):
        data = PAKISTAN_WEAPONS_FIRED
    else:
        return json.dumps({"error": f"Unknown side '{side}'. Use 'india' or 'pakistan'."})

    total = sum(w["total_cost_usd"] for w in data)
    return json.dumps({
        "side": side.title(),
        "weapons": data,
        "total_weapons_cost_usd": total,
        "total_weapons_cost_formatted": f"${total/1e6:.1f}M",
    }, indent=2)


async def handle_get_losses_data(side: str) -> str:
    """Return assets lost by a given side."""
    side = side.lower()
    if side == "india":
        data = INDIA_LOSSES
    elif side in ("pakistan", "pak"):
        data = PAKISTAN_LOSSES
    else:
        return json.dumps({"error": f"Unknown side '{side}'. Use 'india' or 'pakistan'."})

    total = sum(a["total_cost_usd"] for a in data)
    return json.dumps({
        "side": side.title(),
        "losses": data,
        "total_loss_cost_usd": total,
        "total_loss_cost_formatted": f"${total/1e6:.0f}M",
    }, indent=2)


async def handle_cost_comparison(metric: str) -> str:
    """
    Compare costs between India and Pakistan.
    metric options: 'total', 'weapons', 'losses', 'per_hour', 'gdp_percentage'
    """
    metric = metric.lower()

    india_weapons = sum(w["total_cost_usd"] for w in INDIA_WEAPONS_FIRED)
    pak_weapons   = sum(w["total_cost_usd"] for w in PAKISTAN_WEAPONS_FIRED)
    india_losses  = sum(a["total_cost_usd"] for a in INDIA_LOSSES)
    pak_losses    = sum(a["total_cost_usd"] for a in PAKISTAN_LOSSES)
    india_total   = SUMMARY["india_total_cost_usd"]
    pak_total     = SUMMARY["pakistan_total_cost_usd"]
    hours         = SUMMARY["conflict_duration_hours"]

    if metric == "total":
        result = {
            "india_total_usd": india_total,
            "pakistan_total_usd": pak_total,
            "pakistan_india_ratio": round(pak_total / india_total, 2),
            "india_formatted": f"${india_total/1e6:.1f}M",
            "pakistan_formatted": f"${pak_total/1e6:.1f}B" if pak_total >= 1e9 else f"${pak_total/1e6:.0f}M",
            "verdict": f"Pakistan bore {round(pak_total/india_total,1)}x more financial burden than India.",
        }
    elif metric == "weapons":
        result = {
            "india_weapons_cost_usd": india_weapons,
            "pakistan_weapons_cost_usd": pak_weapons,
            "india_formatted": f"${india_weapons/1e6:.1f}M",
            "pakistan_formatted": f"${pak_weapons/1e6:.1f}M",
            "ratio": round(india_weapons / pak_weapons, 2),
            "note": "India spent more on precision weapons; Pakistan relied on cheaper drones.",
        }
    elif metric == "losses":
        result = {
            "india_losses_usd": india_losses,
            "pakistan_losses_usd": pak_losses,
            "india_formatted": f"${india_losses/1e6:.0f}M",
            "pakistan_formatted": f"${pak_losses/1e6:.0f}M",
            "ratio": round(pak_losses / india_losses, 2),
            "verdict": f"Pakistan lost {round(pak_losses/india_losses,1)}x more in asset value than India.",
        }
    elif metric == "per_hour":
        india_ph  = india_total / hours
        pak_ph    = pak_total / hours
        result = {
            "conflict_hours": hours,
            "india_per_hour_usd": round(india_ph),
            "pakistan_per_hour_usd": round(pak_ph),
            "india_formatted": f"${india_ph/1e6:.2f}M/hr",
            "pakistan_formatted": f"${pak_ph/1e6:.2f}M/hr",
        }
    elif metric == "gdp_percentage":
        india_gdp  = SUMMARY["india_gdp_usd_trillion"] * 1e12
        pak_gdp    = SUMMARY["pakistan_gdp_usd_trillion"] * 1e12
        india_pct  = (india_total / india_gdp) * 100
        pak_pct    = (pak_total / pak_gdp) * 100
        result = {
            "india_gdp_usd_trillion": SUMMARY["india_gdp_usd_trillion"],
            "pakistan_gdp_usd_trillion": SUMMARY["pakistan_gdp_usd_trillion"],
            "india_cost_as_pct_gdp": round(india_pct, 4),
            "pakistan_cost_as_pct_gdp": round(pak_pct, 4),
            "india_formatted": f"{india_pct:.4f}% of GDP",
            "pakistan_formatted": f"{pak_pct:.3f}% of GDP",
            "verdict": f"Pakistan's war cost was {round(pak_pct/india_pct,1)}x more damaging as a share of GDP.",
        }
    else:
        result = {"error": f"Unknown metric '{metric}'. Options: total, weapons, losses, per_hour, gdp_percentage"}

    return json.dumps(result, indent=2)


async def handle_strategic_analysis(aspect: str) -> str:
    """
    Return a structured strategic analysis on a given aspect.
    aspect options: 'air_defense', 'precision_strike', 'drone_war', 'outcome', 'doctrine'
    """
    aspect = aspect.lower().replace(" ", "_")

    analyses = {
        "air_defense": {
            "aspect": "Air Defense Performance",
            "india_systems": ["S-400 Triumf (Russian)", "MR-SAM (Indo-Israeli)", "Akash (Indian, DRDO)", "Akashteer C2 network"],
            "pakistan_systems": ["HQ-9BE (Chinese)", "HQ-16FE (Chinese)", "LY-80 (Chinese)"],
            "india_score": "Exceptional — intercepted all Pakistani ballistic missiles, 600+ drones, shot down AWACS at 314 km",
            "pakistan_score": "Failed — Chinese systems unable to stop BrahMos + Harop SEAD combo",
            "key_finding": "India's Akashteer C2 fused IAF + Army data in real-time, activating radars only in short bursts to avoid Pakistani triangulation — a doctrinal innovation.",
        },
        "precision_strike": {
            "aspect": "Precision Strike Capability",
            "india_weapons": ["BrahMos (Mach 2.8+, 300 km)", "SCALP-EG (air-launched, 500 km)", "Crystal Maze (ballistic, 300 km)", "Harop SEAD drone"],
            "india_targets_hit": "9 terror camps + 11 military airbases — all confirmed by satellite imagery",
            "pakistan_weapons": ["Fatah-I/II ballistic missiles", "Songar drone swarms"],
            "pakistan_effectiveness": "0 confirmed hits on military targets; all strategic missiles intercepted",
            "key_finding": "India used Harop drones as SEAD scouts to suppress air defenses before launching BrahMos/SCALP waves — a layered strike doctrine never previously executed at this scale.",
        },
        "drone_war": {
            "aspect": "Drone Warfare",
            "description": "First drone war between nuclear-armed neighbors",
            "india_drones": "Harop (SEAD/kamikaze), Warmate 5.0 (precision strike), unspecified loitering munitions",
            "pakistan_drones": "400x Turkish Songar; PAF claimed to neutralize 77 Indian drones",
            "india_counter_drone": "Anti-aircraft guns destroyed >50% of Pakistani drones; jamming/spoofing handled rest",
            "outcome": "India's layered counter-drone architecture (AAA + laser + jamming + SAMs) outperformed Pakistan's Turkish-sourced drone swarms",
        },
        "outcome": {
            "aspect": "Strategic Outcome",
            "india_objectives_met": [
                "9 terror camps destroyed (JeM, LeT, HuM)",
                "Pakistan's air defense architecture degraded (11 airbases struck)",
                "S-400 demonstrated at 314 km range — strategic deterrence established",
                "Forced ceasefire within 88 hours",
                "Demonstrated Make-in-India defense capability (BrahMos, Akash, Akashteer)",
            ],
            "pakistan_objectives_met": [
                "Initially downed Indian aircraft May 7 (tactical success)",
                "Internationalized Kashmir issue",
                "US brokered ceasefire (diplomatic positioning)",
            ],
            "financial_verdict": {
                "india_total": "$407.75M (0.010% of GDP)",
                "pakistan_total": "$1.5B–$3.36B (0.405%–0.908% of GDP)",
                "ratio": "Pakistan paid 3.7x–8.2x more, in an economy 10x smaller",
            },
            "long_term": "As of May 2026, Pakistan's airbases still under repair — 1 year later. India's deterrence message delivered.",
        },
        "doctrine": {
            "aspect": "New Defense Doctrine",
            "india_doctrine_shift": "Balakot (2019) → Sindoor (2025): from symbolic strikes to full air defense suppression + deep strikes",
            "key_innovations": [
                "Stand-off warfare without crossing international border",
                "SEAD-first doctrine (Harop → BrahMos/SCALP waves)",
                "Integrated IAF + Army C2 via Akashteer",
                "S-400 as strategic instrument, not just defensive",
                "Make-in-India systems battle-proven (BrahMos, Akash, Akashteer)",
            ],
            "china_angle": "Pakistan's Chinese-supplied air defense (HQ-9) failed against Indian precision strikes — significant intelligence for global defense planners",
            "reference": "Small Wars Journal: 'India demonstrated a clear military advantage over a Chinese-supported opponent'",
        },
    }

    if aspect not in analyses:
        return json.dumps({"error": f"Unknown aspect '{aspect}'. Options: {list(analyses.keys())}"})

    return json.dumps(analyses[aspect], indent=2)


async def handle_get_summary() -> str:
    """Return the high-level conflict summary and key statistics."""
    india_weapons = sum(w["total_cost_usd"] for w in INDIA_WEAPONS_FIRED)
    pak_weapons   = sum(w["total_cost_usd"] for w in PAKISTAN_WEAPONS_FIRED)
    india_losses  = sum(a["total_cost_usd"] for a in INDIA_LOSSES)
    pak_losses    = sum(a["total_cost_usd"] for a in PAKISTAN_LOSSES)

    return json.dumps({
        "operation": "Operation Sindoor",
        "dates": "May 7–10, 2025 (88 hours)",
        "trigger": "Pahalgam terror attack, April 22 2025 — 26 civilians killed",
        "india_weapons_fired": len(INDIA_WEAPONS_FIRED),
        "india_total_weapons_cost": f"${india_weapons/1e6:.1f}M",
        "india_total_losses": f"${india_losses/1e6:.0f}M",
        "india_total_cost": f"${SUMMARY['india_total_cost_usd']/1e6:.2f}M",
        "pakistan_weapons_fired": len(PAKISTAN_WEAPONS_FIRED),
        "pakistan_total_weapons_cost": f"${pak_weapons/1e6:.1f}M",
        "pakistan_total_losses": f"${pak_losses/1e6:.0f}M",
        "pakistan_total_cost": f"${SUMMARY['pakistan_total_cost_usd']/1e9:.2f}B",
        "cost_ratio_pak_vs_india": f"{round(SUMMARY['pakistan_total_cost_usd']/SUMMARY['india_total_cost_usd'],1)}x",
        "pakistan_assets_destroyed": len(PAKISTAN_LOSSES),
        "india_assets_lost": len(INDIA_LOSSES),
        "aircraft_battle": f"72 IAF vs 42 PAF — largest BVR engagement in subcontinental history",
        "outcome": "India forced ceasefire on its terms; Pakistan's airbases still under repair as of May 2026",
    }, indent=2)


# ─────────────────────────────────────────────
# Tool Registry
# ─────────────────────────────────────────────

def create_sindoor_tools() -> list[ToolSpec]:
    """
    Returns the list of tool specs for the Operation Sindoor analysis agent.
    Mirrors the create_builtin_tools() pattern from huggingface/ml-intern.
    """
    return [
        ToolSpec(
            name="get_weapons_data",
            description=(
                "Retrieve detailed weapons and munitions data for a given side in Operation Sindoor. "
                "Returns each weapon system, quantity used, unit cost, total cost, and targets."
            ),
            parameters={
                "type": "object",
                "properties": {
                    "side": {
                        "type": "string",
                        "description": "Which side to query. Must be 'india' or 'pakistan'.",
                        "enum": ["india", "pakistan"],
                    }
                },
                "required": ["side"],
            },
            handler=lambda args: handle_get_weapons_data(args["side"]),
        ),
        ToolSpec(
            name="get_losses_data",
            description=(
                "Retrieve assets lost (aircraft, radar, infrastructure) for a given side. "
                "Returns each asset, quantity lost, unit cost, total cost, and supporting evidence."
            ),
            parameters={
                "type": "object",
                "properties": {
                    "side": {
                        "type": "string",
                        "description": "Which side to query. Must be 'india' or 'pakistan'.",
                        "enum": ["india", "pakistan"],
                    }
                },
                "required": ["side"],
            },
            handler=lambda args: handle_get_losses_data(args["side"]),
        ),
        ToolSpec(
            name="cost_comparison",
            description=(
                "Compare financial costs between India and Pakistan on a chosen metric. "
                "Options: 'total', 'weapons', 'losses', 'per_hour', 'gdp_percentage'."
            ),
            parameters={
                "type": "object",
                "properties": {
                    "metric": {
                        "type": "string",
                        "description": "Cost comparison metric.",
                        "enum": ["total", "weapons", "losses", "per_hour", "gdp_percentage"],
                    }
                },
                "required": ["metric"],
            },
            handler=lambda args: handle_cost_comparison(args["metric"]),
        ),
        ToolSpec(
            name="strategic_analysis",
            description=(
                "Get structured strategic analysis on a specific aspect of Operation Sindoor. "
                "Options: 'air_defense', 'precision_strike', 'drone_war', 'outcome', 'doctrine'."
            ),
            parameters={
                "type": "object",
                "properties": {
                    "aspect": {
                        "type": "string",
                        "description": "Strategic aspect to analyze.",
                        "enum": ["air_defense", "precision_strike", "drone_war", "outcome", "doctrine"],
                    }
                },
                "required": ["aspect"],
            },
            handler=lambda args: handle_strategic_analysis(args["aspect"]),
        ),
        ToolSpec(
            name="get_summary",
            description="Get the high-level summary and key statistics of Operation Sindoor.",
            parameters={
                "type": "object",
                "properties": {},
                "required": [],
            },
            handler=lambda args: handle_get_summary(),
        ),
    ]
