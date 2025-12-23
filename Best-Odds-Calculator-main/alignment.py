# alignment.py

import re
from collections import defaultdict
from difflib import SequenceMatcher

MATCH_THRESHOLD = 0.75


# =======================
# NORMALIZATION
# =======================

def normalize_team(name: str) -> str:
    name = name.lower()
    name = re.sub(r"[^\w\s]", "", name)
    name = re.sub(r"\s+", "", name)
    return name


def similarity(a: str, b: str) -> float:
    return SequenceMatcher(None, a, b).ratio()


def teams_match(a1, a2, b1, b2) -> bool:
    a1n, a2n = normalize_team(a1), normalize_team(a2)
    b1n, b2n = normalize_team(b1), normalize_team(b2)

    return (
        similarity(a1n, b1n) >= MATCH_THRESHOLD and
        similarity(a2n, b2n) >= MATCH_THRESHOLD
    ) or (
        similarity(a1n, b2n) >= MATCH_THRESHOLD and
        similarity(a2n, b1n) >= MATCH_THRESHOLD
    )


# =======================
# OLIMP TEAM EXTRACTOR
# =======================

def extract_olimp_teams(event):
    # если есть "match"
    if "match" in event:
        parts = event["match"].split(" - ")
        if len(parts) == 2:
            return parts[0], parts[1]

    # если есть competitors
    comps = event.get("competitors")
    if isinstance(comps, list) and len(comps) >= 2:
        return comps[0]["name"], comps[1]["name"]

    return None, None


# =======================
# ALIGNMENT CORE
# =======================

def align_events(events_olimp, events_1xbet):
    aligned = []

    for o in events_olimp:
        o_team1, o_team2 = extract_olimp_teams(o)
        if not o_team1 or not o_team2:
            continue

        for x in events_1xbet:
            if not teams_match(
                o_team1, o_team2,
                x["team1"], x["team2"]
            ):
                continue

            aligned_markets = defaultdict(lambda: defaultdict(dict))

            # ========= 1X2 =========

            # 1xbet
            if "1x2" in x["markets"]:
                m = x["markets"]["1x2"]
                if {"home", "draw", "away"} <= m.keys():
                    aligned_markets["1X2"]["home"]["1xbet"] = m["home"]
                    aligned_markets["1X2"]["draw"]["1xbet"] = m["draw"]
                    aligned_markets["1X2"]["away"]["1xbet"] = m["away"]

            # olimp
            for k, v in o["markets"].items():
                if k.startswith("1X2_"):
                    side = {"1": "home", "X": "draw", "2": "away"}[k[-1]]
                    aligned_markets["1X2"][side]["olimp"] = v

            # ========= TOTALS =========

            # 1xbet
            for k, v in x["markets"].items():
                if k.startswith("total_"):
                    val = k.split("_")[1]
                    if "over" in v:
                        aligned_markets[f"T{val}"]["over"]["1xbet"] = v["over"]
                    if "under" in v:
                        aligned_markets[f"T{val}"]["under"]["1xbet"] = v["under"]

            # olimp
            for k, v in o["markets"].items():
                if k.startswith("T"):
                    side = "over" if "O" in k else "under"
                    val = k[2:]
                    aligned_markets[f"T{val}"][side]["olimp"] = v

            # ========= CLEAN ONLY FULL =========

            final_markets = {}

            for market, sides in aligned_markets.items():
                clean = {}
                for side, books in sides.items():
                    if "1xbet" in books and "olimp" in books:
                        clean[side] = books
                if len(clean) >= 2:
                    final_markets[market] = clean

            if final_markets:
                aligned.append({
                    "league": x["league"],
                    "match": f'{x["team1"]} - {x["team2"]}',
                    "markets": final_markets
                })

    return aligned
