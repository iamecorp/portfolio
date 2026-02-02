import pytest
import os
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.firefox.options import Options as FirefoxOptions


def pytest_addoption(parser):
    parser.addoption(
        "--selenoid",
        action="store_true",
        default=False,
        help="Запуск тестов в Selenoid"
    )
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        choices=["chrome", "firefox"],
        help="Выбор браузера"
    )


@pytest.fixture(scope="function")
def driver(request):
    # Настройка драйвера для Selenoid (задание 1)
    use_selenoid = request.config.getoption("--selenoid")
    browser = request.config.getoption("--browser")
    
    if use_selenoid:
        selenoid_url = os.getenv("SELENOID_URL", "http://localhost:4444/wd/hub")
        
        if browser == "chrome":
            options = Options()
        else:
            options = FirefoxOptions()
        
        options.set_capability("browserName", browser)
        options.set_capability("browserVersion", "131.0")
        options.set_capability("selenoid:options", {
            "enableVNC": True,
            "enableVideo": True
        })
        
        driver = webdriver.Remote(
            command_executor=selenoid_url,
            options=options
        )
    else:
        # Локальный запуск
        if browser == "chrome":
            options = Options()
            options.add_argument("--headless")
            driver = webdriver.Chrome(options=options)
        else:
            options = FirefoxOptions()
            options.add_argument("--headless")
            driver = webdriver.Firefox(options=options)
    
    driver.maximize_window()
    driver.implicitly_wait(10)
    
    yield driver
    
    driver.quit()

