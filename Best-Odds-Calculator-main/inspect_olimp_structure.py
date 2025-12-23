import json

FILE = "raw_live.json"

with open(FILE, "r", encoding="utf-8") as f:
    for line in f:
        payload = json.loads(line)
        data = payload["data"]

        print("\nTOP LEVEL KEYS:")
        print(data.keys())

        if "byTournament" in data:
            print("\nBY TOURNAMENT FOUND")

            tournaments = data["byTournament"]
            print("TYPE:", type(tournaments))
            print("TOURNAMENTS COUNT:", len(tournaments))

            for tournament in tournaments:
                print("\nTOURNAMENT KEYS:")
                print(tournament.keys())

                if "events" in tournament:
                    events = tournament["events"]
                    print("EVENTS COUNT:", len(events))

                    if events:
                        print("\nFIRST EVENT SAMPLE:\n")
                        print(json.dumps(events[0], indent=2, ensure_ascii=False))
                    break
        break

print("\n✅ Готово")
