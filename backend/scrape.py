"""
A beginner-friendly web scraping demo

WHAT IS WEB SCRAPING?

Scraping = downloading a web page's raw HTML, then parsing it  to pull out the bits we actually want (headlines, links...)

It's different from an API:
  - An API (like GNews in main.py) gives us clean, structured JSON. Easy + allowed
  - Scraping reads the HTML meant for *humans*. It's fragile (breaks when the site
    changes its layout) and sometimes not allowed

The two tools we use:
  - httpx -> downloads the page
  - BeautifulSoup -> parses the HTML so we can search it like a tree

HOW TO RUN THIS (from the `backend/` directory, with our venv activated):
  pip install httpx beautifulsoup4 lxml
  python scrape.py
"""

import time # Pause between requests
import httpx
from bs4 import BeautifulSoup

"""
A "User-Agent" header tells the server what kind of client is asking
Many sites block requests with no User-Agent because that screams "bot"
We send a normal-looking browser string so we behave like a real visitor
"""
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/124.0 Safari/537.36"
    )
}


def main():
    # Al Jazeera English homepage
    url = "https://www.aljazeera.com/"

    # Downloading the HTML and getting raw text
    print(f"Downloading: {url}\n")
    response = httpx.get(url, headers=HEADERS, timeout=10, follow_redirects=True)
    html = response.text

    # ALWAYS sleep between requests so we don't hammer their servers (that can get us blocked)
    time.sleep(1)

    # "lxml" is the parser engine, it's fast (html.parser is the built-in fallback)
    soup = BeautifulSoup(html, "lxml")

    # Just get anchor tags inside h3 tags (usually headlines)
    headlines = soup.select("h3 a")

    results = []

    for link in headlines:
        # .get_text() pulls the human-readable text out of the tag
        # strip=True removes leading/trailing whitespace and newlines
        title = link.get_text(strip=True)

        # .get("href") reads the link's URL attribute (may be missing -> None).
        href = link.get("href")

        results.append({"title": title, "url": href})

    if not results:
        print("No headlines found")
        return

    counter = 1
    # Print to the console, numbered. This is your "output to console" answer.
    for i in results:
        print(counter, i["title"], "\n")
        counter += 1

if __name__ == "__main__":
    main()