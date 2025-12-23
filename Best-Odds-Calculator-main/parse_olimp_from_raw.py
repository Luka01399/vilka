import json
from collections import defaultdict
from pprint import pprint

RAW_FILE = "raw_live.json"

# ====== МАППИНГ OLIMP ======

OUTCOME_1X2 = {
    1358: "home",   # 1
    1359: "draw",   # X
    1357: "away",   # 2
}

OUTCOME_TOTAL = {
    1078: "over",
    1077: "under",
}


# ====== ENTRY POINT ======

def parse():
    events = []

    with open(RAW_FILE, encoding="utf-8") as f:
        for line in f:
            try:
                row = json.loads(line)
            except json.JSONDecodeError:
                continue

            if "/api/events/" not in row.get("url", ""):
                continue

            event = row.get("data")
            parsed = parse_event(event)

            if parsed:
                events.append(parsed)

    print(f"✅ Найдено событий Olimp: {len(events)}")

    if events:
        print("\n🔍 Пример события Olimp:")
        pprint(events[0])

    return events


# ====== ПАРСИНГ СОБЫТИЯ ======

def parse_event(event: dict):
    if not event:
        return None

    competitors = event.get("competitors", [])
    if len(competitors) != 2:
        return None

    team1 = competitors[0].get("name")
    team2 = competitors[1].get("name")

    if not team1 or not team2:
        return None

    league = event.get("tournament", {}).get("name")

    markets = defaultdict(dict)

    for market in event.get("probabilities", {}).get("markets", []):
        for p in market.get("probabilities", []):

            odd = p.get("odd")
            ot = p.get("outcomeTypeId")
            params = {x["type"]: x["value"] for x in p.get("parameters", [])}

            if not odd or odd <= 1:
                continue

            # ===== 1X2 =====
            if ot in OUTCOME_1X2:
                markets["1x2"][OUTCOME_1X2[ot]] = odd

            # ===== TOTAL =====
            elif ot in OUTCOME_TOTAL and "PARAMETER_VALUE" in params:
                val = params["PARAMETER_VALUE"]
                key = f"total.{val}"
                markets[key][OUTCOME_TOTAL[ot]] = odd

    clean_markets = filter_full_markets(markets)

    if not clean_markets:
        return None

    return {
        "bookmaker": "olimp",
        "league": league,
        "team1": team1,
        "team2": team2,
        "markets": clean_markets,
    }


# ====== ФИЛЬТР ПОЛНЫХ РЫНКОВ ======

def filter_full_markets(markets: dict):
    clean = {}

    for key, values in markets.items():

        if key == "1x2" and {"home", "away"} <= values.keys():
            clean[key] = values

        elif key.startswith("total.") and {"over", "under"} <= values.keys():
            clean[key] = values

    return clean


# ====== TEST ======

if __name__ == "__main__":
    parse()
