import re

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from cookies import accept_cookies
from images import download_image



def get_first_five_articles(driver):

    wait = WebDriverWait(driver,30)

    wait.until(
        EC.presence_of_element_located(
            (By.TAG_NAME,"body")
        )
    )


    links = driver.find_elements(
        By.TAG_NAME,
        "a"
    )


    articles=[]
    seen=set()


    for link in links:

        href = link.get_attribute("href")

        if not href:
            continue


        if not re.search(
            r"/opinion/\d{4}-\d{2}-\d{2}/.*\.html$",
            href
        ):
            continue


        if href in seen:
            continue


        seen.add(href)


        articles.append(
            {
                "url":href,
                "title":link.text.strip()
            }
        )


    return articles[:5]