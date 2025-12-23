from parse_1xbet import parse as parse_xbet
from parse_olimp_from_raw import parse as parse_olimp
from alignment import align_events
from fork_calculator import find_forks, print_forks

def main():
    print("▶ Парсим 1xBet...")
    xbet_events = parse_xbet()

    print("▶ Парсим Olimp...")
    olimp_events = parse_olimp()

    print("▶ Делаем alignment...")
    aligned = align_events(xbet_events, olimp_events)
    print(f"✅ Aligned событий: {len(aligned)}")

    print("▶ Считаем вилки...")
    forks = find_forks(aligned)
    print(f"💰 Найдено вилок: {len(forks)}")

    print_forks(forks)

if __name__ == "__main__":
    main()
