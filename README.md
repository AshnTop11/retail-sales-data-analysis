# Retail Sales Data Analysis (2025)

A beginner-friendly, end-to-end **Data Analyst portfolio project** demonstrating data cleaning, SQL querying, Python exploratory data analysis (EDA), visualization, and business reporting on a synthetic 2025 retail sales dataset.

## Business Questions Answered
1. **Overall Performance:** What are total revenue, profit, profit margin, and average order value (AOV)?
2. **Seasonality:** How do sales and profit trend across the 12 months of 2025?
3. **Category & Regional Drivers:** Which product categories, regions, and sales channels drive the most revenue vs. highest margins?
4. **Discount Impact:** How aggressively do higher discount tiers erode profit margins?

## Project Structure

```text
retail-sales-data-analysis/
├── data/
│   └── retail_sales.csv              # Raw dataset (200 rows, incl. intentional cleaning cases)
├── notebooks/
│   └── retail_sales_analysis.ipynb   # Step-by-step EDA Jupyter Notebook
├── sql/
│   └── retail_analysis_queries.sql   # SQL KPI, trend, ranking, and margin queries
├── src/
│   └── analyze_sales.py              # Python cleaning, KPI summary, and chart generation script
├── dashboard/
│   └── index.html                    # Standalone interactive HTML summary dashboard
├── outputs/                          # Generated PNG charts (created when running Python script)
├── requirements.txt
├── .gitignore
└── README.md
```

## Dataset Schema (`data/retail_sales.csv`)

| Column | Description |
| :--- | :--- |
| `Order_ID` | Unique order identifier (`ORD-1001`, etc.) |
| `Order_Date` | Transaction date (`YYYY-MM-DD`, 2025) |
| `Region` | Sales region (`North`, `South`, `East`, `West`) |
| `Category` | Product category (`Electronics`, `Furniture`, `Office Supplies`) |
| `Sub_Category` | Product sub-category |
| `Product_Name` | Specific item sold |
| `Customer_Segment` | `Consumer`, `Corporate`, `Home Office` (or `Unknown` if missing) |
| `Sales_Channel` | `Online`, `In-Store`, `Mobile App` |
| `Quantity` | Units purchased |
| `Unit_Price` | Price per unit ($) |
| `Discount` | Fractional discount applied (`0.00` to `0.25`) |
| `Total_Sales` | Net revenue after discount ($) |
| `Cost` | Product cost ($) |
| `Profit` | Net profit (`Total_Sales - Cost`) ($) |

## Data Cleaning Steps Applied
- **Deduplication:** Removed 3 duplicate `Order_ID` rows (`200` raw rows &rarr; `197` unique orders).
- **Text Standardization:** Trimmed leading/trailing whitespace and normalized casing on `Region`, `Category`, and `Sales_Channel` (e.g., `" north "` &rarr; `"North"`, `"WEST"` &rarr; `"West"`).
- **Missing Value Handling:** Imputed blank `Discount` values as `0.0` and blank `Customer_Segment` entries as `"Unknown"`.

## Key Findings (Cleaned Dataset)
- **Total Revenue:** `$123,869.70` across **197 orders** (`830` units sold)
- **Total Profit:** `$33,888.65` (**27.36%** profit margin; **$628.78** average order value)
- **Top Revenue Category:** **Electronics** (`$73,142.50`, 59.0% of total sales), while **Office Supplies** leads in profit margin (**45.76%**)
- **Top Region & Channel:** **East** (`$41,012.80`) and **Mobile App** (`$48,525.35`)
- **Q4 Surge:** October&ndash;December accounts for `$42,907.70` (34.6% of annual revenue), peaking in December (`$16,946.40`)
- **Discount Margin Erosion:** Full-price orders average a **33.18%** margin, `5%–10%` discounts drop to **28.96%**, and `15%–25%` discounts fall sharply to **17.34%**

## How to Run

### 1. View the Instant HTML Dashboard
Open `dashboard/index.html` directly in any web browser (no Python or server required).

### 2. Run the Python Analysis Script
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python src/analyze_sales.py
```
This outputs `data/retail_sales_cleaned.csv`, prints KPI summaries, and saves charts in `outputs/`.

### 3. Explore the Notebook or SQL Queries
- Open `notebooks/retail_sales_analysis.ipynb` in Jupyter or VS Code.
- Run queries from `sql/retail_analysis_queries.sql` against `retail_sales_cleaned` in SQLite or PostgreSQL.
