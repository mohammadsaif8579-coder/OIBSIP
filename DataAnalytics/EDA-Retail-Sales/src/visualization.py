import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "output" / "reports" / "cleaned_retail_sales.csv"
GRAPH_PATH = BASE_DIR / "output" / "graphs"


def create_visualizations():

    # Load cleaned dataset
    df = pd.read_csv(DATA_PATH)

    GRAPH_PATH.mkdir(parents=True, exist_ok=True)

    sns.set_theme(style="whitegrid")

    # 1. Category Revenue
    category_sales = df.groupby("Product Category")["Total Amount"].sum()

    category_sales.plot(kind="bar", title="Revenue by Product Category")
    plt.ylabel("Revenue")
    plt.tight_layout()
    plt.savefig(GRAPH_PATH / "category_revenue.png")
    plt.close()

    # 2. Gender Revenue
    gender_sales = df.groupby("Gender")["Total Amount"].sum()

    gender_sales.plot(kind="bar", title="Revenue by Gender")
    plt.ylabel("Revenue")
    plt.tight_layout()
    plt.savefig(GRAPH_PATH / "gender_revenue.png")
    plt.close()

    # 3. Monthly Sales
    df["Date"] = pd.to_datetime(df["Date"])
    df["Month"] = df["Date"].dt.to_period("M").astype(str)

    monthly_sales = df.groupby("Month")["Total Amount"].sum()

    monthly_sales.plot(kind="line", marker="o", title="Monthly Sales Trend")
    plt.xticks(rotation=45)
    plt.ylabel("Revenue")
    plt.tight_layout()
    plt.savefig(GRAPH_PATH / "monthly_sales.png")
    plt.close()

    # 4. Age Group Revenue
    bins = [0, 25, 35, 45, 55, 100]
    labels = ["18-25", "26-35", "36-45", "46-55", "56+"]

    df["Age Group"] = pd.cut(df["Age"], bins=bins, labels=labels)

    age_sales = df.groupby("Age Group", observed=False)["Total Amount"].sum()

    age_sales.plot(kind="bar", title="Revenue by Age Group")
    plt.ylabel("Revenue")
    plt.tight_layout()
    plt.savefig(GRAPH_PATH / "age_group_revenue.png")
    plt.close()

    # 5. Correlation Heatmap
    plt.figure(figsize=(8, 5))

    sns.heatmap(
        df[["Age", "Quantity", "Price per Unit", "Total Amount"]].corr(),
        annot=True,
        cmap="coolwarm",
        fmt=".2f"
    )

    plt.title("Correlation Heatmap")
    plt.tight_layout()
    plt.savefig(GRAPH_PATH / "correlation_heatmap.png")
    plt.close()

    print("All 5 visualizations created successfully!")
    print("Graphs saved at:", GRAPH_PATH)


if __name__ == "__main__":
    create_visualizations()