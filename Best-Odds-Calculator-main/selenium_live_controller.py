import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


def start_driver():
    options = Options()
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument("--disable-notifications")
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )
    return driver


# ===================== OLIMP =====================

def olimp_flow(driver):
    print("▶ OLIMP: открываю LIVE")
    driver.get("https://new.olimpbet.kz/live")

    # ⏳ ЖДЁМ, ПОКА SPA ЗАГРУЗИТСЯ
    time.sleep(15)

    print("✅ OLIMP: LIVE загружен → XHR пошли автоматически")


# ===================== 1XBET =====================

def xbet_flow(driver):
    print("▶ 1XBET: открываю LIVE")
    driver.get("https://1xbet.kz/live/football")

    # 1xBet почти всегда начинает грузить XHR сразу
    time.sleep(15)

    print("✅ 1XBET: LIVE загружен → XHR пошли")


# ===================== MAIN =====================

def main():
    olimp_driver = start_driver()
    xbet_driver = start_driver()

    olimp_flow(olimp_driver)
    xbet_flow(xbet_driver)

    print("\n🔥 LIVE КОНТРОЛЛЕР ЗАПУЩЕН")
    print("❗ НЕ ЗАКРЫВАЙ БРАУЗЕРЫ")
    print("❗ XHR JSON ТЕПЕРЬ ГРУЗЯТСЯ")

    try:
        while True:
            time.sleep(2)
    except KeyboardInterrupt:
        olimp_driver.quit()
        xbet_driver.quit()


if __name__ == "__main__":
    main()
