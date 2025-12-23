import json
from collections import defaultdict
from pprint import pprint

INPUT_FILE = "raw_1xbet.json"

# ====== КОНСТАНТЫ ======

MARKET_1X2 = 1
MARKET_HANDICAP = 2
MARKET_TOTAL = 17

OUTCOME_1X2 = {
    1: "home",
    2: "draw",
    3: "away",
}

OUTCOME_TOTAL = {
    9: "over",
    10: "under",
}

OUTCOME_HANDICAP = {
    7: "minus",
    8: "plus",
}


# ====== ENTRY POINT ======

def parse():
    with open(INPUT_FILE, "r", encoding="utf-8") as f:
        raw = json.load(f)

    events = []

    for block in raw:
        data = block.get("data", {})
        matches = data.get("Value")

        if not isinstance(matches, list):
            continue

        for match in matches:
            event = parse_match(match)
            if event:
                events.append(event)

    print(f"✅ Найдено событий 1xBet: {len(events)}")

    if events:
        print("\n🔍 Пример события 1xBet:")
        pprint(events[0])

    return events


# ====== ПАРСИНГ МАТЧА ======

def parse_match(match: dict):
    event_id = match.get("I")
    league = match.get("L")
    team1 = match.get("O1")
    team2 = match.get("O2")

    if not team1 or not team2:
        return None

    markets = defaultdict(dict)

    for e in match.get("E", []):
        parse_market(e, markets)

    clean_markets = filter_full_markets(markets)

    if not clean_markets:
        return None

    return {
        "bookmaker": "1xbet",
        "event_id": event_id,
        "league": league,
        "team1": team1,
        "team2": team2,
        "markets": clean_markets,
    }


# ====== ПАРСИНГ РЫНКА ======

def parse_market(e: dict, markets: dict):
    g = e.get("G")   # market type
    t = e.get("T")   # outcome
    p = e.get("P")   # parameter
    c = e.get("C")   # odd

    if not c or c <= 1:
        return

    # 1X2
    if g == MARKET_1X2 and t in OUTCOME_1X2:
        markets["1x2"][OUTCOME_1X2[t]] = c

    # TOTAL
    elif g == MARKET_TOTAL and p is not None and t in OUTCOME_TOTAL:
        key = f"total.{p}"
        markets[key][OUTCOME_TOTAL[t]] = c

    # HANDICAP
    elif g == MARKET_HANDICAP and p is not None and t in OUTCOME_HANDICAP:
        key = f"handicap.{p}"
        markets[key][OUTCOME_HANDICAP[t]] = c


# ====== ФИЛЬТР ПОЛНЫХ РЫНКОВ ======

def filter_full_markets(markets: dict):
    clean = {}

    for key, values in markets.items():

        if key == "1x2" and {"home", "away"} <= values.keys():
            clean[key] = values

        elif key.startswith("total.") and {"over", "under"} <= values.keys():
            clean[key] = values

        elif key.startswith("handicap.") and {"plus", "minus"} <= values.keys():
            clean[key] = values

    return clean


# ====== TEST ======

if __name__ == "__main__":
    parse()
