
import time
import logging
from pathlib import Path

import requests
import pandas as pd
from bs4 import BeautifulSoup
from urllib.parse import urljoin


# =====================================================
# 1. PROJECT CONFIGURATION
# =====================================================

BASE_URL = "https://books.toscrape.com/"
START_URL = urljoin(BASE_URL, "catalogue/page-1.html")

OUTPUT_DIR = Path("output")
OUTPUT_DIR.mkdir(exist_ok=True)

DATASET_FILE = OUTPUT_DIR / "books_dataset.csv"
SUMMARY_FILE = OUTPUT_DIR / "scraping_summary.csv"

MAX_PAGES = 5
REQUEST_DELAY = 1

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; EducationalScraper/1.0)"
}

RATING_MAP = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s"
)


# =====================================================
# 2. CREATE HTTP SESSION
# =====================================================

session = requests.Session()
session.headers.update(HEADERS)


# =====================================================
# 3. FETCH WEBSITE PAGE
# =====================================================

def fetch_page(url):

    try:
        response = session.get(url, timeout=15)

        # Check HTTP response status
        response.raise_for_status()

        return BeautifulSoup(
            response.text,
            "html.parser"
        )

    except requests.RequestException as error:

        logging.error(f"Failed to access {url}: {error}")
        return None


# =====================================================
# 4. EXTRACT BOOK INFORMATION
# =====================================================

def extract_books(soup, page_number):

    books = []

    book_elements = soup.find_all(
        "article",
        class_="product_pod"
    )

    for book in book_elements:

        try:

            # Extract title
            title_tag = book.select_one("h3 a")

            title = (
                title_tag.get("title", "").strip()
                if title_tag else None
            )

            # Extract product URL
            relative_url = (
                title_tag.get("href")
                if title_tag else None
            )

            product_url = (
                urljoin(START_URL, relative_url)
                if relative_url else None
            )

            # Extract and clean price
            price_tag = book.select_one(
                "p.price_color"
            )

            raw_price = (
                price_tag.get_text(strip=True)
                if price_tag else ""
            )

            clean_price = (
                raw_price
                .replace("Â", "")
                .replace("£", "")
                .strip()
            )

            price = float(clean_price)

            # Extract star rating
            rating_tag = book.select_one(
                "p.star-rating"
            )

            rating_word = (
                rating_tag.get("class", [None, None])[1]
                if rating_tag and len(
                    rating_tag.get("class", [])
                ) > 1 else None
            )

            numeric_rating = RATING_MAP.get(
                rating_word
            )

            # Extract availability
            availability_tag = book.select_one(
                "p.instock.availability"
            )

            availability = (
                availability_tag.get_text(" ", strip=True)
                if availability_tag else "Unknown"
            )

            # Validate required fields
            if not title or price < 0 or numeric_rating is None:
                logging.warning(
                    f"Skipping invalid record: {title}"
                )
                continue

            books.append({

                "Book Title": title,
                "Price (£)": price,
                "Rating": numeric_rating,
                "Rating Category": rating_word,
                "Availability": availability,
                "Product URL": product_url,
                "Source Page": page_number

            })

        except (ValueError, TypeError, IndexError) as error:

            logging.warning(
                f"Could not process a book: {error}"
            )

    return books


# =====================================================
# 5. WEB NAVIGATION AND PAGINATION
# =====================================================

def scrape_website():

    all_books = []

    current_url = START_URL
    page_number = 1

    while current_url and page_number <= MAX_PAGES:

        logging.info(
            f"Scraping page {page_number}: {current_url}"
        )

        soup = fetch_page(current_url)

        if soup is None:
            logging.warning(
                "Stopping because the page could not be fetched."
            )
            break

        # Extract book information
        page_books = extract_books(
            soup,
            page_number
        )

        all_books.extend(page_books)

        logging.info(
            f"Collected {len(page_books)} books from page {page_number}"
        )

        # Find the Next Page link in HTML
        next_link = soup.select_one(
            "li.next a"
        )

        if next_link and next_link.get("href"):

            next_url = urljoin(
                current_url,
                next_link["href"]
            )

            current_url = next_url

        else:

            current_url = None

        page_number += 1

        time.sleep(REQUEST_DELAY)

    return all_books


# =====================================================
# 6. DATA CLEANING AND VALIDATION
# =====================================================

def clean_and_validate_data(all_books):

    df = pd.DataFrame(all_books)

    if df.empty:

        raise ValueError(
            "No book records were collected. Check website access."
        )

    # Remove duplicate books
    df.drop_duplicates(
        subset=["Book Title"],
        keep="first",
        inplace=True
    )

    # Ensure correct data types
    df["Price (£)"] = pd.to_numeric(
        df["Price (£)"],
        errors="coerce"
    )

    df["Rating"] = pd.to_numeric(
        df["Rating"],
        errors="coerce"
    )

    # Handle missing values
    df.dropna(
        subset=["Book Title", "Price (£)", "Rating"],
        inplace=True
    )

    # Validate price and rating ranges
    df = df[
        (df["Price (£)"] >= 0) &
        (df["Rating"].between(1, 5))
    ]

    df.reset_index(drop=True, inplace=True)

    return df


# =====================================================
# 7. SAVE CUSTOM DATASET
# =====================================================

def save_dataset(df):

    df.to_csv(
        DATASET_FILE,
        index=False,
        encoding="utf-8-sig"
    )

    logging.info(
        f"Dataset saved successfully: {DATASET_FILE}"
    )


# =====================================================
# 8. BASIC DATA ANALYSIS
# =====================================================

def perform_analysis(df):

    print("\n" + "=" * 55)
    print("          WEB SCRAPING DATASET ANALYSIS")
    print("=" * 55)

    print("\n1. DATASET INFORMATION")

    print(f"Total Books Collected: {len(df)}")
    print(f"Total Columns: {len(df.columns)}")

    print("\n2. FIRST FIVE RECORDS")

    print(df.head().to_string(index=False))

    print("\n3. DATA TYPES")

    print(df.dtypes)

    print("\n4. MISSING VALUES")

    print(df.isnull().sum())

    print("\n5. PRICE ANALYSIS")

    print(f"Average Price: £{df['Price (£)'].mean():.2f}")
    print(f"Minimum Price: £{df['Price (£)'].min():.2f}")
    print(f"Maximum Price: £{df['Price (£)'].max():.2f}")

    print("\n6. RATING ANALYSIS")

    print(df["Rating"].value_counts().sort_index())

    print("\n7. AVAILABILITY ANALYSIS")

    print(df["Availability"].value_counts())

    print("\n8. PAGE-WISE COLLECTION")

    print(df["Source Page"].value_counts().sort_index())

    # Create summary dataset
    summary = pd.DataFrame({

        "Metric": [
            "Total Books",
            "Average Price (£)",
            "Minimum Price (£)",
            "Maximum Price (£)",
            "Average Rating",
            "Unique Ratings",
            "Missing Values"
        ],

        "Value": [
            len(df),
            round(df["Price (£)"].mean(), 2),
            round(df["Price (£)"].min(), 2),
            round(df["Price (£)"].max(), 2),
            round(df["Rating"].mean(), 2),
            df["Rating"].nunique(),
            int(df.isnull().sum().sum())
        ]

    })

    summary.to_csv(
        SUMMARY_FILE,
        index=False,
        encoding="utf-8-sig"
    )

    print("\n" + "=" * 55)
    print("SCRAPING COMPLETED SUCCESSFULLY")
    print("=" * 55)

    print(f"Final Records: {len(df)}")
    print(f"Dataset: {DATASET_FILE}")
    print(f"Summary: {SUMMARY_FILE}")


# =====================================================
# 9. MAIN PROGRAM
# =====================================================

def main():

    print("\nStarting Web Scraping Project...\n")

    # Scrape website
    scraped_books = scrape_website()

    print(
        f"\nTotal records extracted before cleaning: "
        f"{len(scraped_books)}"
    )

    # Clean and validate
    df = clean_and_validate_data(
        scraped_books
    )

    # Check expected collection
    expected_books = MAX_PAGES * 20

    print(
        f"Expected maximum records: {expected_books}"
    )

    if len(df) != expected_books:

        logging.warning(
            "Collected record count differs from expected. "
            "Check the website response and validation logs."
        )

    else:

        logging.info(
            "Record count validation successful."
        )

    # Save dataset
    save_dataset(df)

    # Analyze dataset
    perform_analysis(df)

    # Close session
    session.close()


if __name__ == "__main__":

    main()
