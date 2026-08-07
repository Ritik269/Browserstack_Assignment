import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC



def go_to_opinion(driver):

    wait = WebDriverWait(driver,40)


    print(
        "Looking for Opinion section..."
    )


    link = wait.until(
        EC.presence_of_element_located(
            (
                By.XPATH,
                "//a[contains(@href,'/opinion')]"
            )
        )
    )


    driver.execute_script(
        "arguments[0].scrollIntoView({block:'center'});",
        link
    )


    time.sleep(1)


    driver.execute_script(
        "arguments[0].click();",
        link
    )


    wait.until(
        EC.url_contains("/opinion")
    )


    print(
        "✅ Navigated to Opinion"
    )