Data Analytics & Machine Learning Portfolio (codealpha_tasks)A unified collection of four end-to-end Python data analytics and NLP projects covering web scraping, exploratory data analysis (EDA), business data visualization, and sentiment/emotion analysis.Repository Structurecodealpha_tasks/
├── .gitignore
├── README.md
├── Task1_Web_Scraping/
│   ├── output/
│   │   ├── books_dataset.csv
│   │   └── scraping_summary.csv
│   ├── requirements.txt
│   └── web_scraping.py
├── Task2_EDA/
│   ├── WA_Fn-UseC_-Telco-Customer-Churn.csv
│   ├── eda_analysis.py
│   ├── requirements.txt
│   ├── telco_eda_dashboard.png
│   └── trends_patterns_anomalies.png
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
Overview of TasksTaskFocus AreaDataset / TargetCore LibrariesTask 1Web Scraping & Data CleaningBooks to Scrape (books.toscrape.com)requests, beautifulsoup4, pandasTask 2Exploratory Data Analysis & Hypothesis TestingWA_Fn-UseC_-Telco-Customer-Churn.csvpandas, numpy, scipy, matplotlib, seabornTask 3Business Intelligence & Data StorytellingSample - Superstore.csvpandas, numpy, matplotlib, seabornTask 4Sentiment Analysis & Emotion DetectionTweets.csv (US Airline Tweets)pandas, nltk (VADER), NRCLex, scikit-learn, matplotlib, seabornTask 1: Web Scraping (Task1_Web_Scraping)ObjectiveBuild a polite, structured web scraping pipeline to extract book catalog data across multiple pages, clean and validate the records, and export both the full dataset and summary statistics.Key Implementation Details (web_scraping.py)HTTP Session & Pagination: Uses a persistent requests.Session() with a custom User-Agent header (EducationalScraper/1.0) and a 1-second delay (REQUEST_DELAY = 1) between requests across up to MAX_PAGES = 5 pages.Data Extraction: Parses article.product_pod elements with BeautifulSoup to extract:Book TitlePrice (£) (cleaned numeric float)Rating (numeric 1–5 mapped from One–Five) and Rating CategoryAvailabilityProduct URL (resolved via urljoin)Source PageCleaning & Validation: Drops duplicate titles, enforces numeric types, removes null entries, and validates price (>= 0) and rating (1–5) bounds.Analysis: Prints dataset info, price statistics (mean, min, max), rating distribution, availability counts, and page-wise collection counts.Outputs (Task1_Web_Scraping/output/)books_dataset.csv — Cleaned book records (UTF-8 with BOM).scraping_summary.csv — Key summary metrics (total books, average/min/max price, average rating, unique ratings, missing values).How to Runcd Task1_Web_Scraping
pip install -r requirements.txt
python web_scraping.py
Task 2: Exploratory Data Analysis (Task2_EDA)ObjectivePerform comprehensive exploratory data analysis on the Telco Customer Churn dataset to uncover customer churn drivers, detect anomalies, validate hypotheses statistically, and document data-quality issues for downstream modeling.Key Implementation Details (eda_analysis.py)Structured EDA Framework: Answers 7 core business and data-quality questions covering overall churn rate, contract types, internet services, monthly charges, tenure, payment methods, and anomalies.Data Cleaning: Strips whitespace from categorical fields and coerces TotalCharges to numeric (identifying blank/whitespace records).Trends & Patterns:Segments customers into Tenure_Group bins (0-12, 13-24, 25-48, 49-72 months) to track churn rate and average monthly spend over tenure.Computes churn rates across Contract, InternetService, and PaymentMethod.Anomaly Detection: Applies both IQR and Z-score (|z| > 3) outlier detection on tenure, MonthlyCharges, and TotalCharges, and isolates long-term (tenure >= 60), high-billing (MonthlyCharges > 100) churned customers.Statistical Hypothesis Testing:Welch's Independent t-test & Mann-Whitney U test: Evaluates differences in MonthlyCharges between churned and retained customers.Chi-Square Test of Independence & Cramér's V: Measures the association and effect size between Contract type and Churn.Data Quality Audit: Reports missing/whitespace TotalCharges, duplicate rows/IDs, target class imbalance, customerID cardinality, redundant service categories (No internet service, No phone service), and numerical range checks.Outputs (Task2_EDA/)trends_patterns_anomalies.png — 3-panel visual covering churn by tenure group, churn by payment method, and tenure vs. TotalCharges with high-billing churn highlights.telco_eda_dashboard.png — 6-panel EDA dashboard covering overall churn, contract churn, internet service churn, monthly charges density, tenure vs. churn boxplot, and a numerical correlation heatmap.How to Runcd Task2_EDA
pip install -r requirements.txt
python eda_analysis.py
Task 3: Data Visualization & Business Storytelling (Task3_Data_Visualization)ObjectiveTransform raw Superstore retail transaction data into executive dashboards, deep-dive charts, aggregated CSV summaries, and actionable business recommendations.Key Implementation Details (task3_visualization.py)Validation & Feature Engineering: Loads Sample - Superstore.csv (windows-1252 encoding), validates required columns, parses Order Date, and engineers Year, Month, YearMonth, Quarter, Profit Margin (%), and Discount (%).Executive KPIs: Computes Total Sales, Total Profit, Overall Profit Margin, Unique Orders, Average Order Value, and Unique Customers.Business Analysis: Evaluates monthly/quarterly trends, category and sub-category profitability (flagging loss-making sub-categories), customer segments, shipping modes, top 10 profitable states, regional × category profit matrices, and discount impact (<= 20% vs. > 20%, overall and per category).Outputs (Task3_Data_Visualization/Task3_Output/)Dashboards:superstore_executive_dashboard.png — KPI banner + 5-chart executive overviewsuperstore_portfolio_deepdive.png — Segment performance, shipping margin, and top 10 statesIndividual Charts:monthly_sales_profit.png, category_performance.png, subcategory_profitability.png, discount_analysis.png, category_discount_analysis.png, regional_profit_heatmap.png, customer_segment_analysis.png, shipping_mode_analysis.png, top_10_profitable_states.pngData Summaries & Report:category_summary.csv, segment_summary.csv, shipping_summary.csv, subcategory_summary.csv, monthly_performance.csv, discount_summary.csvbusiness_insights.txtHow to Runcd Task3_Data_Visualization
pip install -r requirements.txt
python task3_visualization.py
Task 4: Sentiment Analysis & Emotion Detection (Task4_Sentiment_Analysis)ObjectiveAnalyze customer sentiment and emotional signals in US Airline tweets using lexicon-based NLP models, evaluate predictions against labeled ground truth, and visualize sentiment and emotion distributions across airlines.Key Implementation Details (src/)sentiment_analyzer.py:clean_text(): Removes URLs and @mentions, normalizes &amp; to and, and collapses extra whitespace.analyze_sentiment(): Uses NLTK's VADER (SentimentIntensityAnalyzer) to compute negative_score, neutral_score, positive_score, and compound_score, classifying tweets as positive (>= 0.05), negative (<= -0.05), or neutral.detect_emotions(): Uses NRCLex to count matches across 8 emotions (anger, anticipation, disgust, fear, joy, sadness, surprise, trust) and identify dominant_emotion.run_analysis.py:Loads data/raw/Tweets.csv, runs preprocessing, sentiment classification, and emotion detection.Evaluates predictions against airline_sentiment using scikit-learn (accuracy_score, classification_report, confusion_matrix).Exports summary tables, visualizations, and a business insights report (including lexicon limitations).visualizations.py:Generates overall sentiment, airline-level stacked counts, airline-level percentage proportions, and NRC emotion distribution charts.Outputs (Task4_Sentiment_Analysis/outputs/)Charts: sentiment_distribution.png, airline_sentiment.png, airline_sentiment_percentage.png, emotion_distribution.pngCSVs: analyzed_tweets.csv, sentiment_summary.csv, airline_sentiment_summary.csv, emotion_summary.csvReports: classification_report.txt, business_insights.txtHow to Runcd Task4_Sentiment_Analysis
pip install pandas nltk NRCLex scikit-learn matplotlib seaborn
python -m src.run_analysis
PrerequisitesPython 3.8+pip (and optionally a virtual environment such as venv)Task-specific dependencies listed in each task's requirements.txt (or installed via pip for Task 4)