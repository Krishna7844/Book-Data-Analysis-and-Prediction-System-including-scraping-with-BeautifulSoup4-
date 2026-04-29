import requests
from bs4 import BeautifulSoup
import csv
import concurrent.futures
from urllib.parse import urljoin
import time
import re

BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"
MAIN_URL = "https://books.toscrape.com/catalogue/"

def get_book_links(page_num):
    """Scrape the catalogue page to get all book detail URLs."""
    url = BASE_URL.format(page_num)
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")
        books = soup.find_all("article", class_="product_pod")
        links = []
        for book in books:
            href = book.h3.a["href"]
            links.append(urljoin(MAIN_URL, href))
        return links
    except Exception as e:
        print(f"Error fetching page {page_num}: {e}")
        return []

def scrape_book_details(url):
    """Scrape the individual book page for detailed data."""
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")

        # Title
        title = soup.find("h1").text if soup.find("h1") else "N/A"

        # Product Information Table
        product_info = {}
        table = soup.find("table", class_="table-striped")
        if table:
            rows = table.find_all("tr")
            for row in rows:
                key = row.find("th").text.strip()
                val = row.find("td").text.strip()
                product_info[key] = val

        upc = product_info.get("UPC", "N/A")
        
        # Price (remove '£')
        price_str = product_info.get("Price (excl. tax)", "0")
        price = re.sub(r'[^\d.]', '', price_str)
        try:
            price = float(price)
        except:
            price = 0.0

        # Availability
        availability_str = product_info.get("Availability", "")
        # Extract numbers like "In stock (22 available)"
        avail_match = re.search(r'\d+', availability_str)
        availability = int(avail_match.group()) if avail_match else 0

        # Category
        breadcrumb = soup.find("ul", class_="breadcrumb")
        if breadcrumb:
            links = breadcrumb.find_all("a")
            category = links[2].text.strip() if len(links) >= 3 else "N/A"
        else:
            category = "N/A"

        # Rating
        rating_elem = soup.find("p", class_="star-rating")
        rating_map = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}
        rating = 0
        if rating_elem:
            classes = rating_elem.get("class", [])
            for c in classes:
                if c in rating_map:
                    rating = rating_map[c]

        # Description
        desc_elem = soup.find("div", id="product_description")
        if desc_elem and desc_elem.find_next_sibling("p"):
            description = desc_elem.find_next_sibling("p").text.strip()
        else:
            description = "N/A"

        return {
            "UPC": upc,
            "Title": title,
            "Category": category,
            "Price": price,
            "Rating": rating,
            "Availability": availability,
            "Description": description,
            "URL": url
        }
    except Exception as e:
        print(f"Error fetching details for {url}: {e}")
        return None

def main():
    start_time = time.time()
    print("Starting scraping process for books.toscrape.com...")

    # Step 1: Collect all book URLs across 50 pages
    all_book_links = []
    print("Fetching catalogue pages...")
    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as executor:
        pages = list(range(1, 51))
        results = executor.map(get_book_links, pages)
        for links in results:
            all_book_links.extend(links)

    print(f"Found {len(all_book_links)} book links. Fetching details...")

    # Step 2: Scrape details for each book
    scraped_books = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=20) as executor:
        results = executor.map(scrape_book_details, all_book_links)
        for idx, book in enumerate(results, 1):
            if book:
                scraped_books.append(book)
            if idx % 100 == 0:
                print(f"Processed {idx}/{len(all_book_links)} books...")

    # Step 3: Save to CSV
    csv_file = "scraped_books.csv"
    if scraped_books:
        keys = scraped_books[0].keys()
        with open(csv_file, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=keys)
            writer.writeheader()
            writer.writerows(scraped_books)
        print(f"\nSuccessfully scraped {len(scraped_books)} books and saved to {csv_file}")
    else:
        print("\nNo data scraped.")

    elapsed = time.time() - start_time
    print(f"Total time taken: {elapsed:.2f} seconds.")

if __name__ == "__main__":
    main()
