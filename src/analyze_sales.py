"""Retail Sales Data Analysis Pipeline.

Cleans raw retail transaction data, prints summary KPIs, saves the cleaned
dataset, and generates exploratory charts in the outputs/ directory.
"""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DATA_PATH = PROJECT_ROOT / "data" / "retail_sales.csv"
CLEANED_DATA_PATH = PROJECT_ROOT / "data" / "retail_sales_cleaned.csv"
OUTPUTS_DIR = PROJECT_ROOT / "outputs"


def load_data(filepath: Path) -> pd.DataFrame:
    """Load the raw CSV dataset into a DataFrame."""
    return pd.read_csv(filepath)


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Standardize text columns, handle missing values, and remove duplicates."""
    cleaned = df.copy()

    # Remove exact or Order_ID-level duplicates
    cleaned = cleaned.drop_duplicates(subset=["Order_ID"], keep="first")

    # Trim whitespace and standardize title casing on categorical text columns
    text_columns = ["Region", "Category", "Sub_Category", "Customer_Segment", "Sales_Channel"]
    for col in text_columns:
        cleaned[col] = (
            cleaned[col]
            .fillna("Unknown")
            .astype(str)
            .str.strip()
            .replace("", "Unknown")
            .str.title()
        )

    # Parse dates and numeric types
    cleaned["Order_Date"] = pd.to_datetime(cleaned["Order_Date"])
    cleaned["Discount"] = pd.to_numeric(cleaned["Discount"], errors="coerce").fillna(0.0)

    # Derive time and profitability features
    cleaned["Order_Month"] = cleaned["Order_Date"].dt.to_period("M").astype(str)
    cleaned["Profit_Margin_Pct"] = (cleaned["Profit"] / cleaned["Total_Sales"] * 100).round(2)

    return cleaned.sort_values("Order_Date").reset_index(drop=True)


def print_kpi_summary(df: pd.DataFrame) -> None:
    """Print high-level business KPIs and segment breakdowns."""
    total_orders = df["Order_ID"].nunique()
    total_units = int(df["Quantity"].sum())
    total_sales = df["Total_Sales"].sum()
    total_profit = df["Profit"].sum()
    profit_margin = (total_profit / total_sales) * 100
    avg_order_value = total_sales / total_orders

    print("=== RETAIL SALES KPI SUMMARY ===")
    print(f"Total Orders      : {total_orders:,}")
    print(f"Total Units Sold  : {total_units:,}")
    print(f"Total Revenue     : ${total_sales:,.2f}")
    print(f"Total Profit      : ${total_profit:,.2f}")
    print(f"Profit Margin     : {profit_margin:.2f}%")
    print(f"Avg Order Value   : ${avg_order_value:,.2f}\n")

    print("=== REVENUE & PROFIT BY CATEGORY ===")
    cat_summary = (
        df.groupby("Category", as_index=False)
        .agg(Orders=("Order_ID", "count"), Sales=("Total_Sales", "sum"), Profit=("Profit", "sum"))
        .sort_values("Sales", ascending=False)
    )
    cat_summary["Margin_Pct"] = (cat_summary["Profit"] / cat_summary["Sales"] * 100).round(2)
    print(cat_summary.to_string(index=False))
    print()


def generate_charts(df: pd.DataFrame, output_dir: Path) -> None:
    """Generate and save core exploratory analysis charts."""
    output_dir.mkdir(parents=True, exist_ok=True)
    sns.set_theme(style="whitegrid", palette="deep")

    # 1. Monthly Revenue & Profit Trend
    monthly = df.groupby("Order_Month", as_index=False)[["Total_Sales", "Profit"]].sum()
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(monthly["Order_Month"], monthly["Total_Sales"], marker="o", linewidth=2.5, label="Total Sales")
    ax.plot(monthly["Order_Month"], monthly["Profit"], marker="s", linewidth=2.5, label="Profit")
    ax.set_title("Monthly Revenue and Profit Trend (2025)", fontsize=13, fontweight="bold")
    ax.set_xlabel("Month")
    ax.set_ylabel("Amount ($)")
    plt.xticks(rotation=45)
    ax.legend()
    plt.tight_layout()
    fig.savefig(output_dir / "monthly_revenue_profit.png", dpi=150)
    plt.close(fig)

    # 2. Sales & Profit by Category
    cat_df = df.groupby("Category", as_index=False)[["Total_Sales", "Profit"]].sum().sort_values("Total_Sales", ascending=False)
    fig, ax = plt.subplots(figsize=(8, 5))
    cat_melted = cat_df.melt(id_vars="Category", value_vars=["Total_Sales", "Profit"], var_name="Metric", value_name="Amount")
    sns.barplot(data=cat_melted, x="Category", y="Amount", hue="Metric", ax=ax)
    ax.set_title("Total Sales vs Profit by Category", fontsize=13, fontweight="bold")
    ax.set_xlabel("Category")
    ax.set_ylabel("Amount ($)")
    plt.tight_layout()
    fig.savefig(output_dir / "category_performance.png", dpi=150)
    plt.close(fig)

    # 3. Regional Revenue Breakdown
    reg_df = df.groupby("Region", as_index=False)["Total_Sales"].sum().sort_values("Total_Sales", ascending=True)
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.barh(reg_df["Region"], reg_df["Total_Sales"], color="#2563eb")
    ax.set_title("Total Revenue by Region", fontsize=13, fontweight="bold")
    ax.set_xlabel("Total Sales ($)")
    plt.tight_layout()
    fig.savefig(output_dir / "regional_revenue.png", dpi=150)
    plt.close(fig)

    # 4. Discount Impact on Profit Margin
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.boxplot(data=df, x="Discount", y="Profit_Margin_Pct", ax=ax, color="#60a5fa")
    ax.set_title("Profit Margin (%) Distribution by Discount Rate", fontsize=13, fontweight="bold")
    ax.set_xlabel("Discount Rate")
    ax.set_ylabel("Profit Margin (%)")
    plt.tight_layout()
    fig.savefig(output_dir / "discount_vs_margin.png", dpi=150)
    plt.close(fig)


def main() -> None:
    raw_df = load_data(RAW_DATA_PATH)
    cleaned_df = clean_data(raw_df)
    cleaned_df.to_csv(CLEANED_DATA_PATH, index=False)
    print(f"Saved cleaned dataset ({len(cleaned_df)} rows) to {CLEANED_DATA_PATH}\n")
    print_kpi_summary(cleaned_df)
    generate_charts(cleaned_df, OUTPUTS_DIR)
    print(f"Saved charts to {OUTPUTS_DIR}")


if __name__ == "__main__":
    main()
