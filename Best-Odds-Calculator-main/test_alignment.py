def normalize(name):
    return (
        name.lower()
        .replace(".", "")
        .replace("-", " ")
        .replace("fc", "")
        .replace("  ", " ")
        .strip()
    )


def get_teams(event):
    if "match" in event:
        return map(normalize, event["match"].split(" - "))
    return normalize(event["team1"]), normalize(event["team2"])


def align_events(olimp_events, xbet_events):
    aligned = []

    for o in olimp_events:
        o1, o2 = get_teams(o)

        for x in xbet_events:
            x1, x2 = get_teams(x)

            # команды могут быть в разном порядке
            if {o1, o2} != {x1, x2}:
                continue

            common_markets = {}

            for m in o["markets"]:
                if m in x["markets"]:
                    common_markets[m] = {
                        "olimp": o["markets"][m],
                        "xbet": x["markets"][m]
                    }

            if common_markets:
                aligned.append({
                    "match": f"{o1} - {o2}",
                    "league": o.get("league") or x.get("league"),
                    "markets": common_markets
                })

    return aligned
