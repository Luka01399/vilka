import asyncio
import time

from parse_olimp_from_raw import parse as parse_olimp
from parse_1xbet import parse as parse_1xbet
from alignment import align_events
from fork_calculator import find_forks, print_forks


LOOP_DELAY = 3   # секунд


async def live_loop():
    print("🚀 Live-loop запущен\n")

    while True:
        try:
            start = time.time()

            # 1️⃣ Парсим БК
            olimp_events = parse_olimp()
            xbet_events = parse_1xbet()

            print(f"📥 Olimp: {len(olimp_events)} | 1xBet: {len(xbet_events)}")

            # 2️⃣ Alignment
            aligned = align_events(xbet_events, olimp_events)
            print(f"🔗 Aligned событий: {len(aligned)}")

            # 3️⃣ Вилки
            forks = find_forks(aligned)

            if forks:
                print(f"\n💰 НАЙДЕНО ВИЛОК: {len(forks)}")
                print_forks(forks)
            else:
                print("❌ Вилок нет")

            elapsed = round(time.time() - start, 2)
            print(f"⏱ Цикл: {elapsed}s\n")

        except Exception as e:
            print("🔥 Ошибка live-loop:", e)

        await asyncio.sleep(LOOP_DELAY)


if __name__ == "__main__":
    asyncio.run(live_loop())

    