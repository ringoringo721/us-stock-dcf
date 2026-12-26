#!/usr/bin/env python3
"""Build curated supply-chain seeds for HK MVP hubs (~12).

Reuses mega `build_seed` / validate / quotes. No live FMP for structure.
Universe tickers = HK listings ∪ US listings so .HK peers can be listedInApp.
Prefer .HK dual-list counters (see DUAL_LIST_ISSUER).
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from scripts.build_supply_chain_mega_seeds import (  # noqa: E402
    CACHE_DIR,
    TMP_COMPS,
    TMP_ENT,
    TMP_OVERRIDES,
    TMP_PLAYERS,
    UNIVERSE_PATH,
    _assert_short_brand_en,
    build_quotes,
    build_seed,
    load_json,
    player_role,
    traditionalize,
    validate_seed,
    write_json,
)

SUMMARY_PATH = CACHE_DIR / "_hk_mvp_build_summary.json"
HK_MARKET_PATH = ROOT / "hk_market_dcf.json"
HK_UNIVERSE_PATH = ROOT / "cache" / "hkex_universe.json"
HK_SHARE_CAPITAL_PATH = ROOT / "cache" / "hkex_share_capital.json"

# Plan MVP hubs (docs/hk-supply-chain-plan.md §5.3); 0386.HK = energy pick.
HUBS: list[str] = [
    "0700.HK",
    "9988.HK",
    "3690.HK",
    "1810.HK",
    "1211.HK",
    "0941.HK",
    "0005.HK",
    "2318.HK",
    "0388.HK",
    "0883.HK",
    "1299.HK",
    "0386.HK",
]

# Batch 1 — ≥HKD 100B mega banks missing seeds (skip 0005 already in HUBS).
BATCH1_BANK_HUBS: list[str] = [
    "1398.HK",
    "3988.HK",
    "0939.HK",
    "1288.HK",
    "3968.HK",
    "3328.HK",
    "1658.HK",
    "2388.HK",
    "0998.HK",
    "2888.HK",
    "6818.HK",
    "1988.HK",
]

BATCH3_INTERNET_HUBS: list[str] = [
    "9618.HK",
    "9888.HK",
    "9999.HK",
    "1024.HK",
    "9626.HK",
    "0772.HK",
    "1698.HK",
]

BATCH4_INS_TELECOM_HUBS: list[str] = [
    "2628.HK",
    "2601.HK",
    "1339.HK",
    "2378.HK",
    "0966.HK",
    "0728.HK",
    "0762.HK",
    "6823.HK",
    "0008.HK",
]

BATCH5A_PROPERTY_HUBS: list[str] = [
    "0016.HK",
    "1109.HK",
    "1113.HK",
    "1972.HK",
    "0688.HK",
    "0012.HK",
    "0083.HK",
]

BATCH5B_PROP_MGMT_HUBS: list[str] = [
    "1209.HK",
    "6098.HK",
    "2869.HK",
    "2669.HK",
    "3316.HK",
]

# Batch 5c — retail REIT / mall landlords.
BATCH5C_REIT_LANDLORD_HUBS: list[str] = [
    "0823.HK",
    "1997.HK",
    "0101.HK",
    "2778.HK",
    "0778.HK",
]

# Batch 5d — innovative biotech / biologics (CXO / distributors 另批).
BATCH5D_BIOTECH_HUBS: list[str] = [
    "6160.HK",
    "1801.HK",
    "9926.HK",
    "9995.HK",
    "9688.HK",
    "1530.HK",
]

# Batch 5e — mega securities brokers (skip 0388 exchange hub).
BATCH5E_BROKER_HUBS: list[str] = [
    "6030.HK",
    "2611.HK",
    "1776.HK",
    "6886.HK",
    "3908.HK",
    "6099.HK",
    "6066.HK",
]

# Batch 5f — CXO / life-science services (WuXi sisters off stages/rivals of each other).
BATCH5F_CXO_HUBS: list[str] = [
    "2359.HK",
    "2269.HK",
    "3759.HK",
    "2268.HK",
    "1548.HK",
    "6821.HK",
]


# Batch 5g — China foundry + fabless semis (optical/OEM deferred).
BATCH5G_SEMI_HUBS: list[str] = [
    "0981.HK",
    "1347.HK",
    "6809.HK",
    "3986.HK",
    "0501.HK",
]


# Batch 5h — optical / communications equipment.
BATCH5H_OPTICAL_HUBS: list[str] = [
    "3308.HK",
    "0763.HK",
    "6869.HK",
    "2382.HK",
    "2018.HK",
]


# Batch 5i — PC / CE OEM + EMS / ODM.
BATCH5I_OEM_EMS_HUBS: list[str] = [
    "0992.HK",
    "0285.HK",
    "3296.HK",
    "2038.HK",
    "1070.HK",
]


# Batch 5j — EV battery + China auto OEMs (skip existing 1211).
BATCH5J_AUTO_BATTERY_HUBS: list[str] = [
    "3750.HK",
    "2015.HK",
    "9868.HK",
    "9866.HK",
    "0175.HK",
]


# Batch 5k — China container shipping liners.
BATCH5K_SHIPPING_HUBS: list[str] = [
    "1919.HK",
    "0316.HK",
    "1308.HK",
    "2510.HK",
]

# Batch 5l — China / HK port operators.
BATCH5L_PORT_HUBS: list[str] = [
    "0144.HK",
    "6198.HK",
    "2880.HK",
    "1199.HK",
    "3369.HK",
]

# Batch 5m — China express / parcel logistics.
BATCH5M_EXPRESS_HUBS: list[str] = [
    "6936.HK",
    "2057.HK",
    "1519.HK",
    "2618.HK",
    "0636.HK",
]

# Batch 5n — China infrastructure EPC / civil contractors.
BATCH5N_EPC_HUBS: list[str] = [
    "0390.HK",
    "1186.HK",
    "1800.HK",
    "3311.HK",
    "1618.HK",
]

# Batch 5o — China / HK city-gas utilities.
BATCH5O_CITY_GAS_HUBS: list[str] = [
    "0003.HK",
    "2688.HK",
    "0135.HK",
    "1193.HK",
    "0384.HK",
]

# Batch 5p — China restaurant / tea-drink chains (consumer F&B cluster).
BATCH5P_RESTAURANT_HUBS: list[str] = [
    "9987.HK",
    "6862.HK",
    "2097.HK",
    "1364.HK",
    "0999.HK",
]

# Batch 5q — China sportswear brands + specialty retail.
BATCH5Q_SPORTSWEAR_HUBS: list[str] = [
    "2020.HK",
    "2331.HK",
    "1368.HK",
    "1361.HK",
    "6110.HK",
]

# Batch 5r — Macau casino resorts.
BATCH5R_MACAU_GAMING_HUBS: list[str] = [
    "0027.HK",
    "1928.HK",
    "2282.HK",
    "1128.HK",
    "0880.HK",
]

# Batch 5s — China beverage CPG (Nongfu + beer + Uni-President).
BATCH5S_BEVERAGE_CPG_HUBS: list[str] = [
    "9633.HK",
    "1876.HK",
    "0168.HK",
    "0291.HK",
    "0220.HK",
]

# Batch 5t — China expressway / toll-road operators (long-tail ≥5B).
BATCH5T_EXPRESSWAY_HUBS: list[str] = [
    "0576.HK",
    "0995.HK",
    "0548.HK",
    "0107.HK",
    "0177.HK",
]

# Batch 5u — China water utilities (long-tail ≥5B; thin).
BATCH5U_WATER_HUBS: list[str] = [
    "0270.HK",
    "0371.HK",
    "0855.HK",
]

# Batch 5v — China gold miners (long-tail ≥5B).
BATCH5V_GOLD_HUBS: list[str] = [
    "2259.HK",
    "1787.HK",
    "1818.HK",
    "6693.HK",
    "3939.HK",
]

# Batch 5w — China / HK passenger airlines (long-tail ≥5B).
BATCH5W_AIRLINE_HUBS: list[str] = [
    "0293.HK",
    "1055.HK",
    "0753.HK",
    "0670.HK",
]

# Batch 5x — China copper / base-metal miners (long-tail ≥5B).
BATCH5X_COPPER_HUBS: list[str] = [
    "0358.HK",
    "1208.HK",
    "1258.HK",
    "2362.HK",
]

# Batch 5y — China aluminum producers (long-tail ≥5B).
BATCH5Y_ALUMINUM_HUBS: list[str] = [
    "1378.HK",
    "2600.HK",
    "2610.HK",
]

# Batch 5z — China integrated steel mills (long-tail ≥5B).
BATCH5Z_STEEL_HUBS: list[str] = [
    "0323.HK",
    "0347.HK",
    "1053.HK",
]

# Batch 6a — China cement / building-materials (long-tail ≥5B).
BATCH6A_CEMENT_HUBS: list[str] = [
    "0914.HK",
    "6655.HK",
    "2009.HK",
    "2233.HK",
    "1313.HK",
]

# Batch 6b — China thermal / conventional IPP (long-tail ≥5B).
BATCH6B_IPP_HUBS: list[str] = [
    "0902.HK",
    "0836.HK",
    "0991.HK",
    "1071.HK",
    "2380.HK",
]

# Batch 6c — China renewable wind/solar IPP (long-tail ≥5B; not nuclear / HK regulated).
BATCH6C_RENEWABLE_HUBS: list[str] = [
    "0916.HK",
    "0956.HK",
    "1811.HK",
    "1798.HK",
    "3868.HK",
]

# Batch 6d — China passenger auto OEM peers (long-tail ≥5B; Geely/BYD/NEV already seeded).
BATCH6D_AUTO_OEM_HUBS: list[str] = [
    "2333.HK",
    "9927.HK",
    "2238.HK",
    "1114.HK",
]

# Batch 6e — China auto Tier-1 parts (long-tail ≥5B; OEMs stay customers, not rivals).
BATCH6E_AUTO_PARTS_HUBS: list[str] = [
    "3606.HK",
    "0425.HK",
    "2525.HK",
    "0179.HK",
    "1316.HK",
]

# Batch 6f — leftover China auto parts / glass hubs deferred from 6e.
BATCH6F_AUTO_PARTS_HUBS: list[str] = [
    "0868.HK",
    "2025.HK",
    "1057.HK",
]

# Batch 6g — China white goods / household appliances (≥5B leftover cluster).
BATCH6G_APPLIANCE_HUBS: list[str] = [
    "0300.HK",
    "6690.HK",
    "0921.HK",
    "2580.HK",
]

# Batch 6h — China diversified-metals miners (≥5B leftover cluster).
BATCH6H_DIVERSIFIED_MINING_HUBS: list[str] = [
    "2899.HK",
    "3993.HK",
]


# Batch 2 — energy mega / coal / OFS (skip 0883/0386 already in HUBS).
BATCH2_ENERGY_HUBS: list[str] = [
    "0857.HK",
    "1088.HK",
    "1171.HK",
    "1898.HK",
    "2883.HK",
]

ALL_HK_SC_HUBS: list[str] = list(dict.fromkeys([*HUBS, *BATCH1_BANK_HUBS, *BATCH3_INTERNET_HUBS, *BATCH4_INS_TELECOM_HUBS, *BATCH5A_PROPERTY_HUBS, *BATCH5B_PROP_MGMT_HUBS, *BATCH5C_REIT_LANDLORD_HUBS, *BATCH5D_BIOTECH_HUBS, *BATCH5E_BROKER_HUBS, *BATCH5F_CXO_HUBS, *BATCH5G_SEMI_HUBS, *BATCH5H_OPTICAL_HUBS, *BATCH5I_OEM_EMS_HUBS, *BATCH5J_AUTO_BATTERY_HUBS, *BATCH5K_SHIPPING_HUBS, *BATCH5L_PORT_HUBS, *BATCH5M_EXPRESS_HUBS, *BATCH5N_EPC_HUBS, *BATCH5O_CITY_GAS_HUBS, *BATCH5P_RESTAURANT_HUBS, *BATCH5Q_SPORTSWEAR_HUBS, *BATCH5R_MACAU_GAMING_HUBS, *BATCH5S_BEVERAGE_CPG_HUBS, *BATCH5T_EXPRESSWAY_HUBS, *BATCH5U_WATER_HUBS, *BATCH5V_GOLD_HUBS, *BATCH5W_AIRLINE_HUBS, *BATCH5X_COPPER_HUBS, *BATCH5Y_ALUMINUM_HUBS, *BATCH5Z_STEEL_HUBS, *BATCH6A_CEMENT_HUBS, *BATCH6B_IPP_HUBS, *BATCH6C_RENEWABLE_HUBS, *BATCH6D_AUTO_OEM_HUBS, *BATCH6E_AUTO_PARTS_HUBS, *BATCH6F_AUTO_PARTS_HUBS, *BATCH6G_APPLIANCE_HUBS, *BATCH6H_DIVERSIFIED_MINING_HUBS, *BATCH2_ENERGY_HUBS]))

# Hub-only stage label/summary patches (keep shared model_id; align labels to curated players).
HUB_STAGE_LABEL_OVERRIDES: dict[str, dict[str, dict[str, str]]] = {
    # Batch 5g — China tool peers (NAURA/AMEC/TEL): no EUV claim on shared model copy.
    "0981.HK": {
        "equipment": {
            "label_zh": "製程設備",
            "label_en": "Process equipment",
            "summary_zh": "沉積、蝕刻、清洗與晶圓製程設備（非 EUV 微影）。",
            "summary_en": "Deposition, etch, clean, and wafer process tools — not EUV lithography.",
        },
    },
    "1347.HK": {
        "equipment": {
            "label_zh": "製程設備",
            "label_en": "Process equipment",
            "summary_zh": "沉積、蝕刻、清洗與晶圓製程設備（非 EUV 微影）。",
            "summary_en": "Deposition, etch, clean, and wafer process tools — not EUV lithography.",
        },
    },
    "6809.HK": {
        "equipment": {
            "label_zh": "製程設備／材料",
            "label_en": "Process equipment / materials",
            "summary_zh": "沉積、蝕刻、清洗與晶圓製程設備（非 EUV 微影）。",
            "summary_en": "Deposition, etch, clean, and wafer process tools — not EUV lithography.",
        },
        "osat-memory": {
            "label_zh": "HBM／DRAM 記憶體",
            "label_en": "HBM / DRAM memory",
            "summary_zh": "高頻寬與 DRAM 記憶體供應（非封測代工）。",
            "summary_en": "HBM and DRAM memory suppliers — not OSAT packaging houses.",
        },
    },
    "3986.HK": {
        "equipment": {
            "label_zh": "製程設備／材料",
            "label_en": "Process equipment / materials",
            "summary_zh": "沉積、蝕刻、清洗與晶圓製程設備（非 EUV 微影）。",
            "summary_en": "Deposition, etch, clean, and wafer process tools — not EUV lithography.",
        },
        "osat-memory": {
            "label_zh": "HBM／DRAM 記憶體",
            "label_en": "HBM / DRAM memory",
            "summary_zh": "高頻寬與 DRAM 記憶體供應（非封測代工）。",
            "summary_en": "HBM and DRAM memory suppliers — not OSAT packaging houses.",
        },
    },
    "0501.HK": {
        "equipment": {
            "label_zh": "製程設備／材料",
            "label_en": "Process equipment / materials",
            "summary_zh": "沉積、蝕刻、清洗與晶圓製程設備（非 EUV 微影）。",
            "summary_en": "Deposition, etch, clean, and wafer process tools — not EUV lithography.",
        },
        "osat-memory": {
            "label_zh": "HBM／DRAM 記憶體",
            "label_en": "HBM / DRAM memory",
            "summary_zh": "高頻寬與 DRAM 記憶體供應（非封測代工）。",
            "summary_en": "HBM and DRAM memory suppliers — not OSAT packaging houses.",
        },
    },
    "6869.HK": {
        "chips": {
            "label_zh": "拉絲特氣",
            "label_en": "Drawing specialty gases",
            "summary_zh": "光纖拉絲用氦氣／特氣供應商（區域與全球工業氣體商）；光棒／光纖產品同業只列對手。",
            "summary_en": "Helium and specialty process gases for fiber drawing from regional/global industrial-gas majors — fiber/preform product peers stay on the rival arc.",
        },
        "materials": {
            "label_zh": "能源／化工公用",
            "label_en": "Energy / chemical utilities",
            "summary_zh": "燃氣、煉化與電力公用輸入（非光纖同業）。",
            "summary_en": "Gas, refining, and power utility inputs — not peer fiber makers.",
        },
    },
    "0388.HK": {
        "venues": {
            "label_zh": "會員／經紀",
            "label_en": "Members / brokers",
            "summary_zh": "交易所會員券商（非其他交易所；國際交易所在對手弧）。",
            "summary_en": "Exchange member brokers — peer venues stay on the rival arc.",
        },
        "data": {
            "label_zh": "結算／託管銀行",
            "label_en": "Settlement / custody banks",
            "summary_zh": "清算交收與託管銀行夥伴（非券商假扮市場數據商）。",
            "summary_en": "Clearing/settlement and custody banks — not brokers as fake data vendors.",
        },
    },
    "9988.HK": {
        "traffic": {
            "label_zh": "外部廣告／聯播夥伴",
            "label_en": "External ads / media partners",
            "summary_zh": "外部買量／聯播夥伴；主流量仍在自有平台，不把自有流量當上游。",
            "summary_en": "External paid/media partners — own-platform traffic is not an upstream stage.",
        },
        "payments": {
            "label_zh": "支付／清算（銀行軌道）",
            "label_en": "Payments / clearing (bank rails)",
            "summary_zh": "銀行／清算／互聯網保險軌道；交易所≠電商支付。",
            "summary_en": "Bank/clearing/internet-insurance rails — exchanges are not e-commerce pay.",
        },
    },
    "3690.HK": {
        "fleet": {
            "label_zh": "兩輪車隊／換電電池／充電網",
            "label_en": "Two-wheel fleet / swap batteries / charging network",
            "summary_zh": "電動兩輪車隊 OEM、換電／動力電池與充電設備／網絡（非乘用車 OEM、非城市燃氣）。",
            "summary_en": "E-two-wheel fleet OEMs, swap/traction batteries, and charging gear/network — not passenger-car OEMs or city-gas utilities.",
        },
    },
    "9618.HK": {
        # Curated JD copy — bank rails + external warehouse/port/liner (not card networks /
        # warehouse automation). JD Logistics 2618 stays off stages and rival arc.
        "fulfillment": {
            "label_zh": "倉儲／港口／幹線物流",
            "label_en": "Warehouse / port / linehaul logistics",
            "summary_zh": "外部倉儲、港口與幹線／海運物流（非倉儲自動化設備；非京東物流附屬）。",
            "summary_en": "External warehouse, port, and linehaul/ocean logistics — not warehouse-automation OEMs; not JD Logistics affiliate.",
        },
        "payments": {
            "label_zh": "支付／清算（銀行軌道）",
            "label_en": "Payments / clearing (bank rails)",
            "summary_zh": "銀行／清算／互聯網保險軌道（非卡組織／收單包裝）。",
            "summary_en": "Bank/clearing/internet-insurance rails — not card networks/acquirer packaging.",
        },
        "lastmile": {
            "label_zh": "最後一哩／快遞宅配",
            "label_en": "Last-mile / express parcel",
            "summary_zh": "獨立快遞／即配網絡（非京東物流附屬、非海運船東）。",
            "summary_en": "Independent express/instant delivery — not JD Logistics affiliate or ocean liners.",
        },
    },
    "0883.HK": {
        "upstream": {
            "label_zh": "原油海運／外輸物流",
            "label_en": "Crude marine / export logistics",
            "summary_zh": "海上原油外輸與集裝箱／油輪船東（非把自身 E&P 再畫成上游階段）。",
            "summary_en": "Crude marine export and tanker/container logistics — not own E&P re-labeled as upstream.",
        },
        "refining": {
            "label_zh": "煉化／化工下游客戶",
            "label_en": "Refining / chem offtakers",
            "summary_zh": "獨立特化／化肥 offtaker（非中石油系燃氣、非中石化系附屬煉廠）。",
            "summary_en": "Independent specialty-chem/fertiliser offtakers — not PetroChina gas or Sinopec-group plants.",
        },
    },
    "0386.HK": {
        "upstream": {
            "label_zh": "原油海運／外輸物流",
            "label_en": "Crude marine / export logistics",
            "summary_zh": "外部原油海運／貿易物流（上游偏弱的一體化敘事；非集團油服假扮 E&P）。",
            "summary_en": "External crude marine/trade logistics — not affiliate OFS as fake E&P.",
        },
        "refining": {
            "label_zh": "化工下游客戶",
            "label_en": "Chem downstream customers",
            "summary_zh": "外部特化／化肥銷售客戶（與燃氣零售段分開；非集團附屬煉廠／中石油系燃氣）。",
            "summary_en": "External specialty-chem/fertiliser offtakers — distinct from retail gas; not group plants or PetroChina gas.",
        },
    },
    "1810.HK": {
        "materials": {
            "label_zh": "關鍵材料／金屬玻璃",
            "label_en": "Key materials / metals & glass",
            "summary_zh": "礦產、玻璃與鋁等真材料（晶圓代工改放零組件段）。",
            "summary_en": "Minerals, glass, and aluminum — foundries sit in components.",
        },
    },
    "2883.HK": {
        "equipment": {
            "label_zh": "動力／重機裝備",
            "label_en": "Power / heavy equipment",
            "summary_zh": "動力電氣與重機裝備供應（非鑽完井井口油服裝備名單）。",
            "summary_en": "Power-electrical and heavy-machinery OEMs — not drill/wellhead OFS gear pads.",
        },
        "services": {
            "label_zh": "專項工程／承包",
            "label_en": "Project EPC / contractors",
            "summary_zh": "鐵建／交建／建築等專項工程承包（油服同業留在對手弧）。",
            "summary_en": "Rail/CCC/construction EPC — OFS peers stay on the rival arc.",
        },
        "upstream": {
            "label_zh": "上游油氣客戶",
            "label_en": "Upstream E&P customers",
            "summary_zh": "綜合油氣／E&P 客戶需求方（非油服同業）。",
            "summary_en": "Integrated oil / E&P demand customers — not OFS peers.",
        },
        "midstream": {
            "label_zh": "港口／海運夥伴",
            "label_en": "Port / marine shipping partners",
            "summary_zh": "油運、集運與港口物流夥伴（非管線／LNG 營運商墊）。",
            "summary_en": "Tanker, container, and port logistics partners — not pipeline/LNG operator pads.",
        },
        "customers": {
            "label_zh": "電／核電／航煤客戶",
            "label_en": "Power / nuclear / jet-fuel customers",
            "summary_zh": "電力、核電與航空燃料／能源下游客戶（非綜油煉廠客戶墊）。",
            "summary_en": "Utility, nuclear, and airline fuel/energy offtakers — not IOC/refiner customer pads.",
        },
    },
    "0992.HK": {
        "materials": {
            "label_zh": "關鍵材料／金屬玻璃",
            "label_en": "Key materials / metals & glass",
            "summary_zh": "礦產、玻璃與鋁等真材料（晶圓代工改放零組件段）。",
            "summary_en": "Minerals, glass, and aluminum — foundries sit in components.",
        },
    },
    "0285.HK": {
        "materials": {
            "label_zh": "關鍵材料／金屬玻璃",
            "label_en": "Key materials / metals & glass",
            "summary_zh": "礦產、玻璃與鋁等真材料（晶圓代工改放零組件段）。",
            "summary_en": "Minerals, glass, and aluminum — foundries sit in components.",
        },
        "assembly": {
            "label_zh": "品牌 OEM 客戶",
            "label_en": "Brand OEM customers",
            "summary_zh": "消費電子／PC 品牌委託方（非同業 EMS 假扮組裝段）。",
            "summary_en": "CE/PC brand principals — not peer EMS re-labeled as assembly.",
        },
    },
    "3296.HK": {
        "materials": {
            "label_zh": "關鍵材料／金屬玻璃",
            "label_en": "Key materials / metals & glass",
            "summary_zh": "礦產、玻璃與鋁等真材料（晶圓代工改放零組件段）。",
            "summary_en": "Minerals, glass, and aluminum — foundries sit in components.",
        },
        "assembly": {
            "label_zh": "品牌 OEM 客戶",
            "label_en": "Brand OEM customers",
            "summary_zh": "消費電子／PC 品牌委託方（非同業 EMS 假扮組裝段）。",
            "summary_en": "CE/PC brand principals — not peer EMS re-labeled as assembly.",
        },
    },
    "2038.HK": {
        "materials": {
            "label_zh": "關鍵材料／金屬玻璃",
            "label_en": "Key materials / metals & glass",
            "summary_zh": "礦產、玻璃與鋁等真材料（晶圓代工改放零組件段）。",
            "summary_en": "Minerals, glass, and aluminum — foundries sit in components.",
        },
        "assembly": {
            "label_zh": "品牌 OEM 客戶",
            "label_en": "Brand OEM customers",
            "summary_zh": "消費電子／PC 品牌委託方（非同業 EMS 假扮組裝段）。",
            "summary_en": "CE/PC brand principals — not peer EMS re-labeled as assembly.",
        },
    },
    "1070.HK": {
        "materials": {
            "label_zh": "關鍵材料／金屬玻璃",
            "label_en": "Key materials / metals & glass",
            "summary_zh": "礦產、玻璃與鋁等真材料（晶圓代工改放零組件段）。",
            "summary_en": "Minerals, glass, and aluminum — foundries sit in components.",
        },
    },
    "2015.HK": {
        "assembly": {
            "label_zh": "車身／底盤 Tier-1",
            "label_en": "Body / chassis Tier-1",
            "summary_zh": "車身、玻璃與底盤 Tier-1 零件（整車主自製，非 EMS 代工段）。",
            "summary_en": "Body, glass, and chassis Tier-1 — OEM self-assembles; not an EMS stage.",
        },
    },
    "9868.HK": {
        "assembly": {
            "label_zh": "車身／底盤 Tier-1",
            "label_en": "Body / chassis Tier-1",
            "summary_zh": "車身、玻璃與底盤 Tier-1 零件（整車主自製，非 EMS 代工段）。",
            "summary_en": "Body, glass, and chassis Tier-1 — OEM self-assembles; not an EMS stage.",
        },
    },
    "9866.HK": {
        "assembly": {
            "label_zh": "車身／底盤 Tier-1",
            "label_en": "Body / chassis Tier-1",
            "summary_zh": "車身、玻璃與底盤 Tier-1 零件（整車主自製，非 EMS 代工段）。",
            "summary_en": "Body, glass, and chassis Tier-1 — OEM self-assembles; not an EMS stage.",
        },
    },
    "0175.HK": {
        "assembly": {
            "label_zh": "車身／底盤 Tier-1",
            "label_en": "Body / chassis Tier-1",
            "summary_zh": "車身、玻璃與底盤 Tier-1 零件（整車主自製，非 EMS 代工段）。",
            "summary_en": "Body, glass, and chassis Tier-1 — OEM self-assembles; not an EMS stage.",
        },
    },
    "1211.HK": {
        "assembly": {
            "label_zh": "車身／底盤 Tier-1",
            "label_en": "Body / chassis Tier-1",
            "summary_zh": "車身、玻璃與底盤 Tier-1 零件（比亞迪主自製整車，非 EMS 代工段）。",
            "summary_en": "Body, glass, and chassis Tier-1 — BYD self-assembles; not an EMS stage.",
        },
    },
    # Batch 6d — China passenger OEMs self-assemble; assembly stage = body/chassis Tier-1, not EMS.
    "2333.HK": {
        "assembly": {
            "label_zh": "車身／底盤 Tier-1",
            "label_en": "Body / chassis Tier-1",
            "summary_zh": "車身、玻璃與底盤 Tier-1 零件（整車主自製，非 EMS 代工段）。",
            "summary_en": "Body, glass, and chassis Tier-1 — OEM self-assembles; not an EMS stage.",
        },
    },
    "9927.HK": {
        "assembly": {
            "label_zh": "車身／底盤 Tier-1",
            "label_en": "Body / chassis Tier-1",
            "summary_zh": "車身、玻璃與底盤 Tier-1 零件（整車主自製，非 EMS 代工段）。",
            "summary_en": "Body, glass, and chassis Tier-1 — OEM self-assembles; not an EMS stage.",
        },
    },
    "2238.HK": {
        "assembly": {
            "label_zh": "車身／底盤 Tier-1",
            "label_en": "Body / chassis Tier-1",
            "summary_zh": "車身、玻璃與底盤 Tier-1 零件（整車主自製，非 EMS 代工段）。",
            "summary_en": "Body, glass, and chassis Tier-1 — OEM self-assembles; not an EMS stage.",
        },
    },
    "1114.HK": {
        "assembly": {
            "label_zh": "車身／底盤 Tier-1",
            "label_en": "Body / chassis Tier-1",
            "summary_zh": "車身、玻璃與底盤 Tier-1 零件（整車主自製，非 EMS 代工段）。",
            "summary_en": "Body, glass, and chassis Tier-1 — OEM self-assembles; not an EMS stage.",
        },
    },
    # Batch 6e — Fuyao glass materials are building-materials / metals, not Xinyi.
    "3606.HK": {
        "materials": {
            "label_zh": "建材／鋼鋁材料",
            "label_en": "Building / steel-aluminum materials",
            "summary_zh": "玻璃建材與鋼鋁原材料（信義玻璃只列對手，不上階段）。",
            "summary_en": "Glass building materials and steel/aluminum — Xinyi Glass stays rival-only.",
        },
    },
    # Batch 6f — Xinyi float glass buys soda ash and furnace gas; silica mines stay off stages.
    "0868.HK": {
        "materials": {
            "label_zh": "純鹼／窯爐燃氣",
            "label_en": "Soda ash / furnace gas",
            "summary_zh": "浮法窯爐用純鹼與燃氣（硅砂自有不上階段；福耀／旗濱只列對手）。",
            "summary_en": "Soda ash and furnace gas for float lines — captive silica stays off stages; Fuyao and Kibing stay rival-only.",
        },
        "customers": {
            "label_zh": "建築／整車客戶",
            "label_en": "Construction / auto customers",
            "summary_zh": "建築玻璃與汽車玻璃 offtake（客戶，非整車或玻璃對手）。",
            "summary_en": "Architectural and auto-glass offtake — customers, not OEM or glass rivals.",
        },
        "equipment": {
            "label_zh": "產線自動化設備",
            "label_en": "Line automation equipment",
            "summary_zh": "玻璃產線自動化、檢測與加工設備（非玻璃對手）。",
            "summary_en": "Glass-line automation, inspection, and processing tools — not glass rivals.",
        },
        "aftermarket": {
            "label_zh": "汽車玻璃售後",
            "label_en": "Auto-glass aftermarket",
            "summary_zh": "汽車玻璃替換與經銷通路（浮法建築客戶見客戶段）。",
            "summary_en": "Auto-glass replacement and dealer channels — float construction offtake sits on the customer stage.",
        },
    },
    "2025.HK": {
        "equipment": {
            "label_zh": "鑄造／產線設備",
            "label_en": "Casting / line equipment",
            "summary_zh": "缸體缸蓋鑄造與機加產線設備（非缸體對手）。",
            "summary_en": "Cylinder-block casting and machining line equipment — not block rivals.",
        },
    },
    # Batch 6g — Midea/Aux make compressors in-house; stage is external valves/motors/molding.
    "0300.HK": {
        "components": {
            "label_zh": "閥件／電機／注塑設備",
            "label_en": "Valves / motors / molding equipment",
            "summary_zh": "外部閥件、電機與注塑設備（美芝壓縮機自製不上階段）。",
            "summary_en": "External valves, motors, and molding equipment — captive GMCC compressors stay off stages.",
        },
    },
    "2580.HK": {
        "components": {
            "label_zh": "閥件／電機／注塑設備",
            "label_en": "Valves / motors / molding equipment",
            "summary_zh": "外部閥件、電機與注塑設備（自有壓縮機產能不上階段）。",
            "summary_en": "External valves, motors, and molding equipment — captive compressor capacity stays off stages.",
        },
    },
    "6690.HK": {
        "logistics": {
            "label_zh": "第三方物流",
            "label_en": "Third-party logistics",
            "summary_zh": "第三方倉配與快遞（日日順／統倉自營物流不上階段）。",
            "summary_en": "Third-party warehouse and express — RRS / Gooday captive logistics stays off stages.",
        },
    },
    # Batch 6h — offtake labels follow each miner's metal mix.
    "2899.HK": {
        "offtake": {
            "label_zh": "珠寶／銅材 offtake",
            "label_en": "Jewellery / copper offtake",
            "summary_zh": "黃金珠寶與銅材下游需求方（非礦業對手；紫金黃金國際不上階段）。",
            "summary_en": "Gold jewellery and copper downstream demand — not mining rivals; Zijin Gold stays off stages.",
        },
    },
    "3993.HK": {
        "offtake": {
            "label_zh": "銅材／電池 offtake",
            "label_en": "Copper / battery offtake",
            "summary_zh": "覆銅板、電氣設備與動力電池需求方（非礦業對手）。",
            "summary_en": "Copper-clad laminate, electrical equipment, and battery demand — not mining rivals.",
        },
    },
    # Batch 6e — Hesai sells lidar into ADAS / robotaxi stacks, not Tuhu aftermarket.
    "2525.HK": {
        "materials": {
            "label_zh": "晶圓／光學材料",
            "label_en": "Wafer / optical materials",
            "summary_zh": "車載激光雷達用晶圓代工與光學模組鄰近（非雷達對手）。",
            "summary_en": "Foundry and optical-module adjacency for auto lidar — not lidar rivals.",
        },
        "aftermarket": {
            "label_zh": "智駕方案客戶",
            "label_en": "ADAS / robotaxi customers",
            "summary_zh": "智駕方案與自動駕駛車隊客戶（非售後養護墊）。",
            "summary_en": "ADAS stack and robotaxi fleet customers — not aftermarket service pads.",
        },
    },
    # Batch 5l — Qinhuangdao coal / bulk port (not container e-comm pad).
    "3369.HK": {
        "carriers": {
            "label_zh": "乾散／能源海運客戶",
            "label_en": "Dry-bulk / energy marine customers",
            "summary_zh": "付碼頭費的乾散、能源海運與貨運客戶（非集裝箱船東／租箱）。",
            "summary_en": "Dry-bulk, energy marine, and freight customers paying terminal fees — not container liners or lessors.",
        },
        "inland-logistics": {
            "label_zh": "鐵路／機車疏運",
            "label_en": "Rail / locomotive hinterland",
            "summary_zh": "煤炭疏運鐵路、機車與鐵建（非快遞包裹網路）。",
            "summary_en": "Coal hinterland rail, locomotives, and rail construction — not parcel express networks.",
        },
        "energy": {
            "label_zh": "電力／能源客戶",
            "label_en": "Power / energy offtakers",
            "summary_zh": "燃煤發電等能源 offtaker（非電商貨主）。",
            "summary_en": "Thermal power and energy offtakers — not e-comm shippers.",
        },
        "shippers": {
            "label_zh": "煤炭貨主",
            "label_en": "Coal shippers",
            "summary_zh": "煤炭生產與出運貨主。",
            "summary_en": "Coal producers shipping through the port.",
        },
    },

}


HUB_MODEL_DESCRIPTION_OVERRIDES: dict[str, dict[str, str]] = {
    "3308.HK": {
        "description_zh": "關鍵材料／光纖 → 晶片／光電 → 模組組裝 → 電信／OEM 客戶 → 物流；同業光模組只列對手。",
        "description_en": "Materials/fiber → chips/opto → module assembly → carrier/OEM customers → logistics; peer optical modules on rival arc.",
    },
    "0763.HK": {
        "description_zh": "關鍵材料／光纖 → 晶片 → 整機／EMS → 電信客戶 → 物流；同業通訊設備只列對手。",
        "description_en": "Materials/fiber → chips → EMS/systems → carrier customers → logistics; peer telecom gear on rival arc.",
    },
    "6869.HK": {
        "description_zh": "能源／化工公用 → 拉絲特氣 → 光模組夥伴 → 電信／設備客戶 → 物流；光棒／光纖同業只列對手。",
        "description_en": "Energy/chem utilities → drawing specialty gases → optical-module partners → carrier/equipment customers → logistics; fiber/preform peers on rival arc.",
    },
    "2382.HK": {
        "description_zh": "材料／光纖 → 晶片 → EMS 組裝 → 消費電子 OEM → 物流；同業鏡頭模組只列對手。",
        "description_en": "Materials/fiber → chips → EMS → CE OEMs → logistics; peer lens modules on rival arc.",
    },
    "2018.HK": {
        "description_zh": "材料／光纖 → 晶片 → EMS／代工 → OEM／電信客戶 → 物流；同業精密零件只列對手。",
        "description_en": "Materials/fiber → chips → EMS → OEM/carrier customers → logistics; peer precision parts on rival arc.",
    },
    "0388.HK": {
        "description_zh": "會員／經紀 → 結算／託管銀行 → 交易科技 → 買方資管 → 上市發行人；國際交易所在對手弧。",
        "description_en": "Members/brokers → settlement/custody banks → trading tech → buy-side → issuers; peer exchanges on rival arc.",
    },
    "0981.HK": {
        "description_zh": "製程設備 → 晶圓／化學材料 → 封測夥伴 → 外部 fabless 客戶 → 終端平台；同業代工只列對手。",
        "description_en": "Equipment → wafers/chemicals → OSAT → external fabless customers → end platforms; peer foundries on rival arc.",
    },
    "1347.HK": {
        "description_zh": "製程設備 → 晶圓／化學材料 → 封測夥伴 → 外部 fabless 客戶 → 終端平台；同業代工只列對手。",
        "description_en": "Equipment → wafers/chemicals → OSAT → external fabless customers → end platforms; peer foundries on rival arc.",
    },
    "6809.HK": {
        "description_zh": "製程設備／材料 → 外部代工 → HBM／DRAM → 中國系統／整機客戶 → 電子通路／經銷；同業介面設計只列對手。",
        "description_en": "Equipment/materials → external foundry → HBM/DRAM → China system OEMs → electronics distribution; memory-interface peers on rival arc.",
    },
    "3986.HK": {
        "description_zh": "製程設備／材料 → 外部代工 → HBM／DRAM → 中國系統／整機客戶 → 電子通路／經銷；同業NOR／MCU只列對手。",
        "description_en": "Equipment/materials → external foundry → HBM/DRAM → China system OEMs → electronics distribution; NOR/MCU peers on rival arc.",
    },
    "0501.HK": {
        "description_zh": "製程設備／材料 → 外部代工 → HBM／DRAM → 中國系統／整機客戶 → 電子通路／經銷；同業CIS只列對手。",
        "description_en": "Equipment/materials → external foundry → HBM/DRAM → China system OEMs → electronics distribution; CIS peers on rival arc.",
    },
    "0883.HK": {
        "description_zh": "外部油服 → 原油海運／外輸 → 中游港口船運 → 煉化／化工下游客戶 → 零售能源客戶。",
        "description_en": "External OFS → crude marine/export → midstream ports/shipping → refining/chem offtakers → retail energy.",
    },
"0778.HK": {
        "description_zh": "工程總包 → 樓宇能源 → 物業數位／IoT → 品牌／餐飲租戶 → 銀行融資。",
        "description_en": "Contractors → building energy → proptech/IoT → brand/F&B tenants → bank financing.",
    },
"1530.HK": {
        "description_zh": "外部 CDMO／工具 → 生物製程產能 → 臨床 CRO → 醫藥批發 → 保險支付方；同業創新藥企只列對手。",
        "description_en": "External CDMO/tools → biologics capacity → clinical CRO → wholesale → insurance payers; peer innovators on rival arc.",
    },
"6066.HK": {
        "description_zh": "交易所／清算託管 → 銀行融資 → 交易科技 → 機構客戶 → 零售流量入口；同業券商只列對手。",
        "description_en": "Exchange/clearing custody → bank funding → trading tech → institutional clients → retail traffic; peer brokers on rival arc.",
    },
"6821.HK": {
        "description_zh": "樓宇能源 → 數位／雲科技 → 創新生技客戶 → 冷鏈／快遞 → 銀行融資；同業 CXO 只列對手。",
        "description_en": "Building energy → digital/cloud → biotech customers → cold-chain/express → bank funding; peer CXOs on rival arc.",
    },
"1548.HK": {
        "description_zh": "樓宇能源 → 數位／雲科技 → 創新生技客戶 → 冷鏈／快遞 → 銀行融資；同業 CXO 只列對手。",
        "description_en": "Building energy → digital/cloud → biotech customers → cold-chain/express → bank funding; peer CXOs on rival arc.",
    },
"2268.HK": {
        "description_zh": "樓宇能源 → 數位／雲科技 → 創新生技客戶 → 冷鏈／快遞 → 銀行融資；同業 CXO 只列對手，集團姊妹不上階段。",
        "description_en": "Building energy → digital/cloud → biotech customers → cold-chain/express → bank funding; peer CXOs on rival arc, sisters off stages.",
    },
"3759.HK": {
        "description_zh": "樓宇能源 → 數位／雲科技 → 創新生技客戶 → 冷鏈／快遞 → 銀行融資；同業 CXO 只列對手。",
        "description_en": "Building energy → digital/cloud → biotech customers → cold-chain/express → bank funding; peer CXOs on rival arc.",
    },
"2269.HK": {
        "description_zh": "樓宇能源 → 數位／雲科技 → 創新生技客戶 → 冷鏈／快遞 → 銀行融資；同業 CXO 只列對手，集團姊妹不上階段。",
        "description_en": "Building energy → digital/cloud → biotech customers → cold-chain/express → bank funding; peer CXOs on rival arc, sisters off stages.",
    },
"2359.HK": {
        "description_zh": "樓宇能源 → 數位／雲科技 → 創新生技客戶 → 冷鏈／快遞 → 銀行融資；同業 CXO 只列對手，集團姊妹不上階段。",
        "description_en": "Building energy → digital/cloud → biotech customers → cold-chain/express → bank funding; peer CXOs on rival arc, sisters off stages.",
    },
"6099.HK": {
        "description_zh": "交易所／清算託管 → 銀行融資 → 交易科技 → 機構客戶 → 零售流量入口；同業券商只列對手。",
        "description_en": "Exchange/clearing custody → bank funding → trading tech → institutional clients → retail traffic; peer brokers on rival arc.",
    },
"3908.HK": {
        "description_zh": "交易所／清算託管 → 銀行融資 → 交易科技 → 機構客戶 → 零售流量入口；同業券商只列對手。",
        "description_en": "Exchange/clearing custody → bank funding → trading tech → institutional clients → retail traffic; peer brokers on rival arc.",
    },
"6886.HK": {
        "description_zh": "交易所／清算託管 → 銀行融資 → 交易科技 → 機構客戶 → 零售流量入口；同業券商只列對手。",
        "description_en": "Exchange/clearing custody → bank funding → trading tech → institutional clients → retail traffic; peer brokers on rival arc.",
    },
"1776.HK": {
        "description_zh": "交易所／清算託管 → 銀行融資 → 交易科技 → 機構客戶 → 零售流量入口；同業券商只列對手。",
        "description_en": "Exchange/clearing custody → bank funding → trading tech → institutional clients → retail traffic; peer brokers on rival arc.",
    },
"2611.HK": {
        "description_zh": "交易所／清算託管 → 銀行融資 → 交易科技 → 機構客戶 → 零售流量入口；同業券商只列對手。",
        "description_en": "Exchange/clearing custody → bank funding → trading tech → institutional clients → retail traffic; peer brokers on rival arc.",
    },
"6030.HK": {
        "description_zh": "交易所／清算託管 → 銀行融資 → 交易科技 → 機構客戶 → 零售流量入口；同業券商只列對手。",
        "description_en": "Exchange/clearing custody → bank funding → trading tech → institutional clients → retail traffic; peer brokers on rival arc.",
    },
"9688.HK": {
        "description_zh": "外部 CDMO／工具 → 生物製程產能 → 臨床 CRO → 醫藥批發 → 保險支付方；同業創新藥企只列對手。",
        "description_en": "External CDMO/tools → biologics capacity → clinical CRO → wholesale → insurance payers; peer innovators on rival arc.",
    },
"9995.HK": {
        "description_zh": "外部 CDMO／工具 → 生物製程產能 → 臨床 CRO → 醫藥批發 → 保險支付方；同業創新藥企只列對手。",
        "description_en": "External CDMO/tools → biologics capacity → clinical CRO → wholesale → insurance payers; peer innovators on rival arc.",
    },
"9926.HK": {
        "description_zh": "外部 CDMO／工具 → 生物製程產能 → 臨床 CRO → 醫藥批發 → 保險支付方；同業創新藥企只列對手。",
        "description_en": "External CDMO/tools → biologics capacity → clinical CRO → wholesale → insurance payers; peer innovators on rival arc.",
    },
"1801.HK": {
        "description_zh": "外部 CDMO／工具 → 生物製程產能 → 臨床 CRO → 醫藥批發 → 保險支付方；同業創新藥企只列對手。",
        "description_en": "External CDMO/tools → biologics capacity → clinical CRO → wholesale → insurance payers; peer innovators on rival arc.",
    },
"6160.HK": {
        "description_zh": "外部 CDMO／工具 → 生物製程產能 → 臨床 CRO → 醫藥批發 → 保險支付方；同業創新藥企只列對手。",
        "description_en": "External CDMO/tools → biologics capacity → clinical CRO → wholesale → insurance payers; peer innovators on rival arc.",
    },
"2778.HK": {
        "description_zh": "寫字樓為主組合：工程總包 → 樓宇能源 → 物業數位／IoT → 品牌／餐飲租戶 → 銀行融資；對手為辦公／綜合業主（非零售 REIT 弧）；發起人附屬不上階段。",
        "description_en": "Office-led portfolio: contractors → building energy → proptech/IoT → brand/F&B tenants → bank financing; rivals are office/mixed landlords (not retail REIT arc); sponsor affiliate off stages.",
    },
"0101.HK": {
        "description_zh": "工程總包 → 樓宇能源 → 物業數位／IoT → 品牌／餐飲租戶 → 銀行融資；集團控股附屬不上階段。",
        "description_en": "Contractors → building energy → proptech/IoT → brand/F&B tenants → bank financing; group holdings affiliate off stages.",
    },
"1997.HK": {
        "description_zh": "工程總包 → 樓宇能源 → 物業數位／IoT → 品牌／餐飲租戶 → 銀行融資；集團控股附屬不上階段。",
        "description_en": "Contractors → building energy → proptech/IoT → brand/F&B tenants → bank financing; group holdings affiliate off stages.",
    },
"0823.HK": {
        "description_zh": "工程總包 → 樓宇能源 → 物業數位／IoT → 品牌／餐飲租戶 → 銀行融資；同業 REIT／業主只列對手。",
        "description_en": "Contractors → building energy → proptech/IoT → brand/F&B tenants → bank financing; peer REIT/landlords on rival arc.",
    },
    "0386.HK": {
        "description_zh": "外部油服 → 原油海運／貿易物流 → 油品運輸 → 化工下游客戶 → 零售能源客戶。",
        "description_en": "External OFS → crude marine/trade logistics → product transport → chem offtakers → retail energy.",
    },
    "9618.HK": {
        "description_zh": "品牌／賣家供應 → 外部倉儲港口幹線物流 → 銀行支付軌道 → 外部廣告流量 → 獨立快遞最後一哩（京東物流／京東健康不進階段或對手弧）。",
        "description_en": "Brand/seller supply → external warehouse/port/linehaul → bank payment rails → external ad traffic → independent express last-mile (JD Logistics/JD Health stay off stages and rival arc).",
    },
    "2883.HK": {
        "description_zh": "動力／重機裝備 → 專項工程承包 → 上游油氣客戶 → 港口／海運 → 電／核電／航煤客戶；油服同業只列對手。",
        "description_en": "Power/heavy equipment → project EPC → upstream E&P customers → port/marine → power/nuclear/jet customers; OFS peers on rival arc.",
    },
    "0016.HK": {
        "description_zh": "建材 → 工程承包 → 銀行融資 → 銷售／行銷到達 → 零售租戶；同業開發商只列對手。",
        "description_en": "Materials → contractors → bank financing → sales/marketing reach → retail tenants; peer developers on rival arc.",
    },
    "1109.HK": {
        "description_zh": "建材 → 工程承包 → 銀行融資 → 銷售／行銷到達 → 零售租戶；同業開發商只列對手；集團物管不上階段。",
        "description_en": "Materials → contractors → bank financing → sales/marketing reach → retail tenants; peer developers on rival arc; group PM off stages.",
    },
    "1113.HK": {
        "description_zh": "建材 → 工程承包 → 銀行融資 → 銷售／行銷到達 → 零售租戶；同業開發商只列對手。",
        "description_en": "Materials → contractors → bank financing → sales/marketing reach → retail tenants; peer developers on rival arc.",
    },
    "1972.HK": {
        "description_zh": "建材 → 工程承包 → 銀行融資 → 銷售／行銷到達 → 零售租戶；同業開發商只列對手。",
        "description_en": "Materials → contractors → bank financing → sales/marketing reach → retail tenants; peer developers on rival arc.",
    },
    "0688.HK": {
        "description_zh": "建材 → 工程承包 → 銀行融資 → 銷售／行銷到達 → 零售租戶；同業開發商只列對手。",
        "description_en": "Materials → contractors → bank financing → sales/marketing reach → retail tenants; peer developers on rival arc.",
    },
    "0012.HK": {
        "description_zh": "建材 → 工程承包 → 銀行融資 → 銷售／行銷到達 → 零售租戶；同業開發商只列對手。",
        "description_en": "Materials → contractors → bank financing → sales/marketing reach → retail tenants; peer developers on rival arc.",
    },
    "0083.HK": {
        "description_zh": "建材 → 工程承包 → 銀行融資 → 銷售／行銷到達 → 零售租戶；同業開發商只列對手。",
        "description_en": "Materials → contractors → bank financing → sales/marketing reach → retail tenants; peer developers on rival arc.",
    },
    "1209.HK": {
        "description_zh": "樓宇能源 → 物業數位／IoT → 物業保險 → 社區增值夥伴 → 外部開發商業主；集團置地附屬不上階段。",
        "description_en": "Building energy → proptech/IoT → insurance → community VAS → external developer owners; group land affiliate off stages.",
    },
    "6098.HK": {
        "description_zh": "樓宇能源 → 物業數位／IoT → 物業保險 → 社區增值夥伴 → 外部開發商業主；集團控股附屬不上階段。",
        "description_en": "Building energy → proptech/IoT → insurance → community VAS → external developer owners; group holdings affiliate off stages.",
    },
    "2869.HK": {
        "description_zh": "樓宇能源 → 物業數位／IoT → 物業保險 → 社區增值夥伴 → 外部開發商業主；集團開發附屬不上階段。",
        "description_en": "Building energy → proptech/IoT → insurance → community VAS → external developer owners; group developer affiliate off stages.",
    },
    "2669.HK": {
        "description_zh": "樓宇能源 → 物業數位／IoT → 物業保險 → 社區增值夥伴 → 外部開發商業主；中海發展附屬不上階段。",
        "description_en": "Building energy → proptech/IoT → insurance → community VAS → external developer owners; COLI affiliate off stages.",
    },
    "3316.HK": {
        "description_zh": "樓宇能源 → 物業數位／IoT → 物業保險 → 社區增值夥伴 → 外部開發商業主。",
        "description_en": "Building energy → proptech/IoT → insurance → community VAS → external developer owners.",
    },
    "0992.HK": {
        "description_zh": "材料／晶圓 → 零組件 → EMS 組裝 → 物流 → 電信／零售通路；同業 OEM 只列對手。",
        "description_en": "Materials/wafers → components → EMS → logistics → carrier/retail; peer OEMs on rival arc.",
    },
    "0285.HK": {
        "description_zh": "材料／晶圓 → 零組件 → 品牌 OEM 客戶 → 物流 → 電信／電商通路；同業 EMS 只列對手。",
        "description_en": "Materials/wafers → components → brand OEM customers → logistics → carrier/e-comm; peer EMS on rival arc.",
    },
    "3296.HK": {
        "description_zh": "材料／晶圓 → 零組件 → 品牌 OEM 客戶 → 物流 → 電信／電商通路；同業 ODM／EMS 只列對手。",
        "description_en": "Materials/wafers → components → brand OEM customers → logistics → carrier/e-comm; peer ODM/EMS on rival arc.",
    },
    "2038.HK": {
        "description_zh": "材料／晶圓 → 零組件 → 品牌 OEM 客戶 → 物流 → 電信／電商通路；同業 EMS 只列對手。",
        "description_en": "Materials/wafers → components → brand OEM customers → logistics → carrier/e-comm; peer EMS on rival arc.",
    },
    "1070.HK": {
        "description_zh": "材料／晶圓 → 零組件 → EMS 組裝 → 物流 → 電信／零售通路；同業 OEM 只列對手。",
        "description_en": "Materials/wafers → components → EMS → logistics → carrier/retail; peer OEMs on rival arc.",
    },
    "3750.HK": {
        "description_zh": "鋰鎳鈷材料 → 電芯製程設備 → 隔膜／電解液／負極 → 整車 OEM 客戶 → 電池成品物流；同業電池只列對手。",
        "description_en": "Li/Ni/Co materials → cell process equipment → separator/electrolyte/anode → auto OEM customers → finished-battery logistics; peer batteries on rival arc.",
    },
    "2015.HK": {
        "description_zh": "原材料／礦 → 電池與 Tier-1 → 車身／底盤 Tier-1 → 經銷交付 → 充電／能源（主自製整車，非 EMS）。",
        "description_en": "Materials → battery/Tier-1 → body/chassis Tier-1 → dealers → charging/energy (self-assembled OEM, not EMS).",
    },
    "9868.HK": {
        "description_zh": "原材料／礦 → 電池與 Tier-1 → 車身／底盤 Tier-1 → 經銷交付 → 充電／能源（主自製整車，非 EMS）。",
        "description_en": "Materials → battery/Tier-1 → body/chassis Tier-1 → dealers → charging/energy (self-assembled OEM, not EMS).",
    },
    "9866.HK": {
        "description_zh": "原材料／礦 → 電池與 Tier-1 → 車身／底盤 Tier-1 → 經銷交付 → 充電／能源（主自製整車，非 EMS）。",
        "description_en": "Materials → battery/Tier-1 → body/chassis Tier-1 → dealers → charging/energy (self-assembled OEM, not EMS).",
    },
    "0175.HK": {
        "description_zh": "原材料／礦 → 電池與 Tier-1 → 車身／底盤 Tier-1 → 經銷交付 → 充電／能源（主自製整車，非 EMS）。",
        "description_en": "Materials → battery/Tier-1 → body/chassis Tier-1 → dealers → charging/energy (self-assembled OEM, not EMS).",
    },
    "1211.HK": {
        "description_zh": "原材料／礦 → 電池與 Tier-1 → 車身／底盤 Tier-1 → 經銷交付 → 充電／能源服務（主自製整車，非 EMS）。",
        "description_en": "Materials → battery/Tier-1 → body/chassis Tier-1 → dealers → charging/energy (self-assembled OEM, not EMS).",
    },
    "2333.HK": {
        "description_zh": "原材料／礦 → 電池與 Tier-1 → 車身／底盤 Tier-1 → 經銷交付 → 充電／能源（主自製整車，非 EMS）。",
        "description_en": "Materials → battery/Tier-1 → body/chassis Tier-1 → dealers → charging/energy (self-assembled OEM, not EMS).",
    },
    "9927.HK": {
        "description_zh": "原材料／礦 → 電池與 Tier-1 → 車身／底盤 Tier-1 → 經銷交付 → 充電／能源（主自製整車，非 EMS）。",
        "description_en": "Materials → battery/Tier-1 → body/chassis Tier-1 → dealers → charging/energy (self-assembled OEM, not EMS).",
    },
    "2238.HK": {
        "description_zh": "原材料／礦 → 電池與 Tier-1 → 車身／底盤 Tier-1 → 經銷交付 → 充電／能源（主自製整車，非 EMS）。",
        "description_en": "Materials → battery/Tier-1 → body/chassis Tier-1 → dealers → charging/energy (self-assembled OEM, not EMS).",
    },
    "1114.HK": {
        "description_zh": "原材料／礦 → 電池與 Tier-1 → 車身／底盤 Tier-1 → 經銷交付 → 充電／能源（主自製整車，非 EMS）。",
        "description_en": "Materials → battery/Tier-1 → body/chassis Tier-1 → dealers → charging/energy (self-assembled OEM, not EMS).",
    },
    "3606.HK": {
        "description_zh": "建材／鋼鋁材料 → 成型／產線設備 → 整車 OEM 客戶 → 售後通路 → 工業物流（汽車玻璃；信義只列對手）。",
        "description_en": "Building / steel-aluminum materials → forming equipment → OEM customers → aftermarket → logistics (auto glass; Xinyi rivals only).",
    },
    "0425.HK": {
        "description_zh": "鋼鋁／材料 → 注塑／產線設備 → 整車 OEM 客戶 → 售後通路 → 工業物流（外飾件；自有飾條不上階段）。",
        "description_en": "Steel/aluminum → molding equipment → OEM customers → aftermarket → logistics (exterior trim; own trim stays off stages).",
    },
    "2525.HK": {
        "description_zh": "晶圓／光學材料 → 產線／封裝設備 → 整車 OEM 客戶 → 智駕方案客戶 → 工業物流（車載激光雷達；自有雷達不上階段）。",
        "description_en": "Wafer/optics → line/packaging equipment → OEM customers → ADAS customers → logistics (auto lidar; own lidar stays off stages).",
    },
    "0179.HK": {
        "description_zh": "鋼鋁／材料 → 產線設備 → 整車 OEM 客戶 → 售後通路 → 工業物流（車用微電機；自有電機不上階段）。",
        "description_en": "Steel/aluminum → line equipment → OEM customers → aftermarket → logistics (auto micro-motors; own motors stay off stages).",
    },
    "1316.HK": {
        "description_zh": "鋼鋁／材料 → 產線設備 → 整車 OEM 客戶 → 售後通路 → 工業物流（轉向系統；世寶只列對手）。",
        "description_en": "Steel/aluminum → line equipment → OEM customers → aftermarket → logistics (steering; Shibao rivals only).",
    },
    "0868.HK": {
        "description_zh": "純鹼／窯爐燃氣 → 產線設備 → 建築／整車客戶 → 汽車玻璃售後 → 工業物流（浮法與汽車玻璃；福耀／旗濱只列對手）。",
        "description_en": "Soda ash / furnace gas → line equipment → construction/auto customers → auto-glass aftermarket → logistics (float and auto glass; Fuyao and Kibing rivals only).",
    },
    "2025.HK": {
        "description_zh": "鋼鋁／材料 → 鑄造／產線設備 → 整車 OEM 客戶 → 售後通路 → 工業物流（缸體／缸蓋；自有鑄件不上階段）。",
        "description_en": "Steel/aluminum → casting / line equipment → OEM customers → aftermarket → logistics (cylinder blocks/heads; own castings stay off stages).",
    },
    "1057.HK": {
        "description_zh": "鋼鋁／材料 → 產線設備 → 整車 OEM 客戶 → 售後通路 → 工業物流（轉向系統；耐世特只列對手）。",
        "description_en": "Steel/aluminum → line equipment → OEM customers → aftermarket → logistics (steering; Nexteer rivals only).",
    },
    "0300.HK": {
        "description_zh": "銅鋁鋼材 → 閥件／電機／注塑設備 → 零售／電商通路 → 第三方物流（智能家居為主；美芝壓縮機自製不上階段）。",
        "description_en": "Copper/aluminum/steel → valves/motors/molding → retail channels → third-party logistics (smart home core; captive GMCC compressors stay off stages).",
    },
    "6690.HK": {
        "description_zh": "銅鋁鋼材 → 壓縮機／閥件／電機 → 零售／電商通路 → 第三方物流（冰箱／洗衣／空調／廚電；日日順自營物流不上階段）。",
        "description_en": "Copper/aluminum/steel → compressors/valves/motors → retail channels → third-party logistics (fridge/washer/AC/kitchen; RRS captive logistics stays off stages).",
    },
    "0921.HK": {
        "description_zh": "銅鋁鋼材 → 壓縮機／閥件／電機 → 零售／電商通路 → 第三方物流（暖通＋冰洗；海信日立合併附屬不上階段）。",
        "description_en": "Copper/aluminum/steel → compressors/valves/motors → retail channels → third-party logistics (HVAC plus fridge/washer; Hisense Hitachi affiliate stays off stages).",
    },
    "2580.HK": {
        "description_zh": "銅鋁鋼材 → 閥件／電機／注塑設備 → 零售／電商通路 → 第三方物流（家用與中央空調；自有壓縮機產能不上階段）。",
        "description_en": "Copper/aluminum/steel → valves/motors/molding → retail channels → third-party logistics (residential and central AC; captive compressor capacity stays off stages).",
    },
    "2899.HK": {
        "description_zh": "礦山設備 → 選冶化學品 → 礦山電力／能源 → 港口／海運物流 → 珠寶／銅材 offtake（多金屬；紫金黃金國際附屬不上階段）。",
        "description_en": "Mining equipment → process chemicals → mine power → port logistics → jewellery / copper offtake (diversified metals; Zijin Gold affiliate stays off stages).",
    },
    "3993.HK": {
        "description_zh": "礦山設備 → 選冶化學品 → 礦山電力／能源 → 港口／海運物流 → 銅材／電池 offtake（銅鈷鉬鈮；自有礦山不上階段）。",
        "description_en": "Mining equipment → process chemicals → mine power → port logistics → copper / battery offtake (copper, cobalt, moly, niobium; own mines stay off stages).",
    },
    "3369.HK": {
        "description_zh": "碼頭設備／港口工程 → 乾散／能源海運客戶 → 鐵路／機車疏運 → 電力 offtaker → 煤炭貨主；同業港口只列對手。",
        "description_en": "Terminal equipment / port engineering → dry-bulk/energy marine customers → rail/locomotive hinterland → power offtakers → coal shippers; peer ports on rival arc only.",
    },

}


def apply_hub_stage_label_overrides(seed: dict) -> dict:
    """Relabel selected stages and refresh player roles to match new labels."""
    ticker = seed.get("ticker") or ""
    model_patch = HUB_MODEL_DESCRIPTION_OVERRIDES.get(ticker) or {}
    if model_patch and isinstance(seed.get("model"), dict):
        if model_patch.get("description_zh"):
            seed["model"]["description_zh"] = traditionalize(model_patch["description_zh"])
        if model_patch.get("description_en"):
            seed["model"]["description_en"] = model_patch["description_en"]
    overrides = HUB_STAGE_LABEL_OVERRIDES.get(ticker) or {}
    if not overrides:
        return seed
    for stage in seed.get("stages") or []:
        sid = stage.get("id") or ""
        patch = overrides.get(sid)
        if not patch:
            continue
        if patch.get("label_zh"):
            stage["label_zh"] = traditionalize(patch["label_zh"])
        if patch.get("label_en"):
            stage["label_en"] = patch["label_en"]
        if patch.get("summary_zh"):
            stage["summary_zh"] = traditionalize(patch["summary_zh"])
        if patch.get("summary_en"):
            stage["summary_en"] = patch["summary_en"]
        label_zh = stage["label_zh"]
        label_en = stage["label_en"]
        for p in stage.get("players") or []:
            role_zh, role_en = player_role(
                label_zh, label_en, p.get("name_zh") or "", p.get("name_en") or ""
            )
            p["role_zh"] = role_zh
            p["role_en"] = role_en
    return seed


def patch_seed_source(seed: dict) -> dict:
    src = dict(seed.get("source") or {})
    src["type"] = "curated"
    src["basis"] = (
        "Industry value-chain template + curated product/market rivals for HK SC hubs "
        "(MVP + ≥HKD 100B bank cascade). Not a live supplier API dump. Prefer .HK dual-list "
        "counters on HK pages. Preview-before-merge."
    )
    src["notes_zh"] = traditionalize(
        "本頁為港股供應鏈／競爭策展種子（產業價值鏈模板＋人工策展對手）。"
        "未呼叫即時供應商 API；FMP 同業名單不作價值鏈依據。雙重上市優先港股 .HK 代號。"
        "若主力市場在中國／亞洲，階段玩家與對手優先中港／區域上市，不以美股公司名單灌水。"
        "競爭對手採產品／市場真實對手原則（參考美股 AAPL 教訓）。"
    )
    src["notes_en"] = (
        "HK curated supply-chain seed (industry value-chain template + curated rivals). "
        "No live supplier API. Dual-listed names prefer .HK. When the major market is China/Asia, "
        "stage players and rivals prefer CN/HK/regional listings — not US-company dumps. "
        "Competitors follow true product/market rivalry (AAPL lesson)."
    )
    src["competitorRationale_zh"] = traditionalize(
        "競爭弧只列主力市場真實產品對手；階段玩家與對手分開；雙重上市優先 .HK；中國市場不以美股節點為預設。"
    )
    src["competitorRationale_en"] = (
        "Rival arc = true product rivals in the major market; stages ≠ rivals; dual listings "
        "prefer .HK; China-facing hubs are not US-node dumps."
    )
    refs = [
        "Industry model via TICKER_MODEL (HK SC)",
        "HKEX listings + hk_market_dcf.json / expansion hub rows",
        "AAPL curated seed shape (schema reference)",
        "docs/hk-supply-chain-plan.md + HK BM-first cascade",
    ]
    src["references"] = refs
    seed["source"] = src
    return seed


def _hkex_ordinary_shares(capital_row: dict) -> int | None:
    """Issuer-wide ordinary shares outstanding (issued − treasury) from HKEX monthly return."""
    classes = capital_row.get("classes") or []
    if not classes:
        return None
    total = 0
    for row in classes:
        if not isinstance(row, dict) or row.get("type") != "ordinary":
            return None
        issued = row.get("issuedShares")
        treasury = row.get("treasuryShares") or 0
        if not isinstance(issued, int) or issued <= 0:
            return None
        if not isinstance(treasury, int) or treasury < 0 or treasury > issued:
            return None
        total += issued - treasury
    return total if total > 0 else None


def load_hkex_share_capital_shares() -> dict[str, int]:
    """Map .HK ticker → official ordinary shares outstanding from cache/hkex_share_capital.json."""
    if not HK_SHARE_CAPITAL_PATH.exists():
        return {}
    raw = load_json(HK_SHARE_CAPITAL_PATH)
    out: dict[str, int] = {}
    for ticker, row in (raw or {}).items():
        if not str(ticker).endswith(".HK") or not isinstance(row, dict):
            continue
        if row.get("coverage") != "allOrdinaryShareClasses":
            continue
        shares = _hkex_ordinary_shares(row)
        if shares is not None:
            out[str(ticker).strip().upper()] = shares
    return out


def patch_quotes(pack: dict, hkex_shares: dict[str, int] | None = None) -> dict:
    """Patch quote notes and recompute .HK mcaps from HKEX share capital × EOD price.

    Expansion / provider mcaps can retain rejected share counts (e.g. COMEC 0317.HK).
    When official monthly-return capital exists and the quote has a price, prefer
    price × issuer-wide ordinary shares (HKD millions).
    """
    pack = dict(pack)
    quotes = dict(pack.get("quotes") or {})
    shares_map = hkex_shares if hkex_shares is not None else load_hkex_share_capital_shares()
    for ticker, q in list(quotes.items()):
        if not str(ticker).endswith(".HK") or not isinstance(q, dict):
            continue
        shares = shares_map.get(str(ticker).strip().upper())
        price = q.get("price")
        if shares is None or price is None:
            continue
        try:
            px = float(price)
        except (TypeError, ValueError):
            continue
        if px <= 0:
            continue
        fixed = dict(q)
        fixed["mcap"] = round(px * shares / 1e6, 1)
        quotes[ticker] = fixed
    pack["quotes"] = quotes
    pack["notes_en"] = (
        "changePct from last two EOD closes in price_charts when present; mcap from HK/US "
        "universe overlays in native listing-currency millions (.HK HKD; CNY/TWD/JPY/SGD peers; "
        "USD US). For .HK names with cache/hkex_share_capital.json evidence, mcap is recomputed "
        "as EOD price × issuer-wide ordinary shares (overrides rejected provider share counts). "
        "Missing stays null. No live FMP per pageview."
    )
    pack["notes_zh"] = traditionalize(
        "漲跌%取自 price_charts 最近兩日收盤（若有）；市值取自港股／美股宇宙覆寫之上市幣別百萬"
        "（.HK 港元，同業 CNY/TWD/JPY/SGD，美股美元）。若有 hkex_share_capital 官方股本，"
        "則以收盤價×已發行普通股（扣庫存）重算市值，覆蓋被否決的供應商股數。"
        "缺資料維持 null，不造假。頁面不打即時 FMP。"
    )
    return pack


def _load_expansion_stocks() -> dict[str, dict]:
    exp_path = ROOT / "hkex_expansion_data.js"
    if not exp_path.exists():
        return {}
    text = exp_path.read_text(encoding="utf-8")
    start = text.find("{")
    end = text.rfind("}")
    if start < 0 or end <= start:
        return {}
    return (json.loads(text[start : end + 1]).get("stocks") or {})


def load_hub_rows(hubs: list[str] | None = None) -> dict[str, dict]:
    """Load hub fundamentals from hk_market_dcf, else expansion + hkex_universe."""
    targets = hubs or ALL_HK_SC_HUBS
    core = load_json(HK_MARKET_PATH)
    exp = _load_expansion_stocks()
    uni = {
        (s.get("ticker") or "").strip().upper(): s
        for s in (load_json(HK_UNIVERSE_PATH).get("stocks") or [])
        if s.get("ticker")
    }
    rows: dict[str, dict] = {}
    for t in targets:
        s = dict(core.get(t) or {})
        if not s:
            e = dict(exp.get(t) or {})
            u = uni.get(t) or {}
            if not e and not u:
                raise SystemExit(f"Missing hub fundamentals for {t} (core/expansion/universe)")
            s = {
                "sector": e.get("sector") or u.get("sector") or "",
                "industry": e.get("industry") or u.get("industry") or "",
                "company_name": e.get("company_name") or e.get("name") or u.get("name_en") or t,
                "name_en": u.get("name_en") or e.get("company_name") or e.get("name") or t,
                "name_zh": u.get("name_zh") or e.get("name_zh") or u.get("name") or t,
                "mcap": e.get("mcap"),
            }
        rows[t] = {
            "ticker": t,
            "sector": s.get("sector") or "",
            "industry": s.get("industry") or "",
            "name": s.get("company_name") or s.get("name_en") or s.get("name") or t,
            "name_zh": s.get("name_zh") or s.get("name") or t,
            "exchange": "HKEX",
            "marketCap": float(s["mcap"]) * 1e6 if s.get("mcap") is not None else 0.0,
        }
    return rows


def build_universe_tickers_and_mcap() -> tuple[set[str], dict[str, float | None]]:
    """HK ∪ US tickers for listedInApp; mcap in millions (native listing currency)."""
    tickers: set[str] = set()
    mcap: dict[str, float | None] = {}

    hk_uni = load_json(HK_UNIVERSE_PATH)
    for s in hk_uni.get("stocks") or []:
        t = (s.get("ticker") or "").strip().upper()
        if t:
            tickers.add(t)

    core = load_json(HK_MARKET_PATH)
    for t, s in core.items():
        if not str(t).endswith(".HK"):
            continue
        tickers.add(t)
        if s.get("mcap") is not None:
            mcap[t] = round(float(s["mcap"]), 1)

    # Expansion mcaps (HKD millions) without live FMP
    for t, s in _load_expansion_stocks().items():
        tickers.add(t)
        if t not in mcap and isinstance(s, dict) and s.get("mcap") is not None:
            mcap[t] = round(float(s["mcap"]), 1)

    us = load_json(UNIVERSE_PATH)
    for r in us.get("stocks") or []:
        t = r.get("ticker")
        if not t:
            continue
        tickers.add(t)
        if r.get("marketCap") is not None:
            mcap[t] = round(float(r["marketCap"]) / 1e6, 1)

    return tickers, mcap


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--only", default="")
    parser.add_argument(
        "--overwrite-existing",
        action="store_true",
        help="Rewrite seeds even if cache/supply-chain/{TICKER}.json already exists",
    )
    args = parser.parse_args()

    _assert_short_brand_en()

    for path in (TMP_ENT, TMP_PLAYERS, TMP_OVERRIDES, TMP_COMPS):
        if not path.exists():
            raise SystemExit(f"Missing catalog {path}; run prep_hk_mvp_catalogs.py first.")

    entities = load_json(TMP_ENT)
    players_by_model = load_json(TMP_PLAYERS)
    overrides = load_json(TMP_OVERRIDES)
    competitors = load_json(TMP_COMPS)
    today = date.today().isoformat()
    only = {t.strip().upper() for t in args.only.split(",") if t.strip()}
    written: list[str] = []
    skipped_existing: list[str] = []
    failures: list[tuple[str, list[str]]] = []

    targets = list(ALL_HK_SC_HUBS)
    if only:
        targets = [t for t in ALL_HK_SC_HUBS if t in only]
        missing = sorted(only - set(targets))
        if missing:
            raise SystemExit(f"--only tickers not in ALL_HK_SC_HUBS: {missing}")

    hub_rows = load_hub_rows(targets)
    universe_tickers, mcap_millions = build_universe_tickers_and_mcap()
    hkex_shares = load_hkex_share_capital_shares()
    universe_by_ticker = {t: hub_rows[t] for t in hub_rows}
    # Also pass US rows for entity name fallbacks when needed
    for r in load_json(UNIVERSE_PATH).get("stocks") or []:
        universe_by_ticker.setdefault(r["ticker"], r)

    for ticker in targets:
        seed_path = CACHE_DIR / f"{ticker}.json"
        if seed_path.exists() and not args.overwrite_existing:
            skipped_existing.append(ticker)
            continue
        if ticker not in competitors or len(competitors[ticker]) < 1:
            failures.append((ticker, ["competitors:missing-or-short"]))
            continue
        row = hub_rows[ticker]
        seed = build_seed(
            row,
            entities,
            players_by_model,
            overrides,
            competitors,
            universe_tickers,
            today,
            universe_by_ticker,
        )
        seed = patch_seed_source(seed)
        seed = apply_hub_stage_label_overrides(seed)
        errors = validate_seed(seed)
        if errors:
            failures.append((ticker, errors))
            continue
        quotes = patch_quotes(build_quotes(seed, mcap_millions, today), hkex_shares)
        if not args.dry_run:
            write_json(seed_path, seed)
            write_json(CACHE_DIR / f"{ticker}.quotes.json", quotes)
        written.append(ticker)

    summary = {
        "batch": "hk-sc",
        "hubs": targets,
        "written": written,
        "skippedExisting": skipped_existing,
        "failures": [{"ticker": t, "errors": e} for t, e in failures],
        "updatedAt": today,
    }
    if not args.dry_run:
        write_json(SUMMARY_PATH, summary)
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
