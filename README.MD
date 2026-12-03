# Data Analytics & Machine Learning Portfolio

A collection of four end-to-end Python projects demonstrating practical applications of **Data Analytics, Web Scraping, Exploratory Data Analysis (EDA), Data Visualization, and Natural Language Processing (NLP).**

This repository showcases the complete data analysis workflow, from collecting and cleaning raw data to performing statistical analysis, generating meaningful visualizations, extracting insights, and presenting data-driven conclusions.

---

## 📁 Repository Structure

```text
Data-Analysis/
│
├── .gitignore
├── README.md
│
├── Task1_Web_Scraping/
│   ├── output/
│   │   ├── books_dataset.csv
│   │   └── scraping_summary.csv
│   ├── requirements.txt
│   └── web_scraping.py
│
├── Task2_EDA/
│   ├── WA_Fn-UseC_-Telco-Customer-Churn.csv
│   ├── eda_analysis.py
│   ├── requirements.txt
│   ├── telco_eda_dashboard.png
│   └── trends_patterns_anomalies.png
│
├── Task3_Data_Visualization/
│   ├── Task3_Output/
│   │   ├── business_insights.txt
│   │   ├── category_discount_analysis.png
│   │   ├── category_performance.png
│   │   ├── category_summary.csv
│   │   ├── customer_segment_analysis.png
│   │   ├── discount_analysis.png
│   │   ├── discount_summary.csv
│   │   ├── monthly_performance.csv
│   │   ├── monthly_sales_profit.png
│   │   ├── regional_profit_heatmap.png
│   │   ├── segment_summary.csv
│   │   ├── shipping_mode_analysis.png
│   │   ├── shipping_summary.csv
│   │   ├── subcategory_profitability.png
│   │   ├── subcategory_summary.csv
│   │   ├── superstore_executive_dashboard.png
│   │   ├── superstore_portfolio_deepdive.png
│   │   └── top_10_profitable_states.png
│   ├── Sample - Superstore.csv
│   ├── requirements.txt
│   └── task3_visualization.py
│
└── Task4_Sentiment_Analysis/
    ├── data/
    │   └── raw/
    │       └── Tweets.csv
    ├── outputs/
    │   ├── airline_sentiment.png
    │   ├── airline_sentiment_percentage.png
    │   ├── airline_sentiment_summary.csv
    │   ├── analyzed_tweets.csv
    │   ├── business_insights.txt
    │   ├── classification_report.txt
    │   ├── emotion_distribution.png
    │   ├── emotion_summary.csv
    │   ├── sentiment_distribution.png
    │   └── sentiment_summary.csv
    └── src/
        ├── __init__.py
        ├── run_analysis.py
        ├── sentiment_analyzer.py
        └── visualizations.py
```

---

## 📌 Project Overview

This portfolio consists of four projects, each focusing on a different aspect of data analytics and data science.

| Task | Project | Focus Area | Dataset |
|---|---|---|---|
| 1 | Web Scraping | Data Collection & Cleaning | Books to Scrape |
| 2 | Exploratory Data Analysis | EDA & Hypothesis Testing | Telco Customer Churn |
| 3 | Data Visualization | Business Intelligence & Storytelling | Sample Superstore |
| 4 | Sentiment Analysis | NLP & Emotion Detection | US Airline Tweets |

### Technologies & Libraries Used

- **Programming Language:** Python
- **Data Manipulation:** Pandas, NumPy
- **Web Scraping:** Requests, BeautifulSoup4
- **Data Visualization:** Matplotlib, Seaborn
- **Statistical Analysis:** SciPy
- **Natural Language Processing:** NLTK (VADER), NRCLex
- **Machine Learning Evaluation:** Scikit-learn

---

# 🔹 Task 1: Web Scraping & Data Cleaning

**Directory:** `Task1_Web_Scraping/`

### Objective

To develop a structured web scraping pipeline that extracts book information from multiple pages of the Books to Scrape website, cleans and validates the collected data, and exports the results into CSV files for further analysis.

### Key Implementations

**1. HTTP Session & Pagination**

- Uses `requests.Session()` for persistent HTTP connections.
- Implements a custom User-Agent header.
- Introduces a 1-second delay between requests.
- Scrapes up to five pages of book listings.

**2. Data Extraction**

Uses BeautifulSoup to extract the following information:

- Book Title
- Price (£)
- Rating (converted from text into numerical values from 1 to 5)
- Rating Category
- Availability
- Product URL
- Source Page

**3. Data Cleaning & Validation**

- Removes duplicate book records.
- Converts price and rating values into numeric formats.
- Handles missing values.
- Validates price and rating ranges.

**4. Data Analysis**

Generates statistical summaries, including:

- Total number of books collected.
- Average, minimum, and maximum book prices.
- Average rating.
- Rating distribution.
- Availability counts.
- Page-wise collection statistics.

### Generated Outputs

**Location:** `Task1_Web_Scraping/output/`

| File | Description |
|---|---|
| `books_dataset.csv` | Cleaned and validated book dataset |
| `scraping_summary.csv` | Summary statistics and key scraping metrics |

### How to Run

```bash
cd Task1_Web_Scraping
pip install -r requirements.txt
python web_scraping.py
```

---

# 🔹 Task 2: Exploratory Data Analysis (EDA)

**Directory:** `Task2_EDA/`

### Objective

To perform comprehensive Exploratory Data Analysis on the Telco Customer Churn dataset to identify customer churn patterns, understand influencing factors, detect anomalies, perform statistical hypothesis testing, and examine data quality issues.

### Key Implementations

**1. Structured Exploratory Data Analysis**

Investigates seven important business and data-quality questions related to:

- Overall customer churn rate.
- Contract types and churn.
- Internet services and churn.
- Monthly charges.
- Customer tenure.
- Payment methods.
- Data anomalies and quality issues.

**2. Data Cleaning**

- Removes unnecessary whitespace from categorical variables.
- Converts `TotalCharges` into numeric format.
- Identifies blank and missing records.

**3. Trend and Pattern Analysis**

- Groups customers based on tenure (0–12, 13–24, 25–48, and 49–72 months).
- Analyzes churn rates across different tenure groups.
- Examines average monthly spending.
- Compares churn rates across contract types, internet services, and payment methods.

**4. Anomaly Detection**

Uses two statistical approaches:

- **IQR (Interquartile Range):** Identifies outliers based on quartiles.
- **Z-Score:** Detects extreme values using the threshold |z| > 3.

Analyzes outliers in tenure, MonthlyCharges, and TotalCharges.

Also identifies long-term customers (tenure ≥ 60 months) with high monthly charges (> 100) who have churned.

**5. Statistical Hypothesis Testing**

Applies the following statistical tests:

- **Welch's Independent Samples t-test:** Compares monthly charges between churned and retained customers.
- **Mann–Whitney U Test:** Performs a non-parametric comparison of monthly charges.
- **Chi-Square Test of Independence:** Examines the association between contract type and customer churn.
- **Cramér's V:** Measures the strength of association between contract type and churn.

**6. Data Quality Audit**

Examines:

- Missing and whitespace values.
- Duplicate records and customer IDs.
- Target class imbalance.
- Customer ID uniqueness.
- Redundant service categories.
- Numerical range validity.

### Generated Outputs

**Location:** `Task2_EDA/`

| File | Description |
|---|---|
| `telco_eda_dashboard.png` | Six-panel EDA dashboard covering churn, contract types, internet services, monthly charges, tenure, and numerical correlations |
| `trends_patterns_anomalies.png` | Three-panel visualization showing tenure groups, payment methods, and tenure versus total charges with high-billing churn highlights |

### How to Run

```bash
cd Task2_EDA
pip install -r requirements.txt
python eda_analysis.py
```

---

# 🔹 Task 3: Data Visualization & Business Storytelling

**Directory:** `Task3_Data_Visualization/`

### Objective

To transform raw Superstore retail transaction data into meaningful business insights using data analysis, statistical summaries, and professional visualizations. The project focuses on identifying sales trends, profitability patterns, customer segments, regional performance, and the impact of discounts.

### Key Implementations

**1. Data Validation & Feature Engineering**

- Loads the Superstore dataset using Windows-1252 encoding.
- Validates required dataset columns.
- Converts Order Date into a datetime format.
- Creates additional features such as Year, Month, YearMonth, and Quarter.
- Calculates Profit Margin (%) and Discount (%).

**2. Executive Business KPIs**

Calculates important business performance indicators:

- Total Sales.
- Total Profit.
- Overall Profit Margin.
- Number of Unique Orders.
- Average Order Value.
- Number of Unique Customers.

**3. Business Performance Analysis**

Analyzes business performance across multiple dimensions:

- **Time-Based Analysis:** Monthly and quarterly sales and profit trends.
- **Category Analysis:** Sales and profitability across product categories.
- **Subcategory Analysis:** Identifies profitable and loss-making subcategories.
- **Customer Segment Analysis:** Compares performance across customer segments.
- **Shipping Analysis:** Evaluates shipping modes and their profitability.
- **Regional Analysis:** Examines profitability across regions and categories.
- **State-Level Analysis:** Identifies the top 10 most profitable states.

**4. Discount Impact Analysis**

- Compares transactions with discounts ≤ 20% and > 20%.
- Examines the relationship between discount levels and profitability.
- Evaluates discount impact across individual product categories.

### Generated Outputs

**Location:** `Task3_Data_Visualization/Task3_Output/`

**A. Executive Dashboards**

| File | Description |
|---|---|
| `superstore_executive_dashboard.png` | Executive dashboard featuring key business KPIs and five analytical charts |
| `superstore_portfolio_deepdive.png` | Detailed dashboard covering customer segments, shipping performance, and top 10 profitable states |

**B. Individual Visualizations**

| File | Description |
|---|---|
| `monthly_sales_profit.png` | Monthly sales and profit trends |
| `category_performance.png` | Category-wise business performance |
| `subcategory_profitability.png` | Subcategory-level profitability |
| `discount_analysis.png` | Discount impact on profitability |
| `category_discount_analysis.png` | Category-wise discount analysis |
| `regional_profit_heatmap.png` | Regional and category profit comparison |
| `customer_segment_analysis.png` | Customer segment performance |
| `shipping_mode_analysis.png` | Shipping mode performance |
| `top_10_profitable_states.png` | Top 10 profitable states |

**C. CSV Reports & Business Insights**

| File | Description |
|---|---|
| `category_summary.csv` | Category-wise performance metrics |
| `segment_summary.csv` | Customer segment summaries |
| `shipping_summary.csv` | Shipping mode performance |
| `subcategory_summary.csv` | Subcategory profitability |
| `monthly_performance.csv` | Monthly business performance |
| `discount_summary.csv` | Discount analysis summary |
| `business_insights.txt` | Key findings and actionable business recommendations |

### How to Run

```bash
cd Task3_Data_Visualization
pip install -r requirements.txt
python task3_visualization.py
```

---

# 🔹 Task 4: Sentiment Analysis & Emotion Detection

**Directory:** `Task4_Sentiment_Analysis/`

### Objective

To analyze customer opinions and emotional patterns expressed in US Airline tweets using Natural Language Processing (NLP). The project applies lexicon-based sentiment analysis and emotion detection to classify tweets, evaluate prediction performance against existing labels, and generate meaningful visual insights.

### Key Implementations

**1. Text Preprocessing**

Implemented in `sentiment_analyzer.py`:

- Removes URLs and user mentions.
- Replaces HTML-encoded `&amp;` with "and".
- Normalizes text.
- Removes unnecessary whitespace.

**2. Sentiment Analysis Using VADER**

Uses NLTK's VADER (Valence Aware Dictionary and sEntiment Reasoner) to calculate:

- Negative Score.
- Neutral Score.
- Positive Score.
- Compound Score.

Classifies tweets based on compound scores:

| Compound Score | Sentiment |
|---|---|
| ≥ 0.05 | Positive |
| ≤ -0.05 | Negative |
| Between -0.05 and 0.05 | Neutral |

**3. Emotion Detection Using NRCLex**

Uses NRCLex to identify eight different emotions:

1. Anger
2. Anticipation
3. Disgust
4. Fear
5. Joy
6. Sadness
7. Surprise
8. Trust

Identifies the dominant emotion expressed in each tweet.

**4. Sentiment Classification & Evaluation**

Implemented in `run_analysis.py`:

- Loads the raw Tweets dataset.
- Performs text preprocessing.
- Applies VADER sentiment analysis.
- Performs emotion detection using NRCLex.
- Compares predicted sentiment with the existing `airline_sentiment` labels.
- Evaluates classification performance using Scikit-learn.

Evaluation metrics and tools include:

- Accuracy Score.
- Classification Report.
- Confusion Matrix.

**5. Data Visualization**

Implemented in `visualizations.py`.

Generates visualizations covering:

- Overall sentiment distribution.
- Airline-wise sentiment counts.
- Airline-wise sentiment percentages.
- Emotion distribution.

**6. Business Insights**

Generates a business insights report highlighting important customer feedback patterns and limitations of lexicon-based NLP approaches.

### Generated Outputs

**Location:** `Task4_Sentiment_Analysis/outputs/`

**A. Visualizations**

| File | Description |
|---|---|
| `sentiment_distribution.png` | Overall positive, negative, and neutral sentiment distribution |
| `airline_sentiment.png` | Airline-wise sentiment counts |
| `airline_sentiment_percentage.png` | Airline-wise sentiment percentages |
| `emotion_distribution.png` | Distribution of detected emotions |

**B. CSV Files**

| File | Description |
|---|---|
| `analyzed_tweets.csv` | Preprocessed tweets with sentiment and emotion results |
| `sentiment_summary.csv` | Overall sentiment summary |
| `airline_sentiment_summary.csv` | Airline-wise sentiment summary |
| `emotion_summary.csv` | Emotion distribution summary |

**C. Reports**

| File | Description |
|---|---|
| `classification_report.txt` | Classification evaluation results |
| `business_insights.txt` | Key findings, observations, and business insights |

### How to Run

```bash
cd Task4_Sentiment_Analysis
pip install pandas nltk NRCLex scikit-learn matplotlib seaborn
python -m src.run_analysis
```

---

## ⚙️ Prerequisites & Installation

### Requirements

- Python 3.8 or above.
- pip (Python package installer).
- Visual Studio Code or any Python-compatible code editor.
- Internet connection for Task 1 web scraping.

### Installation Guide

**1. Clone the Repository**

```bash
git clone https://github.com/dhivyarajesh7614-creator/Data-Analysis.git
```

**2. Navigate to the Project Directory**

```bash
cd Data-Analysis
```

**3. Install Dependencies**

Each task has its own `requirements.txt` file, allowing dependencies to be installed separately.

For example, to install Task 1 dependencies:

```bash
cd Task1_Web_Scraping
pip install -r requirements.txt
```

Repeat the process for the other tasks.

**Note:** Task 4 dependencies can be installed using the installation command provided in its respective section.

---

## 🎯 Skills Demonstrated

Through these projects, the portfolio demonstrates practical experience in:

- Python Programming.
- Web Scraping and Data Collection.
- Data Cleaning and Preprocessing.
- Exploratory Data Analysis (EDA).
- Statistical Analysis and Hypothesis Testing.
- Outlier and Anomaly Detection.
- Data Visualization and Dashboard Development.
- Business Intelligence and Data Storytelling.
- Natural Language Processing (NLP).
- Sentiment Analysis and Emotion Detection.
- Data Interpretation and Insight Generation.
- CSV Data Export and Reporting.

---

## 👩‍💻 Author

**Dhivya R**

Data Science Student | Aspiring Data Analyst

GitHub: [dhivyarajesh7614-creator](https://github.com/dhivyarajesh7614-creator)

---

*This portfolio represents my continuous learning and practical exploration of Python, Data Analytics, and Data Science through real-world datasets and hands-on projects.*
