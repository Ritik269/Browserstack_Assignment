# El País Opinion Article Scraper

A Selenium-based web scraper that extracts the first five articles from the **El País Opinion** section, downloads their cover images, translates their Spanish titles into English, analyzes repeated words in the translated titles, and saves the results as JSON.

The scraper can run locally using Chrome or remotely using BrowserStack across multiple desktop browsers and mobile devices.

---

## Features

* Opens the El País website using Selenium.
* Handles the cookie consent popup.
* Navigates to the Opinion section.
* Finds the first five Opinion articles.
* Extracts:

  * Spanish title
  * Subtitle
  * Article content
  * Article URL
  * Cover image
* Downloads article images.
* Translates Spanish titles into English.
* Analyzes repeated words across translated titles.
* Saves scraped data to a JSON file.
* Supports local Chrome execution.
* Supports BrowserStack execution.
* Supports parallel execution across multiple browsers/devices.

---

## Project Structure

The final implementation is intentionally kept simple with a single Python file.

```text
elpais-scraper/
│
├── scraper.py
├── browserstack.yml
├── images/
└── output/
```

### Files

#### `scraper.py`

Contains the complete scraper implementation, including:

* WebDriver creation
* Cookie handling
* Website navigation
* Article discovery
* Article scraping
* Image downloading
* Title translation
* Word analysis
* JSON storage
* BrowserStack execution

#### `browserstack.yml`

Contains the BrowserStack configuration for running the scraper across different browsers and devices.

#### `images/`

Stores downloaded article cover images.

#### `output/`

Stores the generated JSON results.

---

# Requirements

Recommended Python version:

```text
Python 3.12
```

Install the required dependencies:

```bash
pip install selenium webdriver-manager requests deep-translator browserstack-sdk
```

Or install them individually:

```bash
pip install selenium
pip install webdriver-manager
pip install requests
pip install deep-translator
pip install browserstack-sdk
```

---

# Running Locally

Create a virtual environment.

### macOS / Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

Run the scraper:

```bash
python scraper.py
```

The scraper will automatically download the appropriate ChromeDriver using `webdriver-manager`.

---

# Scraping Workflow

The scraper follows this workflow:

```text
Start
  │
  ▼
Create Selenium Driver
  │
  ▼
Open El País Homepage
  │
  ▼
Accept Cookies
  │
  ▼
Navigate to Opinion
  │
  ▼
Find First 5 Articles
  │
  ▼
Open Each Article
  │
  ├── Extract Title
  ├── Extract Subtitle
  ├── Extract Content
  └── Download Cover Image
  │
  ▼
Translate Spanish Titles
  │
  ▼
Analyze Repeated Words
  │
  ▼
Save Results
  │
  ▼
Close Browser
```

---

# Article Selection

The scraper searches for valid El País Opinion article URLs.

The expected article URL pattern is:

```text
/opinion/YYYY-MM-DD/article-name.html
```

Only matching URLs are collected.

Duplicate URLs are removed, and the first five unique articles are selected.

---

# Data Extracted

For every article, the scraper collects:

```json
{
    "title_spanish": "Spanish article title",
    "title_english": "English article title",
    "subtitle": "Article subtitle",
    "content": "Article content",
    "image": "images/article-image.jpg",
    "url": "https://elpais.com/opinion/..."
}
```

---

# Image Download

The scraper identifies the article's main image and downloads it into:

```text
images/
```

Each image is given a unique filename to prevent conflicts between articles.

Example:

```text
images/
├── 3a2f1c_article-name.jpg
├── 7b9d42_another-article.jpg
└── ...
```

---

# Translation

Spanish article titles are translated into English using `deep-translator`.

The translation uses Google Translate:

```python
GoogleTranslator(
    source="es",
    target="en"
)
```

The translated title is stored as:

```json
"title_english": "English article title"
```

---

# Repeated Word Analysis

After translating the five article titles, the scraper analyzes the English titles.

The process:

1. Converts titles to lowercase.
2. Removes punctuation.
3. Splits titles into individual words.
4. Counts word frequency.
5. Displays words that appear more than twice.

Example:

```text
========== WORD ANALYSIS ==========

climate : 3
government : 3
```

If no word appears more than twice:

```text
No word appears more than twice.
```

---

# Output

The results are stored in the `output` directory.

Example:

```text
output/
└── articles_<unique-id>.json
```

The JSON file contains all successfully scraped articles.

Example:

```json
[
    {
        "title_spanish": "Título del artículo",
        "title_english": "Article title",
        "subtitle": "Subtítulo del artículo",
        "content": "Contenido del artículo...",
        "image": "images/article.jpg",
        "url": "https://elpais.com/opinion/2026-08-01/example.html"
    }
]
```

---

# BrowserStack

The scraper can be executed on BrowserStack using the BrowserStack SDK.

Run:

```bash
browserstack-sdk python scraper.py
```

The BrowserStack SDK reads the configuration from:

```text
browserstack.yml
```

---

# BrowserStack Configuration

The current configuration uses five platforms:

```yaml
platforms:

  # Samsung Android
  - deviceName: Samsung Galaxy S23
    osVersion: 13
    browserName: Chrome
    realMobile: true

  # iPhone
  - deviceName: iPhone 15
    osVersion: 17
    browserName: Safari
    realMobile: true

  # Chrome
  - os: Windows
    osVersion: 11
    browserName: Chrome
    browserVersion: latest

  # Edge
  - os: Windows
    osVersion: 11
    browserName: Edge
    browserVersion: latest

  # Firefox
  - os: Windows
    osVersion: 11
    browserName: Firefox
    browserVersion: latest

parallelsPerPlatform: 1
```

This configuration allows the scraper to run across:

1. Samsung Galaxy S23 + Chrome
2. iPhone 15 + Safari
3. Windows + Chrome
4. Windows + Edge
5. Windows + Firefox

With:

```yaml
parallelsPerPlatform: 1
```

the five configured platforms can execute in parallel.

---

# BrowserStack Credentials

Do **not** commit your BrowserStack credentials to GitHub.

The configuration should use your BrowserStack username and access key securely.

Example:

```yaml
userName: YOUR_USERNAME
accessKey: YOUR_ACCESS_KEY
```

Replace these with your credentials locally.

For a public repository, use environment variables or another secure credential mechanism rather than committing the real access key.

---

# BrowserStack Execution

Run:

```bash
browserstack-sdk python scraper.py
```

The BrowserStack SDK will:

1. Read `browserstack.yml`.
2. Create sessions on the configured platforms.
3. Execute `scraper.py`.
4. Run the scraping workflow on each platform.
5. Collect BrowserStack session information.

---

# Error Handling

The scraper handles common scraping failures, including:

* Cookie popup not appearing.
* Missing subtitle.
* Missing article image.
* Failed image download.
* Invalid article URL.
* Article loading timeout.
* Translation failure.
* Individual article scraping failure.

If an individual article fails, the scraper continues processing the remaining articles.

---

# Technologies Used

| Technology        | Purpose                          |
| ----------------- | -------------------------------- |
| Python            | Main programming language        |
| Selenium          | Browser automation and scraping  |
| WebDriver Manager | Local ChromeDriver management    |
| BrowserStack      | Cross-browser and mobile testing |
| Requests          | Image downloading                |
| Deep Translator   | Spanish-to-English translation   |
| Google Translate  | Translation provider             |
| JSON              | Result storage                   |

---

# Example Console Output

```text
BROWSERSTACK ENV: true

Running on BrowserStack...

Opening El País...

Homepage loaded

Cookies accepted

Looking for Opinion section...

Navigated to Opinion section

Finding articles...

Found 5 article links

Collected URLs:

https://elpais.com/opinion/...
https://elpais.com/opinion/...
https://elpais.com/opinion/...
https://elpais.com/opinion/...
https://elpais.com/opinion/...

Opening article:
https://elpais.com/opinion/...

Article loaded

Image saved: images/...

Translating titles...

Spanish : ...
English : ...

========== WORD ANALYSIS ==========

...

Results saved
```

---

# Assignment Requirements Covered

The project covers the following automation requirements:

* [x] Selenium-based scraping
* [x] El País website navigation
* [x] Opinion section extraction
* [x] First five articles
* [x] Spanish article titles
* [x] Article content
* [x] Cover image downloading
* [x] English title translation
* [x] Repeated-word analysis
* [x] JSON result storage
* [x] Local execution
* [x] BrowserStack execution
* [x] Multiple browser/device platforms
* [x] Parallel BrowserStack execution

---

# Author

**Ritik Bharti**

El País Selenium Web Scraper — BrowserStack Assignment
