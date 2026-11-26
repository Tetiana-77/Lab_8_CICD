
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service


def before_scenario(context, scenario):
    options = Options()

    # Запуск браузера без графічного інтерфейсу
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")

    # Шлях до Chromium у Docker
    options.binary_location = "/usr/bin/chromium"

    service = Service("/usr/bin/chromedriver")

    context.driver = webdriver.Chrome(
        service=service,
        options=options
    )


def after_scenario(context, scenario):
    if hasattr(context, "driver"):
        context.driver.quit()
