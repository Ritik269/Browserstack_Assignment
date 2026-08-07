from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from config import BROWSERSTACK


def create_driver():

    if BROWSERSTACK:

        print("Running on BrowserStack")

        driver = webdriver.Chrome()

    else:

        print("Running locally")

        driver = webdriver.Chrome(
            service=Service(
                ChromeDriverManager().install()
            )
        )

    driver.maximize_window()

    return driver