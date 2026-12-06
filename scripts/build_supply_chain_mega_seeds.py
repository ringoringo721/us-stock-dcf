#!/usr/bin/env python3
"""Build curated supply-chain seeds for US listings with marketCap ≥ $100B.

Gemini drafts were preferred but unavailable (AI Studio credits depleted);
this builder uses industry value-chain templates + curated competitor sets.
Marks source.type = curated after automated schema/繁中 gates.
Does not overwrite AAPL.json (already curated on main).
"""

from __future__ import annotations

import argparse
import json
import re
import unicodedata
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from scripts.supply_chain.models import (  # noqa: E402
    HUB_STAGE_SUMMARY_OVERRIDES,
    MODELS,
    resolve_model_id,
)

CACHE_DIR = ROOT / "cache" / "supply-chain"
UNIVERSE_PATH = ROOT / "cache" / "us_universe.json"
CHARTS_DIR = ROOT / "cache" / "price_charts"
TMP_ENT = ROOT / "scripts" / "supply_chain" / "data" / "sc_entities.json"
TMP_PLAYERS = ROOT / "scripts" / "supply_chain" / "data" / "sc_players.json"
TMP_OVERRIDES = ROOT / "scripts" / "supply_chain" / "data" / "sc_player_overrides.json"
TMP_COMPS = ROOT / "scripts" / "supply_chain" / "data" / "sc_competitors.json"

OFF_EXCHANGE_SUFFIX = re.compile(r"\.(TW|SZ|SS|KS|HK|T|PA|SW|AS|IL|L)$", re.I)


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


_OPENCC = None
_OPENCC_FAILED = False


def _get_opencc():
    """Cache OpenCC converter — constructing per call is ~1s and dominates seed builds."""
    global _OPENCC, _OPENCC_FAILED
    if _OPENCC_FAILED:
        return None
    if _OPENCC is not None:
        return _OPENCC
    try:
        from opencc import OpenCC
        for cfg in ("s2twp", "s2t"):
            try:
                _OPENCC = OpenCC(cfg)
                return _OPENCC
            except Exception:
                continue
    except Exception:
        pass
    _OPENCC_FAILED = True
    return None


def traditionalize(text: str) -> str:
    raw = text or ""
    cc = _get_opencc()
    if cc is None:
        return raw
    try:
        converted = cc.convert(raw)
    except Exception:
        return raw
    # Prefer common TW/HK finance forms over OpenCC over-conversions.
    fixes = (
        ("上遊", "上游"),
        ("中遊", "中游"),
        ("下遊", "下游"),
        ("平臺", "平台"),
        ("社羣", "社群"),
        ("臨牀", "臨床"),
        ("僱主", "雇主"),
        # OpenCC s2twp over-conversions common in our stage/brand copy
        ("引數", "參數"),
        ("壓縮裝置", "壓縮設備"),
        ("施作裝置", "施作設備"),
        ("工程裝置", "工程設備"),
        ("礦山／工程裝置", "礦山／工程設備"),
        ("包裝／施作裝置", "包裝／施作設備"),
        ("製程／壓縮裝置", "製程／壓縮設備"),
        # OpenCC s2twp maps 万象→永珍 (Vientiane); keep CR Mixc brand 萬象
        ("華潤永珍生活", "華潤萬象生活"),
        ("永珍生活", "萬象生活"),
    )
    for a, b in fixes:
        converted = converted.replace(a, b)
    return converted



# Strict Mainland-simplified forms that should not appear in 繁中 site copy.
# Do NOT use full OpenCC STCharacters left column — it false-flags shared forms like 游/台/松.
STRICT_SIMPLIFIED = set(
    "国东发会门车马达气汇广汉后获几夹将奖讲仅进举壳亏阔来丽历两灵卢虏仑罗码卖迈难签乔窃亲庆确让扰热认洒扫杀晒伤摄绳圣时寿术树帅双苏虽随孙损缩态坛叹体条听厅图团湾网卫稳务雾习虾吓显宪县响晓协兴须悬选寻训讯压亚验杨阳养样钥页业叶医异义亿忆阴银饮樱应优犹诱余鱼娱语狱誉预渊园员缘远愿约跃运杂灾载债战张涨账这针阵征郑证织质钟肿种众"
)

def has_banned_simplified(text: str) -> bool:
    return any(ch in STRICT_SIMPLIFIED for ch in text or "")

def listed_in_app(
    ticker: str,
    universe_tickers: set[str],
    *,
    exchange: str = "",
) -> bool:
    """True when the ticker is in the app universe, has a price chart, or is a US listing.

    US dental/ortho peers (XRAY/NVST) may sit under the $5B screener floor yet remain
    NYSE/NASDAQ names — treat curated US exchanges as listedInApp so rival arcs render.
    """
    if ticker in universe_tickers:
        return True
    if OFF_EXCHANGE_SUFFIX.search(ticker):
        return False
    if (CHARTS_DIR / f"{ticker}.json").is_file():
        return True
    ex = (exchange or "").strip().upper().replace(" ", "")
    if ex in {"NYSE", "NASDAQ", "AMEX", "NYSEARCA", "NYSEAMERICAN", "BATS"}:
        return True
    return False


LEGAL_EN_NAME_RE = re.compile(
    r"\b(Inc\.?|Corp\.?|Corporation|Compan(?:y|ies)|Enterprises?|Financial|"
    r"Ltd\.?|Limited|Holdings?|Holding|PLC|N\.?V\.?|Group|International|Co\.?)\b",
    re.I,
)
# Suffixes safe to strip for short brands. Keep N.V. / S.A. / p.l.c. intact —
# stripping N.V. via a trailing `\b` often leaves an orphan "." ("ASML Holding .").
LEGAL_EN_SUFFIX_STRIP_RE = re.compile(
    # Common legal tokens (Inc/Corp/Company/…). Never mid-name brand "Enterprise"
    # (Enterprise Products / Enterprise Holdings). Holdings/Group only trailing.
    # Trailing Enterprises (plural) / Corporation / Financial via TRAILING_LEGAL_SUFFIX_RE.
    r"\b(Inc\.?|Incorporated|Corp\.?|Compan(?:y|ies)|Ltd\.?|Limited|PLC)\b"
    r"|\b(?:Holdings|Group)\b(?=\s*$|\s+(?:Inc\.?|Incorporated|Corp\.?|Corporation|"
    r"Compan(?:y|ies)|Ltd\.?|Limited)\b)",
    re.I,
)
# Trailing-only after Inc/share-class cleanup. Plural Enterprises only — never bare
# "Enterprise" brand (Enterprise Products / Enterprise Holdings).
TRAILING_LEGAL_SUFFIX_RE = re.compile(
    r"\b(Corporation|Enterprises|Financial|International)\s*$",
    re.I,
)

# HKEX board/counter suffixes only (ASCII + fullwidth). Do NOT strip arbitrary hyphen tails.
_HKEX_BOARD_MARKERS = frozenset({"SW", "W", "R", "Z", "B", "SS"})
_HKEX_BOARD_TAIL_RE = re.compile(r"[－\-—]([^－\-—]+)$")


def strip_hkex_board_suffix(name_zh: str) -> str:
    """Strip known HKEX board markers from name_zh (e.g. 騰訊音樂－ＳＷ → 騰訊音樂).

    Only SW / W / R / Z / B / SS (ASCII or fullwidth). Leaves hyphenated brands and
    US ticker-as-name fallbacks untouched.
    """
    raw = (name_zh or "").strip()
    if not raw:
        return raw
    m = _HKEX_BOARD_TAIL_RE.search(raw)
    if not m:
        return raw
    marker = unicodedata.normalize("NFKC", m.group(1)).upper()
    if marker in _HKEX_BOARD_MARKERS:
        return raw[: m.start()].rstrip()
    return raw

