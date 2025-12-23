from playwright.sync_api import sync_playwright
import json
import time


TARGET_URL = "https://new.olimpbet.kz/live"
OUT_FILE = "raw_live.json"


def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        print("🌐 Открываем Olimp...")
        page.goto(TARGET_URL, timeout=60000)

        def handle_response(response):
            url = response.url
            if "/api/events/" in url:
                try:
                    data = response.json()
                    with open(OUT_FILE, "a", encoding="utf-8") as f:
                        f.write(json.dumps({
                            "url": url,
                            "data": data
                        }, ensure_ascii=False) + "\n")
                    print("📥 event", data.get("id"))
                except:
                    pass

        page.on("response", handle_response)

        print("🟢 Ждём лайв... (не закрывай окно браузера)")
        while True:
            time.sleep(1)


if __name__ == "__main__":
    run()
