from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import os
import requests
from deep_translator import GoogleTranslator
from collections import Counter
import re
import time
import json
import uuid

filename = f"output/articles_{uuid.uuid4()}.json"

os.makedirs("images", exist_ok=True)

print(
    "BROWSERSTACK ENV:",
    os.getenv("BROWSERSTACK")
)
# ----------------------------
# Create Chrome Driver
# ----------------------------
def create_driver():
    if os.getenv("BROWSERSTACK") == "true":

        print("Running on BrowserStack...")

        driver = webdriver.Chrome()

        

    else:

        print("Running locally...")

        driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install())
        )

    try:
       driver.maximize_window()
    except Exception:
     pass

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

    wait = WebDriverWait(driver, 40)

    print("Looking for Opinion section...")

    opinion_link = wait.until(
    EC.presence_of_element_located(
        (
            By.XPATH,
            "//a[contains(@href,'/opinion')]"
        )
    )
)

    driver.execute_script(
    "arguments[0].scrollIntoView({block:'center'});",
    opinion_link
)

    time.sleep(1)

    driver.execute_script(
    "arguments[0].click();",
     opinion_link
)

    wait.until(
        EC.url_contains("/opinion")
    )

    print("✅ Navigated to Opinion section")
    print(driver.current_url)
    print(driver.title)

def get_first_five_articles(driver):

    wait = WebDriverWait(driver, 30)

    print("\nFinding articles...")

    wait.until(
        EC.presence_of_element_located(
            (By.TAG_NAME, "body")
        )
    )

    links = driver.find_elements(By.TAG_NAME, "a")

    articles = []
    seen = set()

    for link in links:

        href = link.get_attribute("href")
        title = link.text.strip()

        if not href:
            continue

        # Accept only actual opinion articles
        if not re.search(r"/opinion/\d{4}-\d{2}-\d{2}/.*\.html$", href):
            continue

        if href in seen:
            continue

        seen.add(href)

        articles.append({
            "title": title,
            "url": href
        })

    print(f"Found {len(articles)} article links")
    print("\nCollected URLs:")

    for article in articles[:5]:
     print(article["url"])

    return articles[:5]
def get_title(driver):

    return driver.find_element(
        By.TAG_NAME,
        "h1"
    ).text
def get_subtitle(driver):

    try:
        return driver.find_element(
            By.CSS_SELECTOR,
            "p.a_st"
        ).text

    except Exception:

        return ""

def get_content(driver):

    paragraphs = driver.find_elements(
        By.TAG_NAME,
        "p"
    )
    subtitle = get_subtitle(driver)

    body = []

    for p in paragraphs:

        text = p.text.strip()

        if len(text) > 30 and text != subtitle:
            body.append(text)

    return "\n\n".join(body)

def download_image(driver, article):

    try:

        image = driver.find_element(
            By.CSS_SELECTOR,
            "article img"
        )

        image_url = image.get_attribute("src")

        image_name = article["url"].split("/")[-1].replace(
            ".html",
            ".jpg"
        )

        image_path = os.path.join(
        "images",
        str(uuid.uuid4()) + "_" + image_name
)

        response = requests.get(image_url)

        with open(image_path, "wb") as file:

            file.write(response.content)

        print(f"Image saved: {image_path}")

        return image_path

    except Exception:

        return ""

def scrape_article(driver, article):

    wait = WebDriverWait(driver, 40)

    print("\nOpening article:")
    print(article["url"])

    driver.get(article["url"])
    print("Current URL:", driver.current_url)

# Skip non-article pages
    if not article["url"].endswith(".html"):
     print("Skipping non-article page")
     return None

    # Accept cookies if popup appears again
    accept_cookies(driver)

    print("Page title:", driver.title)
    print(driver.page_source[:1000])

    try:

        wait.until(
            EC.presence_of_element_located(
                (By.TAG_NAME, "h1")
            )
        )

        print("✅ Article loaded")

    except Exception:

        print("❌ Article title not found")

        print("Current URL:", driver.current_url)

        driver.save_screenshot(
            "article_failed.png"
        )

        raise


    title = driver.find_element(
        By.TAG_NAME,
        "h1"
    ).text


    return {

        "title_spanish": title,

        "subtitle": get_subtitle(driver),

        "content": get_content(driver),

        "image": download_image(driver, article),

        "url": article["url"]
    }
def print_article(article, index):

    print(f"\n{'='*80}")
    print(f"ARTICLE {index}")
    print(f"{'='*80}")

    print("\nTITLE\n")
    print(article["title_spanish"])

    print("\nENGLISH TITLE\n")
    print(article["title_english"])

    print("\nSUBTITLE\n")
    print(article["subtitle"])

    print("\nCONTENT\n")
    print(article["content"][:1000])

    print("\nIMAGE")
    print(article["image"])

def translate_titles(results):

    print("\nTranslating titles...\n")

    translator = GoogleTranslator(
        source="es",
        target="en"
    )

    for article in results:

        try:

            translated = translator.translate(
                article["title_spanish"]
            )

            article["title_english"] = translated

            print(f"Spanish : {article['title_spanish']}")
            print(f"English : {translated}")
            print("-" * 60)

        except Exception as e:

            print(e)

            article["title_english"] = ""

    return results

def analyze_repeated_words(results):

    print("\n========== WORD ANALYSIS ==========\n")

    all_words = []

    for article in results:

        title = article["title_english"].lower()

        # Remove punctuation
        title = re.sub(r"[^a-zA-Z\s]", "", title)

        words = title.split()

        all_words.extend(words)

    counter = Counter(all_words)

    repeated = False

    for word, count in counter.items():

        if count > 2:

            repeated = True
            print(f"{word} : {count}")

    if not repeated:
        print("No word appears more than twice.")



def save_results(results):

    os.makedirs("output", exist_ok=True)

    with open(
    filename,
    "w",
    encoding="utf-8"
    ) as file:

        json.dump(
            results,
            file,
            ensure_ascii=False,
            indent=4
        )

    print("\n✅ Results saved to output/articles.json")
# ----------------------------
# Main
# ----------------------------
def main():

    driver = None

    try:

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


        articles = get_first_five_articles(driver)

        print("Articles found:")
        print(articles)


        results = []


        for article in articles:

            try:

                result = scrape_article(
                    driver,
                    article
                )
                if result:
                 results.append(result)

            except Exception as e:

                print(
                    "Article failed:",
                    article["url"]
                )

                print(e)



        results = translate_titles(results)


        for index, article in enumerate(results, start=1):

            print_article(article,index)


        analyze_repeated_words(results)

        save_results(results)



        # BrowserStack pass status
        

        driver.execute_script(
                'browserstack_executor: {"action":"setSessionStatus","arguments":{"status":"passed","reason":"Scraping completed successfully"}}'
            )


    except Exception as e:


        print("❌ TEST FAILED")
        print(e)


       

        driver.execute_script(
                'browserstack_executor: {"action":"setSessionStatus","arguments":{"status":"failed","reason":"Script exception"}}'
            )


        raise


    finally:

        if driver:



         driver.quit()


if __name__ == "__main__":
    main()