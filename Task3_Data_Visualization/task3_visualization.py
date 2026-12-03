
# ================================================================
# TASK 3: DATA VISUALIZATION & BUSINESS STORYTELLING
# Dataset: Sample - Superstore.csv
# Tools: Python, Pandas, NumPy, Matplotlib, Seaborn
#
# Objectives:
# 1. Transform raw data into meaningful visualizations.
# 2. Create professional charts and dashboards.
# 3. Discover accurate business insights.
# 4. Support decision-making through data storytelling.
# 5. Build a portfolio of visualization outputs.
# ================================================================

import os
import warnings
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import seaborn as sns

warnings.filterwarnings("ignore", category=FutureWarning)

# ================================================================
# 1. CONFIGURATION
# ================================================================

FILE_PATH = "Sample - Superstore.csv"
OUTPUT_DIR = "Task3_Output"

os.makedirs(OUTPUT_DIR, exist_ok=True)

sns.set_theme(
    style="whitegrid",
    palette="deep",
    context="notebook"
)

plt.rcParams["figure.dpi"] = 120
plt.rcParams["savefig.dpi"] = 300
plt.rcParams["font.family"] = "DejaVu Sans"

# ================================================================
# 2. LOAD AND VALIDATE DATASET
# ================================================================

print("\n" + "=" * 70)
print("TASK 3: DATA VISUALIZATION & BUSINESS STORYTELLING")
print("=" * 70)

if not os.path.exists(FILE_PATH):
    raise FileNotFoundError(
        f"Dataset not found: {FILE_PATH}\n"
        "Place Sample - Superstore.csv in the same folder "
        "as this Python script."
    )

df = pd.read_csv(
    FILE_PATH,
    encoding="windows-1252"
)

# Clean column names
df.columns = df.columns.str.strip()

required_columns = [
    "Order ID",
    "Order Date",
    "Sales",
    "Profit",
    "Discount",
    "Category",
    "Sub-Category",
    "Region",
    "Segment",
    "Ship Mode",
    "State"
]

missing_columns = [
    col for col in required_columns
    if col not in df.columns
]

if missing_columns:
    raise ValueError(
        f"Missing required columns: {missing_columns}"
    )

# Convert numerical columns
numeric_columns = ["Sales", "Profit", "Discount"]

for col in numeric_columns:
    df[col] = pd.to_numeric(
        df[col],
        errors="coerce"
    )

# Convert date column
df["Order Date"] = pd.to_datetime(
    df["Order Date"],
    errors="coerce"
)

# Remove records missing essential information
df = df.dropna(
    subset=[
        "Order ID",
        "Order Date",
        "Sales",
        "Profit",
        "Discount"
    ]
).copy()

if df.empty:
    raise ValueError(
        "No valid records remain after data cleaning."
    )

# ================================================================
# 3. DATA PREPROCESSING AND FEATURE ENGINEERING
# ================================================================

df["Year"] = df["Order Date"].dt.year

df["Month"] = df["Order Date"].dt.month

df["YearMonth"] = (
    df["Order Date"]
    .dt.to_period("M")
    .dt.to_timestamp()
)

df["Quarter"] = (
    "Q" + df["Order Date"].dt.quarter.astype(str)
)

# Profit margin at row level
df["Profit Margin (%)"] = np.where(
    df["Sales"] != 0,
    (df["Profit"] / df["Sales"]) * 100,
    np.nan
)

# Discount percentage for presentation
df["Discount (%)"] = df["Discount"] * 100

# Validate discount data
if (df["Discount"] < 0).any():
    print("Warning: Negative discount values detected.")

print("\nDATASET INFORMATION")
print("-" * 70)

print(f"Total records: {len(df):,}")
print(f"Total columns: {len(df.columns)}")
print(
    f"Date range: {df['Order Date'].min().date()} "
    f"to {df['Order Date'].max().date()}"
)

print("\nMissing values in required columns:")
print(df[required_columns].isnull().sum())

# ================================================================
# 4. EXECUTIVE KPI CALCULATIONS
# ================================================================

total_sales = df["Sales"].sum()

total_profit = df["Profit"].sum()

total_orders = df["Order ID"].nunique()

total_customers = (
    df["Customer ID"].nunique()
    if "Customer ID" in df.columns
    else np.nan
)

overall_margin = (
    (total_profit / total_sales) * 100
    if total_sales != 0
    else np.nan
)

average_order_value = (
    total_sales / total_orders
    if total_orders > 0
    else np.nan
)

print("\nEXECUTIVE PERFORMANCE SUMMARY")
print("-" * 70)

print(f"Total Sales:          ${total_sales:,.2f}")
print(f"Total Profit:         ${total_profit:,.2f}")
print(f"Overall Profit Margin:{overall_margin:,.2f}%")
print(f"Unique Orders:        {total_orders:,}")
print(f"Average Order Value:  ${average_order_value:,.2f}")

if not pd.isna(total_customers):
    print(f"Unique Customers:     {total_customers:,}")

# ================================================================
# 5. BUSINESS PERFORMANCE ANALYSIS
# ================================================================

# Monthly sales and profit
monthly = (
    df.groupby("YearMonth")
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum")
    )
    .reset_index()
)

monthly["Profit Margin (%)"] = np.where(
    monthly["Sales"] != 0,
    monthly["Profit"] / monthly["Sales"] * 100,
    np.nan
)

# Quarterly performance
quarterly = (
    df.groupby(["Year", "Quarter"])
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum")
    )
    .reset_index()
)

# Category performance
category_summary = (
    df.groupby("Category")
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum"),
        Orders=("Order ID", "nunique")
    )
    .reset_index()
)

category_summary["Profit Margin (%)"] = np.where(
    category_summary["Sales"] != 0,
    category_summary["Profit"]
    / category_summary["Sales"] * 100,
    np.nan
)

# Sub-category profitability
subcategory_summary = (
    df.groupby("Sub-Category")
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum")
    )
    .sort_values("Profit")
)

# Customer segment performance
segment_summary = (
    df.groupby("Segment")
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum"),
        Orders=("Order ID", "nunique")
    )
    .reset_index()
)

segment_summary["Sales Share (%)"] = (
    segment_summary["Sales"] / total_sales * 100
)

segment_summary["Profit Margin (%)"] = np.where(
    segment_summary["Sales"] != 0,
    segment_summary["Profit"]
    / segment_summary["Sales"] * 100,
    np.nan
)

# Shipping mode performance
shipping_summary = (
    df.groupby("Ship Mode")
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum"),
        Orders=("Order ID", "nunique")
    )
    .reset_index()
)

shipping_summary["Profit Margin (%)"] = np.where(
    shipping_summary["Sales"] != 0,
    shipping_summary["Profit"]
    / shipping_summary["Sales"] * 100,
    np.nan
)

# State performance
state_summary = (
    df.groupby("State")
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum")
    )
)

top_states = (
    state_summary
    .nlargest(10, "Profit")
    .sort_values("Profit")
)

# Regional and category profit matrix
region_category = df.pivot_table(
    index="Region",
    columns="Category",
    values="Profit",
    aggfunc="sum",
    fill_value=0
)

# Discount analysis
discount_summary = (
    df.groupby("Discount")
    .agg(
        Average_Profit=("Profit", "mean"),
        Total_Profit=("Profit", "sum"),
        Record_Count=("Profit", "size")
    )
    .reset_index()
)

# Discount analysis by category
discount_category = (
    df.groupby(["Category", "Discount"])
    .agg(
        Average_Profit=("Profit", "mean"),
        Total_Profit=("Profit", "sum"),
        Records=("Profit", "size")
    )
    .reset_index()
)

# Furniture discount analysis
furniture_discount = discount_category[
    discount_category["Category"] == "Furniture"
].copy()

# ================================================================
# 6. AUTOMATIC BUSINESS INSIGHTS
# ================================================================

loss_makers = subcategory_summary[
    subcategory_summary["Profit"] < 0
]

best_category = category_summary.loc[
    category_summary["Profit"].idxmax()
]

worst_category = category_summary.loc[
    category_summary["Profit"].idxmin()
]

best_segment = segment_summary.loc[
    segment_summary["Sales"].idxmax()
]

best_shipping = shipping_summary.loc[
    shipping_summary["Profit Margin (%)"].idxmax()
]

best_state = state_summary["Profit"].idxmax()

# Average profit by discount level
low_discount = df[df["Discount"] <= 0.20]

high_discount = df[df["Discount"] > 0.20]

low_discount_profit = (
    low_discount["Profit"].mean()
    if not low_discount.empty
    else np.nan
)

high_discount_profit = (
    high_discount["Profit"].mean()
    if not high_discount.empty
    else np.nan
)

consumer_share = (
    segment_summary.loc[
        segment_summary["Segment"] == "Consumer",
        "Sales Share (%)"
    ].iloc[0]
    if "Consumer" in segment_summary["Segment"].values
    else np.nan
)

# Quarterly sales comparison
quarter_monthly = df.groupby(
    ["Year", "Quarter"]
)["Sales"].sum()

print("\nKEY BUSINESS INSIGHTS")
print("-" * 70)

print(
    f"Most profitable category: "
    f"{best_category['Category']} "
    f"(${best_category['Profit']:,.2f})"
)

print(
    f"Lowest-profit category: "
    f"{worst_category['Category']} "
    f"(${worst_category['Profit']:,.2f})"
)

print(
    f"Highest-revenue customer segment: "
    f"{best_segment['Segment']} "
    f"({best_segment['Sales Share (%)']:.2f}% of sales)"
)

print(
    f"Highest-margin shipping mode: "
    f"{best_shipping['Ship Mode']} "
    f"({best_shipping['Profit Margin (%)']:.2f}%)"
)

print(
    f"Most profitable state: "
    f"{best_state}"
)

print("\nSub-categories with negative total profit:")

if loss_makers.empty:
    print("No sub-categories have negative total profit.")
else:
    for name, row in loss_makers.iterrows():
        print(f"{name}: ${row['Profit']:,.2f}")

print("\nDiscount comparison:")

if not np.isnan(low_discount_profit):
    print(
        f"Average profit at discounts <=20%: "
        f"${low_discount_profit:,.2f}"
    )

if not np.isnan(high_discount_profit):
    print(
        f"Average profit at discounts >20%: "
        f"${high_discount_profit:,.2f}"
    )

# ================================================================
# 7. VISUAL 1: EXECUTIVE DASHBOARD
# ================================================================

fig = plt.figure(
    figsize=(22, 15),
    facecolor="#f5f7fa"
)

gs = gridspec.GridSpec(
    3,
    3,
    figure=fig,
    height_ratios=[0.55, 1.25, 1.25],
    hspace=0.42,
    wspace=0.30
)

# Executive KPI banner
ax_kpi = fig.add_subplot(gs[0, :])

ax_kpi.axis("off")

ax_kpi.text(
    0.0,
    0.90,
    "SUPERSTORE RETAIL PERFORMANCE DASHBOARD",
    fontsize=22,
    fontweight="bold",
    color="#1b263b"
)

ax_kpi.text(
    0.0,
    0.63,
    "Executive Overview | Sales | Profitability | Customer Performance",
    fontsize=12,
    color="#52616b"
)

kpis = [
    ("TOTAL SALES", f"${total_sales:,.0f}", "#1d3557"),
    ("TOTAL PROFIT", f"${total_profit:,.0f}", "#2a9d8f"),
    ("PROFIT MARGIN", f"{overall_margin:.2f}%", "#e76f51"),
    ("UNIQUE ORDERS", f"{total_orders:,}", "#457b9d")
]

for i, (label, value, color) in enumerate(kpis):

    x = i * 0.25

    ax_kpi.text(
        x,
        0.30,
        label,
        fontsize=10,
        fontweight="bold",
        color="#6c757d"
    )

    ax_kpi.text(
        x,
        0.02,
        value,
        fontsize=19,
        fontweight="bold",
        color=color
    )

# ------------------------------------------------
# CHART 1: Monthly Sales vs Profit
# ------------------------------------------------

ax1 = fig.add_subplot(gs[1, :2])

ax1.plot(
    monthly["YearMonth"],
    monthly["Sales"],
    label="Sales",
    color="#1d3557",
    linewidth=2.5
)

ax1.plot(
    monthly["YearMonth"],
    monthly["Profit"],
    label="Profit",
    color="#2a9d8f",
    linewidth=2.5
)

ax1.set_title(
    "1. Monthly Sales and Profit Trends",
    fontsize=13,
    fontweight="bold",
    loc="left"
)

ax1.set_ylabel("Amount ($)")

ax1.set_xlabel("Month")

ax1.legend()

ax1.tick_params(axis="x", rotation=30)

# ------------------------------------------------
# CHART 2: Category Sales and Profit
# ------------------------------------------------

ax2 = fig.add_subplot(gs[1, 2])

category_plot = category_summary.melt(
    id_vars="Category",
    value_vars=["Sales", "Profit"],
    var_name="Metric",
    value_name="Amount"
)

sns.barplot(
    data=category_plot,
    x="Category",
    y="Amount",
    hue="Metric",
    ax=ax2,
    palette=["#1d3557", "#2a9d8f"]
)

ax2.set_title(
    "2. Sales vs Profit by Category",
    fontsize=12,
    fontweight="bold",
    loc="left"
)

ax2.set_xlabel("")

ax2.set_ylabel("Amount ($)")

ax2.tick_params(axis="x", rotation=20)

# ------------------------------------------------
# CHART 3: Sub-category Profitability
# ------------------------------------------------

ax3 = fig.add_subplot(gs[2, 0])

colors = [
    "#d62828" if value < 0 else "#2a9d8f"
    for value in subcategory_summary["Profit"]
]

ax3.barh(
    subcategory_summary.index,
    subcategory_summary["Profit"],
    color=colors
)

ax3.axvline(0, color="black", linewidth=0.9)

ax3.set_title(
    "3. Sub-category Profitability",
    fontsize=12,
    fontweight="bold",
    loc="left"
)

ax3.set_xlabel("Total Profit ($)")

ax3.tick_params(axis="y", labelsize=8)

# ------------------------------------------------
# CHART 4: Discount vs Average Profit
# ------------------------------------------------

ax4 = fig.add_subplot(gs[2, 1])

sns.lineplot(
    data=discount_summary,
    x="Discount",
    y="Average_Profit",
    marker="o",
    linewidth=2.5,
    color="#e76f51",
    ax=ax4
)

ax4.axhline(
    0,
    color="black",
    linestyle="--",
    linewidth=1
)

ax4.axvline(
    0.20,
    color="#d62828",
    linestyle=":",
    linewidth=1.5,
    label="20% discount"
)

ax4.set_title(
    "4. Discount vs Average Profit",
    fontsize=12,
    fontweight="bold",
    loc="left"
)

ax4.set_xlabel("Discount Rate")

ax4.set_ylabel("Average Profit ($)")

ax4.legend()

# ------------------------------------------------
# CHART 5: Regional × Category Profit Heatmap
# ------------------------------------------------

ax5 = fig.add_subplot(gs[2, 2])

sns.heatmap(
    region_category,
    annot=True,
    fmt=",.0f",
    cmap="RdYlGn",
    center=0,
    linewidths=0.5,
    ax=ax5,
    cbar=False
)

ax5.set_title(
    "5. Regional × Category Profit",
    fontsize=12,
    fontweight="bold",
    loc="left"
)

ax5.set_xlabel("Category")

ax5.set_ylabel("Region")

fig.suptitle(
    "SUPERSTORE EXECUTIVE BUSINESS ANALYSIS",
    fontsize=17,
    fontweight="bold",
    y=0.995
)

fig.savefig(
    os.path.join(
        OUTPUT_DIR,
        "superstore_executive_dashboard.png"
    ),
    dpi=300,
    bbox_inches="tight"
)

plt.close(fig)

# ================================================================
# 8. VISUAL 2: PORTFOLIO DEEP-DIVE DASHBOARD
# ================================================================

fig2, axes = plt.subplots(
    1,
    3,
    figsize=(21, 7)
)

fig2.suptitle(
    "STRATEGIC BUSINESS DECISION SUPPORT ANALYSIS",
    fontsize=17,
    fontweight="bold"
)

# ------------------------------------------------
# CHART A: Customer Segment Performance
# ------------------------------------------------

segment_plot = segment_summary.melt(
    id_vars="Segment",
    value_vars=["Sales", "Profit"],
    var_name="Metric",
    value_name="Amount"
)

sns.barplot(
    data=segment_plot,
    x="Segment",
    y="Amount",
    hue="Metric",
    ax=axes[0],
    palette=["#457b9d", "#2a9d8f"]
)

axes[0].set_title(
    "A. Sales and Profit by Customer Segment",
    fontweight="bold"
)

axes[0].set_xlabel("Customer Segment")

axes[0].set_ylabel("Amount ($)")

# ------------------------------------------------
# CHART B: Shipping Mode Profit Margin
# ------------------------------------------------

sns.barplot(
    data=shipping_summary,
    x="Ship Mode",
    y="Profit Margin (%)",
    hue="Ship Mode",
    legend=False,
    ax=axes[1],
    palette="viridis"
)

axes[1].set_title(
    "B. Weighted Profit Margin by Shipping Mode",
    fontweight="bold"
)

axes[1].set_xlabel("Shipping Mode")

axes[1].set_ylabel("Profit Margin (%)")

axes[1].tick_params(axis="x", rotation=20)

# ------------------------------------------------
# CHART C: Top 10 Profitable States
# ------------------------------------------------

axes[2].barh(
    top_states.index,
    top_states["Profit"],
    color="#1d3557"
)

axes[2].set_title(
    "C. Top 10 States by Total Profit",
    fontweight="bold"
)

axes[2].set_xlabel("Total Profit ($)")

plt.tight_layout(rect=[0, 0, 1, 0.92])

fig2.savefig(
    os.path.join(
        OUTPUT_DIR,
        "superstore_portfolio_deepdive.png"
    ),
    dpi=300,
    bbox_inches="tight"
)

plt.close(fig2)

# ================================================================
# 9. INDIVIDUAL PORTFOLIO VISUALIZATIONS
# ================================================================

def save_chart(fig, filename):
    fig.savefig(
        os.path.join(OUTPUT_DIR, filename),
        dpi=300,
        bbox_inches="tight"
    )
    plt.close(fig)


# ------------------------------------------------
# 9.1 Monthly Sales and Profit
# ------------------------------------------------

fig, ax = plt.subplots(figsize=(13, 6))

ax.plot(
    monthly["YearMonth"],
    monthly["Sales"],
    marker="o",
    label="Sales",
    linewidth=2
)

ax.plot(
    monthly["YearMonth"],
    monthly["Profit"],
    marker="o",
    label="Profit",
    linewidth=2
)

ax.set_title(
    "Monthly Sales and Profit Analysis",
    fontsize=15,
    fontweight="bold"
)

ax.set_xlabel("Month")

ax.set_ylabel("Amount ($)")

ax.legend()

ax.tick_params(axis="x", rotation=35)

save_chart(fig, "monthly_sales_profit.png")

# ------------------------------------------------
# 9.2 Category Performance
# ------------------------------------------------

fig, ax = plt.subplots(figsize=(9, 6))

sns.barplot(
    data=category_summary,
    x="Category",
    y="Sales",
    color="#457b9d",
    label="Sales",
    ax=ax
)

ax.set_title(
    "Total Sales by Product Category",
    fontsize=14,
    fontweight="bold"
)

ax.set_ylabel("Total Sales ($)")

ax.set_xlabel("Category")

save_chart(fig, "category_performance.png")

# ------------------------------------------------
# 9.3 Sub-category Profitability
# ------------------------------------------------

fig, ax = plt.subplots(figsize=(11, 8))

colors = [
    "#d62828" if x < 0 else "#2a9d8f"
    for x in subcategory_summary["Profit"]
]

ax.barh(
    subcategory_summary.index,
    subcategory_summary["Profit"],
    color=colors
)

ax.axvline(0, color="black")

ax.set_title(
    "Profitability by Sub-category",
    fontsize=15,
    fontweight="bold"
)

ax.set_xlabel("Total Profit ($)")

save_chart(fig, "subcategory_profitability.png")

# ------------------------------------------------
# 9.4 Discount Analysis
# ------------------------------------------------

fig, ax = plt.subplots(figsize=(11, 6))

sns.lineplot(
    data=discount_summary,
    x="Discount",
    y="Average_Profit",
    marker="o",
    ax=ax,
    color="#e76f51"
)

ax.axhline(
    0,
    color="black",
    linestyle="--"
)

ax.set_title(
    "Impact of Discount on Average Profit",
    fontsize=15,
    fontweight="bold"
)

ax.set_xlabel("Discount Rate")

ax.set_ylabel("Average Profit ($)")

save_chart(fig, "discount_analysis.png")

# ------------------------------------------------
# 9.5 Regional Profit Heatmap
# ------------------------------------------------

fig, ax = plt.subplots(figsize=(10, 6))

sns.heatmap(
    region_category,
    annot=True,
    fmt=",.0f",
    cmap="RdYlGn",
    center=0,
    linewidths=0.5,
    ax=ax
)

ax.set_title(
    "Regional and Category-wise Profit Analysis",
    fontsize=15,
    fontweight="bold"
)

save_chart(fig, "regional_profit_heatmap.png")

# ------------------------------------------------
# 9.6 Customer Segment Analysis
# ------------------------------------------------

fig, ax = plt.subplots(figsize=(10, 6))

sns.barplot(
    data=segment_summary,
    x="Segment",
    y="Sales",
    color="#457b9d",
    ax=ax
)

ax.set_title(
    "Sales Contribution by Customer Segment",
    fontsize=15,
    fontweight="bold"
)

ax.set_ylabel("Total Sales ($)")

save_chart(fig, "customer_segment_analysis.png")

# ------------------------------------------------
# 9.7 Shipping Mode Analysis
# ------------------------------------------------

fig, ax = plt.subplots(figsize=(10, 6))

sns.barplot(
    data=shipping_summary,
    x="Ship Mode",
    y="Profit Margin (%)",
    hue="Ship Mode",
    legend=False,
    palette="viridis",
    ax=ax
)

ax.set_title(
    "Profit Margin by Shipping Mode",
    fontsize=15,
    fontweight="bold"
)

ax.set_ylabel("Weighted Profit Margin (%)")

ax.set_xlabel("Shipping Mode")

ax.tick_params(axis="x", rotation=20)

save_chart(fig, "shipping_mode_analysis.png")

# ------------------------------------------------
# 9.8 Top 10 Profitable States
# ------------------------------------------------

fig, ax = plt.subplots(figsize=(11, 7))

ax.barh(
    top_states.index,
    top_states["Profit"],
    color="#1d3557"
)

ax.set_title(
    "Top 10 States by Total Profit",
    fontsize=15,
    fontweight="bold"
)

ax.set_xlabel("Total Profit ($)")

save_chart(fig, "top_10_profitable_states.png")

# ================================================================
# 10. CATEGORY-SPECIFIC DISCOUNT VISUALIZATION
# ================================================================

fig, ax = plt.subplots(figsize=(12, 7))

sns.lineplot(
    data=discount_category,
    x="Discount",
    y="Average_Profit",
    hue="Category",
    marker="o",
    linewidth=2,
    ax=ax
)

ax.axhline(
    0,
    color="black",
    linestyle="--"
)

ax.set_title(
    "Discount Impact on Average Profit by Category",
    fontsize=15,
    fontweight="bold"
)

ax.set_xlabel("Discount Rate")

ax.set_ylabel("Average Profit ($)")

save_chart(fig, "category_discount_analysis.png")

# ================================================================
# 11. BUSINESS RECOMMENDATIONS
# ================================================================

recommendations = []

recommendations.append(
    f"1. PROFITABILITY: {best_category['Category']} "
    f"is the highest-profit category with "
    f"${best_category['Profit']:,.2f} profit."
)

recommendations.append(
    f"2. CUSTOMER SEGMENT: {best_segment['Segment']} "
    f"generates the highest revenue, accounting for "
    f"{best_segment['Sales Share (%)']:.2f}% of total sales."
)

recommendations.append(
    f"3. SHIPPING: {best_shipping['Ship Mode']} "
    f"has the highest weighted profit margin at "
    f"{best_shipping['Profit Margin (%)']:.2f}%."
)

if not loss_makers.empty:
    worst_subcategory = loss_makers.index[0]

    recommendations.append(
        f"4. LOSS CONTROL: Investigate {worst_subcategory}, "
        f"which has the lowest sub-category profit "
        f"(${loss_makers.iloc[0]['Profit']:,.2f})."
    )
else:
    recommendations.append(
        "4. LOSS CONTROL: No sub-category has negative "
        "total profit in the dataset."
    )

if (
    not np.isnan(low_discount_profit)
    and not np.isnan(high_discount_profit)
):
    if high_discount_profit < low_discount_profit:
        recommendations.append(
            "5. DISCOUNT STRATEGY: Records with discounts "
            "above 20% have lower average profit than "
            "records with discounts up to 20%. Review "
            "high-discount pricing policies."
        )
    else:
        recommendations.append(
            "5. DISCOUNT STRATEGY: The overall average "
            "profit comparison does not show lower profit "
            "for discounts above 20%. Investigate individual "
            "categories before changing discount policies."
        )

# ================================================================
# 12. EXPORT ANALYSIS RESULTS
# ================================================================

category_summary.to_csv(
    os.path.join(OUTPUT_DIR, "category_summary.csv"),
    index=False
)

segment_summary.to_csv(
    os.path.join(OUTPUT_DIR, "segment_summary.csv"),
    index=False
)

shipping_summary.to_csv(
    os.path.join(OUTPUT_DIR, "shipping_summary.csv"),
    index=False
)

subcategory_summary.to_csv(
    os.path.join(OUTPUT_DIR, "subcategory_summary.csv")
)

monthly.to_csv(
    os.path.join(OUTPUT_DIR, "monthly_performance.csv"),
    index=False
)

discount_summary.to_csv(
    os.path.join(OUTPUT_DIR, "discount_summary.csv"),
    index=False
)

# ================================================================
# 13. GENERATE BUSINESS INSIGHTS REPORT
# ================================================================

insights_path = os.path.join(
    OUTPUT_DIR,
    "business_insights.txt"
)

with open(
    insights_path,
    "w",
    encoding="utf-8"
) as file:

    file.write(
        "SUPERSTORE DATA VISUALIZATION AND BUSINESS INSIGHTS\n"
    )

    file.write("=" * 65 + "\n\n")

    file.write("EXECUTIVE KPIs\n")
    file.write("-" * 65 + "\n")

    file.write(f"Total Sales: ${total_sales:,.2f}\n")
    file.write(f"Total Profit: ${total_profit:,.2f}\n")
    file.write(f"Profit Margin: {overall_margin:.2f}%\n")
    file.write(f"Unique Orders: {total_orders:,}\n")
    file.write(
        f"Average Order Value: ${average_order_value:,.2f}\n"
    )

    file.write("\nKEY BUSINESS INSIGHTS\n")
    file.write("-" * 65 + "\n")

    for item in recommendations:
        file.write(item + "\n\n")

    file.write("\nLOSS-MAKING SUB-CATEGORIES\n")
    file.write("-" * 65 + "\n")

    if loss_makers.empty:
        file.write("No loss-making sub-categories found.\n")
    else:
        for name, row in loss_makers.iterrows():
            file.write(
                f"{name}: ${row['Profit']:,.2f}\n"
            )

    file.write(
        "\nNote: These findings describe associations "
        "in the available dataset and do not establish "
        "causation.\n"
    )

# ================================================================
# 14. GENERATE PORTFOLIO README
# ================================================================

readme_path = os.path.join(
    OUTPUT_DIR,
    "README.md"
)

with open(
    readme_path,
    "w",
    encoding="utf-8"
) as file:

    file.write(
        "# Task 3: Data Visualization and Business Storytelling\n\n"
    )

    file.write(
        "## Project Overview\n\n"
        "This project analyzes the Sample Superstore retail "
        "dataset using Python, Pandas, NumPy, Matplotlib "
        "and Seaborn. It transforms raw retail data into "
        "meaningful visualizations and business insights.\n\n"
    )

    file.write("## Technologies Used\n\n")
    file.write(
        "- Python\n"
        "- Pandas\n"
        "- NumPy\n"
        "- Matplotlib\n"
        "- Seaborn\n\n"
    )

    file.write("## Executive KPIs\n\n")
    file.write(f"- Total Sales: ${total_sales:,.2f}\n")
    file.write(f"- Total Profit: ${total_profit:,.2f}\n")
    file.write(f"- Profit Margin: {overall_margin:.2f}%\n")
    file.write(f"- Unique Orders: {total_orders:,}\n\n")

    file.write("## Visualizations Created\n\n")

    visualizations = [
        "Executive Dashboard",
        "Portfolio Deep-Dive Dashboard",
        "Monthly Sales and Profit Trends",
        "Category Performance",
        "Sub-category Profitability",
        "Discount Analysis",
        "Regional Profit Heatmap",
        "Customer Segment Analysis",
        "Shipping Mode Analysis",
        "Top 10 Profitable States",
        "Category-specific Discount Analysis"
    ]

    for visualization in visualizations:
        file.write(f"- {visualization}\n")

    file.write("\n## Key Business Findings\n\n")

    for item in recommendations:
        file.write(f"- {item}\n")

    file.write(
        "\n## Business Value\n\n"
        "The analysis helps identify profitable categories, "
        "loss-making sub-categories, customer revenue "
        "contributions, shipping profitability and "
        "discount-related profit patterns. These findings "
        "can support better pricing, product and "
        "operational decisions.\n\n"
    )

    file.write(
        "## Methodology\n\n"
        "The dataset was loaded, validated, cleaned and "
        "transformed before analysis. KPIs and aggregated "
        "metrics were calculated using Pandas. "
        "Matplotlib and Seaborn were used to create "
        "the visualizations. Business insights were "
        "generated from the calculated results.\n"
    )

# ================================================================
# 15. FINAL EXECUTION SUMMARY
# ================================================================

print("\n" + "=" * 70)
print("TASK 3 EXECUTION COMPLETED SUCCESSFULLY")
print("=" * 70)

print("\nGENERATED VISUALIZATIONS:")

for filename in sorted(os.listdir(OUTPUT_DIR)):
    print(f"  [SAVED] {filename}")

print("\nBUSINESS RECOMMENDATIONS:")
for item in recommendations:
    print(f"\n{item}")

print("\n" + "=" * 70)
print(f"All outputs saved in: {os.path.abspath(OUTPUT_DIR)}")
print("=" * 70)
