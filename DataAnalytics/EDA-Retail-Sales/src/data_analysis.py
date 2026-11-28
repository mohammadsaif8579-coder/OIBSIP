import pandas as pd
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Cleaned dataset path
DATA_PATH = BASE_DIR / "output" / "reports" / "cleaned_retail_sales.csv"

# Reports folder
REPORT_PATH = BASE_DIR / "output" / "reports"


def analyze_data():

    # Load cleaned dataset
    df = pd.read_csv(DATA_PATH)

    print("\n===== RETAIL SALES DATA ANALYSIS =====")

    # 1. Total Revenue
    total_revenue = df["Total Amount"].sum()
    print("\nTotal Revenue:", total_revenue)

    # 2. Average Transaction
    average_sales = df["Total Amount"].mean()
    print("Average Transaction:", average_sales)

    # 3. Revenue by Product Category
    category_sales = df.groupby("Product Category")["Total Amount"].sum()

    print("\nRevenue by Category:")
    print(category_sales)

    # 4. Revenue by Gender
    gender_sales = df.groupby("Gender")["Total Amount"].sum()

    print("\nRevenue by Gender:")
    print(gender_sales)

    # 5. Monthly Revenue
    df["Date"] = pd.to_datetime(df["Date"])
    df["Month"] = df["Date"].dt.to_period("M").astype(str)

    monthly_sales = df.groupby("Month")["Total Amount"].sum()

    print("\nMonthly Revenue:")
    print(monthly_sales)

    # 6. Age Group Analysis
    bins = [0, 25, 35, 45, 55, 100]
    labels = ["18-25", "26-35", "36-45", "46-55", "56+"]

    df["Age Group"] = pd.cut(
        df["Age"],
        bins=bins,
        labels=labels
    )

    age_sales = df.groupby("Age Group", observed=False)["Total Amount"].sum()

    print("\nRevenue by Age Group:")
    print(age_sales)

    # Save analysis reports
    REPORT_PATH.mkdir(parents=True, exist_ok=True)

    category_sales.to_csv(REPORT_PATH / "category_analysis.csv")
    gender_sales.to_csv(REPORT_PATH / "gender_analysis.csv")
    monthly_sales.to_csv(REPORT_PATH / "monthly_analysis.csv")
    age_sales.to_csv(REPORT_PATH / "age_group_analysis.csv")

    print("\nAnalysis reports saved successfully!")


if __name__ == "__main__":
    analyze_data()