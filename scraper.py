import sys
import requests
from bs4 import BeautifulSoup
import json

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "en-US,en;q=0.9"
}


def fetch_page(url):
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)

        if response.status_code != 200:
            return None, f"HTTP Error: {response.status_code}"

        # Detect CAPTCHA
        if "captcha" in response.text.lower():
            return None, "Bot Detection Triggered (CAPTCHA)"

        return response.text, None

    except requests.exceptions.RequestException as e:
        return None, f"Request Error: {e}"


def parse_html(html):
    soup = BeautifulSoup(html, "html.parser")

    # ---- PRICE ----
    price = "N/A"
    price_selectors = [
        ("span", {"id": "priceblock_ourprice"}),
        ("span", {"id": "priceblock_dealprice"}),
        ("span", {"class": "a-offscreen"}),
    ]

    for tag, attrs in price_selectors:
        el = soup.find(tag, attrs=attrs)
        if el and el.get_text(strip=True):
            price = el.get_text(strip=True)
            break

    # ---- DESCRIPTION ----
    description = "N/A"
    bullets = soup.select("#feature-bullets ul li span")

    if bullets:
        desc_list = [
            b.get_text(strip=True)
            for b in bullets
            if b.get_text(strip=True)
        ]
        description = " ".join(desc_list) if desc_list else "N/A"

    # ---- IMAGE URL ----
    image_url = "N/A"
    img_tag = soup.find("img", {"id": "landingImage"})

    if img_tag:
        image_url = img_tag.get("src") or img_tag.get("data-old-hires") or "N/A"

    return {
        "price": price,
        "description": description,
        "image_url": image_url
    }


def main():
    if len(sys.argv) < 2:
        print("Usage: python scraper.py <amazon_url> [--json]")
        sys.exit(1)

    url = sys.argv[1]
    json_flag = "--json" in sys.argv

    html, error = fetch_page(url)

    if error:
        print(error)
        sys.exit(1)

    data = parse_html(html)

    # Output
    if json_flag:
        print(json.dumps(data, indent=2))
    else:
        print(f"Price: {data['price']}")
        print(f"Description: {data['description']}")
        print(f"Image URL: {data['image_url']}")


if __name__ == "__main__":
    main()
