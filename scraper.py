from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


# ----------------------------
# Create Chrome Driver
# ----------------------------
def create_driver():
    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install())
    )

    driver.maximize_window()

    return driver


# ----------------------------
# Accept Cookie Popup
# ----------------------------
def accept_cookies(driver):

    try:
        cookie_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(
                (By.ID, "didomi-notice-agree-button")
            )
        )

        cookie_button.click()

        print("✅ Cookies accepted")

    except Exception:
        print("ℹ️ Cookie popup not displayed")


# ----------------------------
# Navigate to Opinion Section
# ----------------------------
def go_to_opinion(driver):

    wait = WebDriverWait(driver, 30)

    print("Looking for Opinion section...")

    opinion_link = wait.until(
        EC.presence_of_element_located(
            (
                By.CSS_SELECTOR,
                "a[href='https://elpais.com/opinion/']"
            )
        )
    )

    driver.execute_script(
        "arguments[0].scrollIntoView({block:'center'});",
        opinion_link
    )

    wait.until(
        EC.element_to_be_clickable(
            (
                By.CSS_SELECTOR,
                "a[href='https://elpais.com/opinion/']"
            )
        )
    )

    driver.execute_script(
        "arguments[0].click();",
        opinion_link
    )

    wait.until(
        EC.url_contains("/opinion/")
    )

    print("✅ Navigated to Opinion section")
    print(driver.current_url)
    print(driver.title)


# ----------------------------
# Main
# ----------------------------
def main():

    print("Starting browser...")

    driver = create_driver()

    print("Opening El País...")

    driver.get("https://elpais.com/")

    wait = WebDriverWait(driver, 30)

    wait.until(
        lambda d: d.execute_script(
            "return document.readyState"
        ) == "complete"
    )

    print("✅ Homepage loaded")

    accept_cookies(driver)

    go_to_opinion(driver)

    input("\nPress Enter to close browser...")

    driver.quit()


if __name__ == "__main__":
    main()