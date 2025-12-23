from parse_olimp_from_raw import parse as parse_olimp
from parse_1xbet import parse as parse_1xbet
from alignment import align_events
from fork_calculator import find_forks, print_forks


def main():
    olimp_events = parse_olimp()
    xbet_events = parse_1xbet()

    print("🔗 Делаем alignment...")
    aligned = align_events(olimp_events, xbet_events)
    print(f"✅ Aligned событий: {len(aligned)}")

    forks = find_forks(aligned)
    print(f"💰 Найдено вилок: {len(forks)}")
    print_forks(forks)


if __name__ == "__main__":
    main()
