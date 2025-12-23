from playwright.sync_api import sync_playwright
import json
import time

TARGET_URL = "https://1xbet.kz/live/football"
OUTPUT_FILE = "raw_1xbet.json"


def run():
    collected = []

    with sync_playwright() as p:
        print("▶ Запуск Playwright (1xBet)...")

        browser = p.chromium.launch(headless=False, slow_mo=50)
        context = browser.new_context()
        page = context.new_page()

        def handle_response(response):
            url = response.url
            if "LineFeed" in url or "GetTopGames" in url:
                try:
                    data = response.json()
                    collected.append({
                        "url": url,
                        "data": data
                    })
                    print(f"[XHR] {url}")
                except:
                    pass

        page.on("response", handle_response)

        print("▶ Открываю 1xBet LIVE...")
        page.goto(TARGET_URL, timeout=60000)

        print("\n🟢 ТЕПЕРЬ ВРУЧНУЮ:")
        print(" - выбери ФУТБОЛ")
        print(" - открой ЛЮБОЙ матч")
        print(" - подожди 5–10 секунд")
        print(" - когда хватит → нажми ENTER в консоли\n")

        input("⏸ ЖДУ... (ENTER = сохранить и выйти) ")

        with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
            json.dump(collected, f, ensure_ascii=False, indent=2)

        print(f"\n✅ Сохранено XHR: {len(collected)} → {OUTPUT_FILE}")

        browser.close()


if __name__ == "__main__":
    run()
