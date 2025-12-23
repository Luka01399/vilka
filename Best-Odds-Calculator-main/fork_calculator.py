# fork_calculator.py

from typing import List, Dict, Tuple


MIN_ROI = -2   # минимальная прибыль в %


def calc_roi(odd1: float, odd2: float) -> float:
    return (1 - (1 / odd1 + 1 / odd2)) * 100


def find_forks(aligned_events: List[Dict]) -> List[Dict]:
    forks = []

    for event in aligned_events:
        league = event["league"]
        match = event["match"]

        for market, outcomes in event["markets"].items():
            for outcome, books in outcomes.items():
                if "1xbet" not in books or "olimp" not in books:
                    continue

                odd_1xbet = books["1xbet"]
                odd_olimp = books["olimp"]

                # 1xbet vs olimp
                roi = calc_roi(odd_1xbet, odd_olimp)
                if roi >= MIN_ROI:
                    forks.append({
                        "league": league,
                        "match": match,
                        "market": market,
                        "outcome": outcome,
                        "buy": ("1xbet", odd_1xbet),
                        "sell": ("olimp", odd_olimp),
                        "roi": round(roi, 2)
                    })

                # olimp vs 1xbet
                roi = calc_roi(odd_olimp, odd_1xbet)
                if roi >= MIN_ROI:
                    forks.append({
                        "league": league,
                        "match": match,
                        "market": market,
                        "outcome": outcome,
                        "buy": ("olimp", odd_olimp),
                        "sell": ("1xbet", odd_1xbet),
                        "roi": round(roi, 2)
                    })

    return forks


def print_forks(forks: List[Dict]):
    for f in forks:
        print("=" * 60)
        print(f["league"])
        print(f["match"])
        print(f'{f["market"]} / {f["outcome"]}')
        print(f'BUY  → {f["buy"][0]} @ {f["buy"][1]}')
        print(f'SELL → {f["sell"][0]} @ {f["sell"][1]}')
        print(f'ROI  → {f["roi"]}%')


# тестовый запуск
if __name__ == "__main__":
    print("⚠ fork_calculator.py — запускать ТОЛЬКО из live_loop")
