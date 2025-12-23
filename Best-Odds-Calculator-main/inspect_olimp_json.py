import json

FILE = "raw_live.json"

print("▶ Открываю raw_live.json...")

count = 0

with open(FILE, "r", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue

        record = json.loads(line)

        print("\n================ EVENT SAMPLE ================\n")
        print("URL:")
        print(record["url"])
        print("\nDATA KEYS:")
        print(record["data"].keys())

        # Пробуем достать события
        if "events" in record["data"]:
            events = record["data"]["events"]
            print(f"\nНайдено events: {len(events)}")

            if events:
                print("\nПЕРВОЕ СОБЫТИЕ (целиком):\n")
                print(json.dumps(events[0], indent=2, ensure_ascii=False))
        else:
            print("\n❌ Ключ 'events' не найден")

        count += 1
        break  # нам нужен только 1 пример

if count == 0:
    print("❌ В файле нет ни одной строки")
else:
    print("\n✅ Готово")
