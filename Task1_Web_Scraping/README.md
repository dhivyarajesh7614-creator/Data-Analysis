# Task 1: Web Scraping

## CodeAlpha Data Analytics Internship

### Project Overview

This project focuses on **Web Scraping using Python** to extract structured information from a publicly accessible website and create a custom dataset for further analysis.

The project uses the **Books to Scrape** website to collect book-related information, including book titles, prices, ratings, availability and product URLs.

The extracted information is cleaned, validated, converted into a structured format and stored as CSV files using Pandas.

## Objectives

- Extract data from websites using Python libraries such as BeautifulSoup.
- Identify and collect relevant datasets from public web pages.
- Understand HTML structure and webpage navigation.
- Implement pagination to collect information from multiple pages.
- Extract meaningful information and create a custom dataset.
- Clean, validate and organize the collected data for further analysis.

## Website Used

**Website:** [Books to Scrape](https://books.toscrape.com/)

Books to Scrape is a practice website designed for learning and experimenting with web scraping techniques.

**Pages Scraped:** First 5 pages of the website.

## Technologies and Libraries Used

- **Python** – Programming language.
- **Requests** – To send HTTP requests and retrieve webpage content.
- **BeautifulSoup** – To parse HTML and extract required information.
- **Pandas** – To organize, clean and save extracted data.
- **Pathlib** – To manage file paths and directories.
- **Logging** – To track scraping progress, errors and warnings.
- **Time** – To introduce delays between webpage requests.
- **URLlib (urljoin)** – To construct and navigate webpage URLs.

## Tasks Performed

### 1. Website Access and HTML Parsing

- Established an HTTP session using the Requests library.
- Accessed the Books to Scrape website.
- Retrieved webpage content using HTTP GET requests.
- Checked HTTP response status using `raise_for_status()`.
- Parsed HTML content using BeautifulSoup with the built-in HTML parser.

### 2. Data Extraction

Extracted the following information from each book:

| Attribute | Description |
|---|---|
| Book Title | Name of the book |
| Price (£) | Price of the book |
| Rating | Numerical rating from 1 to 5 |
| Rating Category | Original star rating category |
| Availability | Stock availability information |
| Product URL | Link to the individual book |
| Source Page | Page number from which data was collected |

### 3. HTML Structure and Web Navigation

- Used HTML tags and CSS selectors to locate book information.
- Extracted book details using BeautifulSoup methods such as `find_all()` and `select_one()`.
- Implemented pagination to navigate through multiple website pages.
- Identified the Next Page link using the `li.next a` selector.
- Used `urljoin()` to construct valid URLs.
- Introduced a one-second delay between requests.

### 4. Data Cleaning and Validation

- Removed duplicate book records based on book titles.
- Converted price and rating columns into numerical data types.
- Handled missing values by removing records with missing required fields.
- Validated that book prices were non-negative.
- Ensured ratings were within the range of 1 to 5.
- Reset the dataset index after cleaning.

### 5. Custom Dataset Creation

The extracted and cleaned information was converted into a Pandas DataFrame.

The final dataset was saved in CSV format for future analysis and reuse.

### 6. Basic Data Analysis

Performed basic analysis on the collected dataset, including:

- Total number of books collected.
- Total number of columns.
- Display of the first five records.
- Inspection of data types.
- Identification of missing values.
- Average, minimum and maximum book prices.
- Distribution of book ratings.
- Book availability analysis.
- Page-wise data collection summary.

## Project Outputs

The project generates an `output` folder containing two CSV files:

**1. books_dataset.csv**

Contains the complete cleaned dataset with book titles, prices, ratings, availability, product URLs and source page information.

**2. scraping_summary.csv**

Contains a summary of the collected dataset, including:
- Total books.
- Average price.
- Minimum price.
- Maximum price.
- Average rating.
- Number of unique ratings.
- Total missing values.

## Project Structure

```text
Task-3-Web-Scraping/
│
├── web_scraping.py
│
└── output/
    ├── books_dataset.csv
    └── scraping_summary.csv
│
└── README.md
```

*Note: The Python script filename can be adjusted to match the actual filename in your repository.*

## How to Run the Project

**Step 1:** Clone or download this repository.

**Step 2:** Make sure Python is installed.

**Step 3:** Install the required libraries.

```bash
pip install requests pandas beautifulsoup4
```

**Step 4:** Run the Python script.

```bash
python web_scraping.py
```

**Step 5:** The program will access the website, extract book information, clean and validate the records, and save the generated CSV files inside the `output` folder.

## Conclusion

Web scraping was successfully implemented using Python to extract structured information from the Books to Scrape website.

The project demonstrates how to access webpages, parse HTML content, navigate multiple pages, extract relevant information, handle data-quality issues and create custom datasets.

The final extracted dataset and summary report provide organized information that can be used for further data analysis and exploration.

---

**Internship:** CodeAlpha – Data Analytics Internship  
**Task:** Task 3 – Web Scraping  
**Domain:** Data Analytics  
**Language:** Python