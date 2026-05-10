"""
Operation Sindoor — Conflict Cost Data
Sources:
  - ORF Online (orfonline.org) — primary cost analysis
  - Indian Defence Research Wing (idrw.org)
  - Carnegie Endowment for International Peace
  - Stimson Center — "Four Days in May"
  - Wikipedia — 2025 India-Pakistan conflict
  - BASIC International — doctrine analysis
"""

# ─────────────────────────────────────────────
# INDIA — WEAPONS FIRED / DEPLOYED
# ─────────────────────────────────────────────
INDIA_WEAPONS_FIRED = [
    {
        "weapon": "BrahMos Supersonic Cruise Missile",
        "origin": "India/Russia (joint)",
        "qty": 19,
        "unit_cost_usd": 4_750_000,
        "total_cost_usd": 90_250_000,
        "targets": "Pakistani airbases (Nur Khan, Jacobabad, Sargodha, Bholari)",
        "notes": "Air-launched from Su-30MKI; ~1 per aircraft sortie",
    },
    {
        "weapon": "SCALP-EG Cruise Missile",
        "origin": "France",
        "qty": 16,          # 6 on Day 1 + ~10 on Days 2-4
        "unit_cost_usd": 1_000_000,
        "total_cost_usd": 16_000_000,
        "targets": "Bahawalpur (JeM HQ), airbases",
        "notes": "Rafale EH, No.17 Sqn; ≥10 on May 9-10 airbase strikes",
    },
    {
        "weapon": "Crystal Maze Ballistic Missile",
        "origin": "Israel (LORA)",
        "qty": 5,
        "unit_cost_usd": 2_000_000,
        "total_cost_usd": 10_000_000,
        "targets": "Markaz-e-Taiba, Muridke (LeT HQ)",
        "notes": "Part of US$60M deal for 30 units (~US$2M each)",
    },
    {
        "weapon": "IAI Harop Loitering Munition",
        "origin": "Israel",
        "qty": 84,          # Pakistan claimed 84 intercepted
        "unit_cost_usd": 500_000,
        "total_cost_usd": 42_000_000,
        "targets": "HQ-9BE SAM radars, HQ-16FE acquisition radars",
        "notes": "Used as SEAD decoys + radar killers before cruise missile waves",
    },
    {
        "weapon": "Warmate 5.0 Loitering Munition",
        "origin": "Poland",
        "qty": 20,
        "unit_cost_usd": 100_000,
        "total_cost_usd": 2_000_000,
        "targets": "Forward Pakistani positions along LoC",
        "notes": "Precision LoC strikes; debris recovered by Pakistan",
    },
    {
        "weapon": "S-400 Triumf Interceptor (48N6E3)",
        "origin": "Russia",
        "qty": 11,
        "unit_cost_usd": 2_000_000,
        "total_cost_usd": 22_000_000,
        "targets": "Pakistani fighters, AWACS (Saab 2000 at 314 km)",
        "notes": "11 confirmed intercepts; historic 314 km AWACS kill",
    },
    {
        "weapon": "Akash SRSAM",
        "origin": "India (DRDO)",
        "qty": 4,
        "unit_cost_usd": 500_000,
        "total_cost_usd": 2_000_000,
        "targets": "Fatah-2 ballistic missile, drones",
        "notes": "Confirmed Fatah-2 intercept; layered with S-400 & MR-SAM",
    },
    {
        "weapon": "155mm Artillery Shells (Bofors + M777)",
        "origin": "India/USA",
        "qty": 8_000,
        "unit_cost_usd": 1_100,
        "total_cost_usd": 8_800_000,
        "targets": "Pakistani LoC positions",
        "notes": "~2000 shells/day for 4 days; some Excalibur @ $100k each",
    },
    {
        "weapon": "Spike ATGM",
        "origin": "Israel/India",
        "qty": 30,
        "unit_cost_usd": 150_000,
        "total_cost_usd": 4_500_000,
        "targets": "Pakistani armoured positions across LoC",
        "notes": "Anti-tank guided missiles for LoC fortification busting",
    },
]

# ─────────────────────────────────────────────
# INDIA — ASSETS LOST
# ─────────────────────────────────────────────
INDIA_LOSSES = [
    {
        "asset": "Combat Aircraft (confirmed, type disputed)",
        "qty": 3,
        "unit_cost_usd": 100_000_000,   # mid-range estimate (Rafale ~$120M, MiG-21 ~$20M)
        "total_cost_usd": 300_000_000,
        "notes": "AirForces Monthly confirmed 3 combat aircraft lost; India acknowledged 'some' losses; CDS said 'tactical mistake remedied'",
    },
]

# ─────────────────────────────────────────────
# PAKISTAN — WEAPONS FIRED / DEPLOYED
# ─────────────────────────────────────────────
PAKISTAN_WEAPONS_FIRED = [
    {
        "weapon": "Fatah-I/Fatah-II Ballistic Missiles",
        "origin": "Pakistan (Chinese-assisted)",
        "qty": 8,
        "unit_cost_usd": 3_000_000,
        "total_cost_usd": 24_000_000,
        "targets": "Indian military bases (all intercepted per India)",
        "notes": "All 8 claimed intercepted by S-400 / Akash; Fatah-II has larger warhead",
    },
    {
        "weapon": "Turkish Songar Drones",
        "origin": "Turkey (Asisguard)",
        "qty": 400,
        "unit_cost_usd": 50_000,
        "total_cost_usd": 20_000_000,
        "targets": "36 Indian sites incl. civilian & military infrastructure",
        "notes": "300-400 drones targeting 36 sites; India's Akashteer + AAA destroyed >50%",
    },
    {
        "weapon": "Pakistani Ballistic Missiles (targeting Delhi)",
        "origin": "Pakistan",
        "qty": 4,
        "unit_cost_usd": 5_000_000,
        "total_cost_usd": 20_000_000,
        "targets": "New Delhi (all intercepted)",
        "notes": "Night of May 9-10; all intercepted 'well before' reaching targets",
    },
    {
        "weapon": "Air-to-Air Missiles (AMRAAM, SD-10)",
        "origin": "USA / China",
        "qty": 30,
        "unit_cost_usd": 1_200_000,
        "total_cost_usd": 36_000_000,
        "targets": "IAF aircraft in BVR engagements",
        "notes": "Used in 114-aircraft BVR engagement (42 PAF vs 72 IAF); PAF initially successful May 7",
    },
    {
        "weapon": "HQ-9BE SAM Missiles (defensive)",
        "origin": "China",
        "qty": 20,
        "unit_cost_usd": 3_000_000,
        "total_cost_usd": 60_000_000,
        "targets": "Incoming Indian missiles/drones (largely unsuccessful)",
        "notes": "Chinese air defenses 'proved ineffective' vs BrahMos + Harop combo",
    },
    {
        "weapon": "Artillery Shells (cross-LoC)",
        "origin": "Pakistan",
        "qty": 6_000,
        "unit_cost_usd": 900,
        "total_cost_usd": 5_400_000,
        "targets": "Indian positions along LoC",
        "notes": "~1500 shells/day; Indian M777 + Bofors outranged & outpaced",
    },
]

# ─────────────────────────────────────────────
# PAKISTAN — ASSETS LOST
# ─────────────────────────────────────────────
PAKISTAN_LOSSES = [
    {
        "asset": "Saab 2000 Erieye AEW&C Aircraft",
        "qty": 2,
        "unit_cost_usd": 170_000_000,
        "total_cost_usd": 340_000_000,
        "notes": "1 destroyed at Bholari hangar by BrahMos; 1 shot down at 314 km by S-400. Pakistan has only 6 total. Confirmed by retired PAF Air Marshal.",
    },
    {
        "asset": "F-16 Fighting Falcon",
        "qty": 6,           # range: 4-8 reported; using mid estimate
        "unit_cost_usd": 18_000_000,
        "total_cost_usd": 108_000_000,
        "notes": "Mix of BVR air kills (S-400) and ground destruction at Jacobabad; 100-ft hole in F-16 shelter at Shahbaz",
    },
    {
        "asset": "JF-17 Thunder",
        "qty": 5,
        "unit_cost_usd": 25_000_000,
        "total_cost_usd": 125_000_000,
        "notes": "Lost in BVR engagements; Chinese-origin jets underperformed vs S-400",
    },
    {
        "asset": "Mirage III/V",
        "qty": 2,
        "unit_cost_usd": 8_000_000,
        "total_cost_usd": 16_000_000,
        "notes": "Older airframes lost; limited combat value but still assets",
    },
    {
        "asset": "C-130J Hercules Transport",
        "qty": 1,
        "unit_cost_usd": 180_000_000,
        "total_cost_usd": 180_000_000,
        "notes": "Destroyed at Nur Khan Air Base; missile strike on 35 Composite Transport Wing",
    },
    {
        "asset": "HQ-9 SAM System (battery)",
        "qty": 1,
        "unit_cost_usd": 200_000_000,
        "total_cost_usd": 200_000_000,
        "notes": "Chinese-made air defense; confirmed destroyed. Biggest single Chinese system loss.",
    },
    {
        "asset": "Radar Installations",
        "qty": 6,
        "unit_cost_usd": 30_000_000,
        "total_cost_usd": 180_000_000,
        "notes": "Pasrur, Arifwala, Chunian, Sukkur + 2 more; confirmed via Maxar satellite imagery",
    },
    {
        "asset": "Airbase Infrastructure Damage",
        "qty": 1,           # treated as a single line item
        "unit_cost_usd": 350_000_000,
        "total_cost_usd": 350_000_000,
        "notes": "11 airbases struck (Nur Khan, Jacobabad, Sargodha, Bholari, Rahim Yar Khan, etc.); satellite imagery May 2026 shows repairs still incomplete",
    },
    {
        "asset": "Armed UAVs / Drone Infrastructure",
        "qty": 15,
        "unit_cost_usd": 2_000_000,
        "total_cost_usd": 30_000_000,
        "notes": "Drone hangars and launch sites destroyed; PAF lost ability to repeat May 7 drone ops",
    },
    {
        "asset": "Terror Infrastructure (9 camps)",
        "qty": 9,
        "unit_cost_usd": 30_000_000,
        "total_cost_usd": 270_000_000,
        "notes": "JeM HQ Bahawalpur, LeT HQ Muridke, 7 other camps; India's primary objective achieved",
    },
]

# ─────────────────────────────────────────────
# SUMMARY TOTALS (ORF / idrw cross-validated)
# ─────────────────────────────────────────────
SUMMARY = {
    "india_weapons_cost_usd":   197_550_000,   # total ammunition/weapons expended
    "india_losses_cost_usd":    300_000_000,   # aircraft losses
    "india_total_cost_usd":     407_750_000,   # ORF estimate
    "pakistan_weapons_cost_usd": 165_400_000,  # total ammunition/weapons expended
    "pakistan_losses_cost_usd": 1_799_000_000, # all assets destroyed
    "pakistan_total_cost_usd":  1_500_000_000, # ORF conservative estimate ($3.36B idrw estimate)
    "conflict_duration_hours":  88,
    "india_aircraft_involved":  72,
    "pakistan_aircraft_involved": 42,
    "india_targets_hit":        20,            # 9 terror camps + 11 military sites
    "pakistan_targets_hit":     0,             # all missiles/drones intercepted (per India)
    "india_gdp_usd_trillion":   3.9,
    "pakistan_gdp_usd_trillion": 0.37,
    "cost_ratio":               3.68,          # Pakistan cost / India cost
}
