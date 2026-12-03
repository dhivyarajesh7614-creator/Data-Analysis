# Task 2: Exploratory Data Analysis (EDA)

## CodeAlpha Data Analytics Internship

### Project Overview
This project focuses on performing **Exploratory Data Analysis (EDA)** on the **Telco Customer Churn Dataset** using Python. The main objective is to understand customer behaviour, explore the structure of the dataset, identify meaningful trends and patterns, detect anomalies, and investigate factors associated with customer churn.

EDA helps uncover useful insights from raw data and prepares the dataset for further analysis and predictive modelling.

## Objectives
- Ask meaningful questions about the dataset before performing analysis.
- Explore the dataset structure, variables, and data types.
- Identify trends, patterns, relationships, and anomalies.
- Perform statistical hypothesis testing to validate assumptions.
- Detect missing values, duplicates, outliers, and other data-quality issues.
- Generate visualizations to communicate analytical findings.

## Dataset
**Dataset Name:** Telco Customer Churn

The dataset contains customer-related information about a telecommunications company, including:
- Customer demographics
- Services subscribed by customers
- Contract types
- Payment methods
- Monthly and total charges
- Customer tenure
- Customer churn status

**Target Variable:** `Churn` (Yes/No)

## Technologies and Libraries Used
- **Python** – Programming language
- **Pandas** – Data manipulation and analysis
- **NumPy** – Numerical operations
- **Matplotlib** – Data visualization
- **Seaborn** – Statistical data visualization
- **SciPy** – Statistical analysis and hypothesis testing

## Tasks Performed

### 1. Asking Meaningful Questions
Several questions were formulated before analysis, such as:
- What is the overall customer churn rate?
- Which contract types experience the highest churn?
- Which internet services have the highest churn?
- Do churned customers pay higher monthly charges?
- How does customer tenure influence churn?
- Which payment methods are associated with higher churn?

### 2. Exploring Data Structure
- Examined dataset dimensions (rows and columns).
- Identified column names and data types.
- Displayed the first five records.
- Generated descriptive statistical summaries.
- Identified numerical and categorical variables.
- Examined unique values in each column.

### 3. Identifying Trends, Patterns and Anomalies
**Trends:**
- Overall customer churn distribution.
- Churn rate across different customer tenure groups.
- Average monthly charges across tenure groups.

**Patterns:**
- Customer churn based on contract type.
- Churn based on internet service.
- Churn based on payment methods.

**Anomalies:**
- Detected outliers using the Interquartile Range (IQR) method.
- Applied the Z-score method to identify unusual numerical values.
- Investigated long-term customers with high monthly charges who discontinued their services.

### 4. Hypothesis Testing and Statistical Validation

The following statistical tests were performed:

**Welch's Independent T-Test**
- Compared the average monthly charges of churned and retained customers.
- Tested whether the difference between the two group means was statistically significant.

**Mann-Whitney U Test**
- Compared the monthly charge distributions of churned and retained customers.
- Provided an additional non-parametric statistical test.

**Chi-Square Test of Independence**
- Examined the association between contract type and customer churn.
- Used Cramér's V to measure the strength of association.

A significance level of **0.05** was used for hypothesis testing.

### 5. Detecting Data Quality Issues
The following potential data-quality issues were investigated:
- Missing values.
- Duplicate records and customer IDs.
- Target class imbalance.
- Inconsistent categorical values.
- High-cardinality customer identifiers.
- Redundant service categories.
- Invalid numerical ranges.
- Data type inconsistencies in the `TotalCharges` column.

Basic preprocessing was also performed by removing unnecessary whitespace and converting `TotalCharges` into a numerical format.

### 6. Data Visualization
Visualizations were generated using Matplotlib and Seaborn to understand the dataset more effectively.

The visualizations include:
- Customer churn distribution.
- Churn rate by contract type.
- Churn rate by internet service.
- Monthly charges distribution.
- Customer tenure versus churn.
- Numerical correlation heatmap.
- Churn rate across tenure groups.
- Payment method churn comparison.
- Tenure versus total charges scatter plot.

## Project Outputs

The analysis generates two visualization files:

1. `trends_patterns_anomalies.png` – Displays customer trends, behavioural patterns, and unusual records.
2. `telco_eda_dashboard.png` – Presents a complete EDA dashboard containing six visualizations.

## Project Structure

```text
Task2_EDA/
│
├── README.md
├── requirements.txt
├── eda_analysis.py
│
├── WA_Fn-UseC_-Telco-Customer-Churn.csv
│
├── telco_eda_dashboard.png
└── trends_patterns_anomalies.png
```

*Note: The Python script and dataset filenames should match the actual filenames in your repository.*

## How to Run the Project

1. Clone or download this repository.
2. Make sure Python is installed.
3. Install the required libraries:

```bash
pip install pandas numpy matplotlib seaborn scipy
```

4. Place the dataset CSV file in the same directory as the Python script.
5. Run the Python program:

```bash
python task2_eda.py
```

6. View the generated visualizations in the project folder.

## Conclusion

Exploratory Data Analysis was successfully performed on the Telco Customer Churn dataset. The analysis explored customer behaviour, identified trends and patterns, detected unusual observations, and investigated statistical relationships associated with customer churn.

Potential data-quality issues were also identified, providing useful insights for further data preprocessing and predictive modelling.

This project demonstrates the practical application of Python libraries, statistical techniques, and data visualization methods in real-world data analysis.

---

**Internship:** CodeAlpha – Data Analytics Internship  
**Task:** Task 2 – Exploratory Data Analysis (EDA)  
**Domain:** Data Analytics  
**Language:** Python