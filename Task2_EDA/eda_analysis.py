
# ================================================================
# TASK 2: EXPLORATORY DATA ANALYSIS (EDA)
# Dataset: Telco Customer Churn
# ================================================================

import warnings
warnings.filterwarnings("ignore")

from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats


# ================================================================
# 0. LOAD DATASET
# ================================================================

BASE_DIR = Path(__file__).resolve().parent

FILE_PATH = BASE_DIR / "WA_Fn-UseC_-Telco-Customer-Churn.csv"

df = pd.read_csv(FILE_PATH)

print("=" * 75)
print("TASK 2: EXPLORATORY DATA ANALYSIS")
print("=" * 75)

print("\nDataset loaded successfully!")
print("Dataset shape:", df.shape)


# ================================================================
# REQUIREMENT 1: ASK MEANINGFUL QUESTIONS
# ================================================================

print("\n" + "=" * 75)
print("1. MEANINGFUL QUESTIONS BEFORE ANALYSIS")
print("=" * 75)

questions = [
    "What is the overall customer churn rate?",
    "Which contract types experience the highest churn?",
    "Which internet services have the highest customer churn?",
    "Do churned customers pay higher monthly charges?",
    "How does customer tenure influence churn?",
    "Which payment methods are associated with higher churn?",
    "Are there unusual values, missing values or duplicate records?",
]

for i, question in enumerate(questions, 1):
    print(f"Q{i}. {question}")


# ================================================================
# REQUIREMENT 2: EXPLORE DATA STRUCTURE
# ================================================================

print("\n" + "=" * 75)
print("2. DATA STRUCTURE, VARIABLES AND DATA TYPES")
print("=" * 75)

print("\nDataset dimensions:")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

print("\nColumn names:")
print(df.columns.tolist())

print("\nDetailed information:")
df.info()

print("\nFirst five records:")
print(df.head())

print("\nStatistical summary:")
print(df.describe(include="all").T)

# Identify original categorical and numerical columns

categorical_cols = df.select_dtypes(
    include=["object", "category"]
).columns.tolist()

numerical_cols = df.select_dtypes(
    include=np.number
).columns.tolist()

print("\nCategorical columns:")
print(categorical_cols)

print("\nNumerical columns:")
print(numerical_cols)

# Display unique values

print("\nUnique values in each column:")

for col in df.columns:
    print(f"{col}: {df[col].nunique()} unique values")


# ================================================================
# DATA CLEANING FOR EDA
# ================================================================

df_clean = df.copy()

# Remove unnecessary whitespace from text columns

for col in categorical_cols:
    df_clean[col] = df_clean[col].apply(
        lambda x: x.strip() if isinstance(x, str) else x
    )

# Convert TotalCharges into numerical format

df_clean["TotalCharges"] = pd.to_numeric(
    df_clean["TotalCharges"],
    errors="coerce"
)

print("\nTotalCharges data type after conversion:")
print(df_clean["TotalCharges"].dtype)

print(
    "Missing TotalCharges values:",
    df_clean["TotalCharges"].isnull().sum()
)


# ================================================================
# REQUIREMENT 3: IDENTIFY TRENDS, PATTERNS AND ANOMALIES
# ================================================================

print("\n" + "=" * 75)
print("3. TRENDS, PATTERNS AND ANOMALIES")
print("=" * 75)


# ------------------------------------------------
# 3A. TRENDS
# ------------------------------------------------

print("\n3A. CUSTOMER TRENDS")

# Overall churn rate

churn_distribution = df_clean["Churn"].value_counts()

churn_percentage = (
    df_clean["Churn"].value_counts(normalize=True) * 100
)

print("\nOverall customer churn distribution:")

for category in churn_distribution.index:
    print(
        f"{category}: {churn_distribution[category]} "
        f"({churn_percentage[category]:.2f}%)"
    )

# Group customers according to tenure

df_clean["Tenure_Group"] = pd.cut(
    df_clean["tenure"],
    bins=[-1, 12, 24, 48, 72],
    labels=[
        "0-12 Months",
        "13-24 Months",
        "25-48 Months",
        "49-72 Months"
    ]
)

# Churn rate across tenure groups

tenure_trend = (
    df_clean.groupby(
        "Tenure_Group",
        observed=False
    )["Churn"]
    .apply(lambda x: (x == "Yes").mean() * 100)
)

print("\nChurn rate across customer tenure:")

for group, rate in tenure_trend.items():
    print(f"{group}: {rate:.2f}%")

# Average monthly charges across tenure groups

spend_trend = df_clean.groupby(
    "Tenure_Group",
    observed=False
)["MonthlyCharges"].mean()

print("\nAverage monthly charges across tenure:")

for group, amount in spend_trend.items():
    print(f"{group}: ${amount:.2f}")


# ------------------------------------------------
# 3B. PATTERNS
# ------------------------------------------------

print("\n3B. CUSTOMER BEHAVIOURAL PATTERNS")


def calculate_churn_rate(column):

    result = pd.crosstab(
        df_clean[column],
        df_clean["Churn"],
        normalize="index"
    ) * 100

    return result.reindex(
        columns=["No", "Yes"],
        fill_value=0
    )


# Contract type

contract_churn = calculate_churn_rate("Contract")

print("\nChurn rate by contract type:")
print(contract_churn)

# Internet service

internet_churn = calculate_churn_rate("InternetService")

print("\nChurn rate by internet service:")
print(internet_churn)

# Payment method

payment_churn = calculate_churn_rate("PaymentMethod")

print("\nChurn rate by payment method:")
print(payment_churn)


# Identify highest churn categories

highest_contract = contract_churn["Yes"].idxmax()
highest_internet = internet_churn["Yes"].idxmax()
highest_payment = payment_churn["Yes"].idxmax()

print("\nImportant behavioural findings:")

print(
    f"Highest contract churn: {highest_contract} "
    f"({contract_churn.loc[highest_contract, 'Yes']:.2f}%)"
)

print(
    f"Highest internet service churn: {highest_internet} "
    f"({internet_churn.loc[highest_internet, 'Yes']:.2f}%)"
)

print(
    f"Highest payment method churn: {highest_payment} "
    f"({payment_churn.loc[highest_payment, 'Yes']:.2f}%)"
)


# ------------------------------------------------
# 3C. ANOMALY DETECTION
# ------------------------------------------------

print("\n3C. ANOMALY DETECTION")

outlier_columns = [
    "tenure",
    "MonthlyCharges",
    "TotalCharges"
]

for col in outlier_columns:

    values = df_clean[col].dropna()

    # Interquartile Range method

    Q1 = values.quantile(0.25)
    Q3 = values.quantile(0.75)

    IQR = Q3 - Q1

    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR

    iqr_outliers = values[
        (values < lower_bound) |
        (values > upper_bound)
    ]

    # Z-score method

    if values.std() > 0:

        z_scores = np.abs(stats.zscore(values))

        z_outliers = (z_scores > 3).sum()

    else:
        z_outliers = 0

    print(f"\nColumn: {col}")
    print("IQR outliers:", len(iqr_outliers))
    print("Z-score outliers:", z_outliers)


# Investigate unusual customer records

loyal_high_bill_churn = df_clean[
    (df_clean["Churn"] == "Yes") &
    (df_clean["tenure"] >= 60) &
    (df_clean["MonthlyCharges"] > 100)
]

print("\nLong-term, high-billing customers who churned:")
print("Number of records:", len(loyal_high_bill_churn))

print(
    loyal_high_bill_churn[
        ["customerID", "tenure", "MonthlyCharges", "Churn"]
    ].head(10)
)

print(
    "\nNote: These records are unusual customer segments "
    "for investigation, not necessarily incorrect data."
)


# ================================================================
# REQUIREMENT 4: HYPOTHESIS TESTING AND VALIDATION
# ================================================================

print("\n" + "=" * 75)
print("4. HYPOTHESIS TESTING AND STATISTICAL VALIDATION")
print("=" * 75)


# ------------------------------------------------
# HYPOTHESIS 1: WELCH'S INDEPENDENT T-TEST
# Monthly Charges vs Customer Churn
# ------------------------------------------------

print("\nHYPOTHESIS 1: WELCH'S T-TEST")

churned_monthly = df_clean.loc[
    df_clean["Churn"] == "Yes",
    "MonthlyCharges"
].dropna()

retained_monthly = df_clean.loc[
    df_clean["Churn"] == "No",
    "MonthlyCharges"
].dropna()

# Null hypothesis: Both groups have equal mean monthly charges.
# Alternative hypothesis: Their mean monthly charges differ.

t_stat, p_value_t = stats.ttest_ind(
    churned_monthly,
    retained_monthly,
    equal_var=False
)

print("\nChurned customer mean:",
      f"${churned_monthly.mean():.2f}")

print("Retained customer mean:",
      f"${retained_monthly.mean():.2f}")

print("Churned customer sample size:", len(churned_monthly))
print("Retained customer sample size:", len(retained_monthly))

print("T-statistic:", round(t_stat, 4))
print("P-value:", f"{p_value_t:.6g}")

print("\nHypotheses:")
print("H0: Mean monthly charges are equal.")
print("H1: Mean monthly charges are different.")

if p_value_t < 0.05:

    print(
        "Decision: Reject H0. There is a statistically "
        "significant difference in mean monthly charges."
    )

else:

    print(
        "Decision: Fail to reject H0. There is insufficient "
        "evidence of a difference in mean monthly charges."
    )

print(
    "\nAssumption notes: Welch's t-test assumes independent "
    "observations and approximately normal sampling "
    "distributions. It does not require equal variances."
)

print(
    "The large sample sizes support using the test, "
    "but independence must be justified by the data collection."
)


# Additional non-parametric test

print("\nADDITIONAL TEST: MANN-WHITNEY U TEST")

u_stat, p_value_mw = stats.mannwhitneyu(
    churned_monthly,
    retained_monthly,
    alternative="two-sided"
)

print("U-statistic:", round(u_stat, 2))
print("P-value:", f"{p_value_mw:.6g}")

if p_value_mw < 0.05:
    print("Result: Significant difference in the distributions.")
else:
    print("Result: No statistically significant difference detected.")


# ------------------------------------------------
# HYPOTHESIS 2: CHI-SQUARE TEST
# Contract Type vs Customer Churn
# ------------------------------------------------

print("\nHYPOTHESIS 2: CHI-SQUARE TEST OF INDEPENDENCE")

contingency_table = pd.crosstab(
    df_clean["Contract"],
    df_clean["Churn"]
)

chi2, p_value_chi, dof, expected = stats.chi2_contingency(
    contingency_table
)

print("\nContingency table:")
print(contingency_table)

print("\nChi-square statistic:", round(chi2, 4))
print("Degrees of freedom:", dof)
print("P-value:", f"{p_value_chi:.6g}")

print(
    "Minimum expected frequency:",
    round(expected.min(), 2)
)

print("\nHypotheses:")
print("H0: Contract type and churn are independent.")
print("H1: Contract type and churn are associated.")

if expected.min() >= 5:

    print("Assumption check: Expected frequencies are at least 5.")

else:

    print(
        "Assumption warning: Some expected frequencies are below 5."
    )

if p_value_chi < 0.05:

    print(
        "Decision: Reject H0. There is a statistically "
        "significant association between contract type and churn."
    )

else:

    print(
        "Decision: Fail to reject H0. There is insufficient "
        "evidence of an association."
    )

# Calculate Cramer's V as an effect-size measure

n = contingency_table.to_numpy().sum()

minimum_dimension = min(contingency_table.shape) - 1

if minimum_dimension > 0 and n > 0:

    cramers_v = np.sqrt(
        chi2 / (n * minimum_dimension)
    )

    print("Cramer's V effect size:", round(cramers_v, 4))


# ================================================================
# REQUIREMENT 5: DETECT DATA ISSUES AND PROBLEMS
# ================================================================

print("\n" + "=" * 75)
print("5. DATA QUALITY ISSUES AND PREPROCESSING REQUIREMENTS")
print("=" * 75)


# Issue 1: Missing values

print("\nISSUE 1: MISSING VALUES")

missing_values = df.isnull().sum()

print(missing_values)

print("Total missing values:", missing_values.sum())

# Check whitespace-only TotalCharges before conversion

blank_total_charges = (
    df["TotalCharges"]
    .astype(str)
    .str.strip()
    .eq("")
)

print(
    "Whitespace-only TotalCharges records:",
    blank_total_charges.sum()
)

# Issue 2: Duplicate records

print("\nISSUE 2: DUPLICATE RECORDS")

print("Duplicate rows:", df.duplicated().sum())

print(
    "Duplicate customer IDs:",
    df["customerID"].duplicated().sum()
)

# Issue 3: Class imbalance

print("\nISSUE 3: TARGET CLASS DISTRIBUTION")

print(churn_percentage)

if churn_percentage.min() < 40:

    print(
        "Observation: The target classes are imbalanced. "
        "Consider class weights or resampling during modelling."
    )

else:

    print("Observation: The target classes are relatively balanced.")

# Issue 4: Unique values and categorical consistency

print("\nISSUE 4: CATEGORICAL VARIABLE INSPECTION")

for col in categorical_cols:

    print(f"\n{col}:")
    print(df_clean[col].value_counts(dropna=False))

# Issue 5: High-cardinality identifier

print("\nISSUE 5: IDENTIFIER COLUMN")

print(
    "Unique customer IDs:",
    df_clean["customerID"].nunique()
)

print(
    "Recommendation: customerID should generally be "
    "excluded from predictive modelling."
)

# Issue 6: Redundant service categories

print("\nISSUE 6: REDUNDANT CATEGORICAL VALUES")

if "MultipleLines" in df_clean.columns:

    print(
        "MultipleLines categories:",
        df_clean["MultipleLines"].unique()
    )

    print(
        "No phone service may overlap conceptually "
        "with PhoneService = No."
    )

internet_columns = [
    "OnlineSecurity",
    "OnlineBackup",
    "DeviceProtection",
    "TechSupport",
    "StreamingTV",
    "StreamingMovies"
]

for col in internet_columns:

    if col in df_clean.columns:

        print(
            f"{col}:",
            df_clean[col].value_counts().to_dict()
        )

print(
    "\nThese service columns contain 'No internet service' "
    "categories that should be considered during preprocessing."
)

# Issue 7: Numerical range validation

print("\nISSUE 7: NUMERICAL RANGE VALIDATION")

print(
    "Invalid tenure records:",
    (
        (df_clean["tenure"] < 0) |
        (df_clean["tenure"] > 72)
    ).sum()
)

print(
    "Negative MonthlyCharges:",
    (df_clean["MonthlyCharges"] < 0).sum()
)

print(
    "Negative TotalCharges:",
    (df_clean["TotalCharges"] < 0).sum()
)


# ================================================================
# GENERATE VISUALIZATIONS
# ================================================================

print("\n" + "=" * 75)
print("6. GENERATING EDA VISUALIZATIONS")
print("=" * 75)

sns.set_theme(style="whitegrid")

# ------------------------------------------------
# FIGURE 1: TRENDS, PATTERNS AND ANOMALIES
# ------------------------------------------------

fig1, axes1 = plt.subplots(
    1, 3,
    figsize=(19, 6)
)

fig1.suptitle(
    "Telco Customer Churn: Trends, Patterns and Anomalies",
    fontsize=16,
    fontweight="bold"
)

# Plot 1: Tenure trend

sns.lineplot(
    x=tenure_trend.index.astype(str),
    y=tenure_trend.values,
    marker="o",
    linewidth=2.5,
    ax=axes1[0]
)

axes1[0].set_title("Churn Rate Across Customer Tenure")
axes1[0].set_xlabel("Tenure Group")
axes1[0].set_ylabel("Churn Rate (%)")
axes1[0].tick_params(axis="x", rotation=20)

# Plot 2: Payment method churn

payment_sorted = payment_churn["Yes"].sort_values()

sns.barplot(
    x=payment_sorted.values,
    y=payment_sorted.index,
    ax=axes1[1]
)

axes1[1].set_title("Churn Rate by Payment Method")
axes1[1].set_xlabel("Churn Rate (%)")
axes1[1].set_ylabel("Payment Method")

# Plot 3: Tenure vs TotalCharges

sns.scatterplot(
    data=df_clean,
    x="tenure",
    y="TotalCharges",
    hue="Churn",
    alpha=0.5,
    ax=axes1[2]
)

axes1[2].scatter(
    loyal_high_bill_churn["tenure"],
    loyal_high_bill_churn["TotalCharges"],
    color="black",
    marker="X",
    s=65,
    label="Long-term High-bill Churn"
)

axes1[2].set_title("Tenure vs Total Charges")
axes1[2].set_xlabel("Tenure (Months)")
axes1[2].set_ylabel("Total Charges ($)")
axes1[2].legend(fontsize=8)

plt.tight_layout(rect=[0, 0, 1, 0.93])

fig1.savefig(
    BASE_DIR / "trends_patterns_anomalies.png",
    dpi=300,
    bbox_inches="tight"
)


# ------------------------------------------------
# FIGURE 2: COMPLETE EDA DASHBOARD
# ------------------------------------------------

fig2, axes2 = plt.subplots(
    2, 3,
    figsize=(19, 11)
)

fig2.suptitle(
    "Telco Customer Churn - Complete EDA Dashboard",
    fontsize=17,
    fontweight="bold"
)

# Plot 1: Overall churn distribution

sns.countplot(
    data=df_clean,
    x="Churn",
    hue="Churn",
    ax=axes2[0, 0],
    palette="Set2",
    legend=False
)

axes2[0, 0].set_title("Q1: Overall Customer Churn")
axes2[0, 0].set_xlabel("Churn")
axes2[0, 0].set_ylabel("Customer Count")

# Plot 2: Contract churn rates

sns.barplot(
    x=contract_churn.index,
    y=contract_churn["Yes"].values,
    ax=axes2[0, 1]
)

axes2[0, 1].set_title("Q2: Churn Rate by Contract")
axes2[0, 1].set_xlabel("Contract Type")
axes2[0, 1].set_ylabel("Churn Rate (%)")
axes2[0, 1].tick_params(axis="x", rotation=15)

# Plot 3: Internet service churn rates

sns.barplot(
    x=internet_churn.index,
    y=internet_churn["Yes"].values,
    ax=axes2[0, 2]
)

axes2[0, 2].set_title("Q3: Churn Rate by Internet Service")
axes2[0, 2].set_xlabel("Internet Service")
axes2[0, 2].set_ylabel("Churn Rate (%)")

# Plot 4: Monthly charges distribution

sns.histplot(
    data=df_clean,
    x="MonthlyCharges",
    hue="Churn",
    kde=True,
    stat="density",
    common_norm=False,
    element="step",
    ax=axes2[1, 0]
)

axes2[1, 0].set_title("Q4: Monthly Charges Distribution")
axes2[1, 0].set_xlabel("Monthly Charges ($)")
axes2[1, 0].set_ylabel("Density")

# Plot 5: Customer tenure vs churn

sns.boxplot(
    data=df_clean,
    x="Churn",
    y="tenure",
    hue="Churn",
    ax=axes2[1, 1],
    palette="Set2",
    legend=False
)

axes2[1, 1].set_title("Q5: Customer Tenure vs Churn")
axes2[1, 1].set_xlabel("Churn")
axes2[1, 1].set_ylabel("Tenure (Months)")

# Plot 6: Numerical correlation heatmap

correlation_columns = [
    "SeniorCitizen",
    "tenure",
    "MonthlyCharges",
    "TotalCharges"
]

correlation_matrix = df_clean[
    correlation_columns
].corr()

sns.heatmap(
    correlation_matrix,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    ax=axes2[1, 2]
)

axes2[1, 2].set_title("Q6: Numerical Correlation Matrix")

plt.tight_layout(rect=[0, 0, 1, 0.95])

fig2.savefig(
    BASE_DIR / "telco_eda_dashboard.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close("all")


# ================================================================
# FINAL SUMMARY
# ================================================================

print("\n" + "=" * 75)
print("7. FINAL EDA FINDINGS AND CONCLUSION")
print("=" * 75)

print("\nKEY FINDINGS:")

print(
    f"1. Overall churn rate: "
    f"{churn_percentage.get('Yes', 0):.2f}%"
)

print(
    f"2. Highest churn contract type: {highest_contract}"
)

print(
    f"3. Highest churn internet service: {highest_internet}"
)

print(
    f"4. Highest churn payment method: {highest_payment}"
)

print(
    f"5. Average monthly charges of churned customers: "
    f"${churned_monthly.mean():.2f}"
)

print(
    f"6. Average monthly charges of retained customers: "
    f"${retained_monthly.mean():.2f}"
)

print(
    f"7. Total missing values in original dataset: "
    f"{df.isnull().sum().sum()}"
)

print(
    f"8. Duplicate records: {df.duplicated().sum()}"
)

print(
    f"9. Customers with long tenure, high monthly charges "
    f"and churn: {len(loyal_high_bill_churn)}"
)

print("\nCONCLUSION:")

print(
    "Exploratory Data Analysis was performed to understand "
    "customer behaviour, data structure, trends, patterns "
    "and anomalies in the Telco Customer Churn dataset."
)

print(
    "Statistical hypothesis tests were conducted to examine "
    "the relationship between monthly charges, contract type "
    "and customer churn."
)

print(
    "Potential data-quality issues such as missing values, "
    "duplicate records, class imbalance, unusual values "
    "and redundant categorical variables were identified."
)

print(
    "The findings can guide further data preprocessing "
    "and predictive modelling."
)

print("\nVISUALIZATION FILES SAVED:")

print(BASE_DIR / "trends_patterns_anomalies.png")
print(BASE_DIR / "telco_eda_dashboard.png")

print("\n" + "=" * 75)
print("TASK 2: EDA COMPLETED SUCCESSFULLY!")
print("=" * 75)
