from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait


def main():

    print("Starting browser...")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install())
    )

    driver.maximize_window()

    print("Opening El País...")

    driver.get("https://elpais.com/")

    # Wait until page loads
    WebDriverWait(driver, 20)

    print("Current URL:")
    print(driver.current_url)

    print("Page title:")
    print(driver.title)

    input("Press Enter to close browser...")

    driver.quit()


if __name__ == "__main__":
    main()