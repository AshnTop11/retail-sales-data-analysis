# Retail Sales Data Analysis (2025)

A beginner-friendly, end-to-end **Data Analyst portfolio project** demonstrating data cleaning, Python exploratory data analysis (EDA), SQL querying, chart generation, and an interactive HTML dashboard on a 2025 retail sales dataset.

## Business Questions Answered
1. **Overall Performance:** What are total revenue, profit, profit margin, and average order value (AOV)?
2. **Seasonality:** How do sales and profit trend across the 12 months of 2025?
3. **Category, Regional & Channel Drivers:** Which categories, regions, products, and channels drive the most revenue vs. highest margins?
4. **Discount Impact:** How do higher discount tiers affect profit margins?

## Project Structure

```text
retail-sales-data-analysis/
├── data/
│   ├── retail_sales.csv              # Raw dataset (200 rows, incl. intentional cleaning cases)
│   └── retail_sales_cleaned.csv      # Cleaned dataset (197 unique orders)
├── notebooks/
│   └── retail_sales_analysis.ipynb   # Step-by-step EDA Jupyter Notebook
├── sql/
│   └── retail_analysis_queries.sql   # 7 SQL queries (KPIs, trends, products, discounts)
├── src/
│   ├── analyze_sales.py              # Cleans data, prints KPIs, saves 4 charts to outputs/
│   └── run_sql_checks.py             # Runs all 7 SQL queries via built-in SQLite
├── dashboard/
│   └── index.html                    # Standalone interactive HTML dashboard (offline-ready)
├── outputs/
│   ├── monthly_revenue_profit.png
│   ├── category_performance.png
│   ├── regional_revenue.png
│   └── discount_vs_margin.png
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
- **Text Standardization:** Trimmed whitespace and normalized casing on `Region`, `Category`, and `Sales_Channel` (e.g., `" north "` &rarr; `"North"`, `"WEST"` &rarr; `"West"`).
- **Missing Value Handling:** Imputed 2 blank `Discount` values as `0.0` and 1 blank `Customer_Segment` entry as `"Unknown"`.

## Key Findings (Verified via Python & SQL)
- **Total Revenue:** `$123,869.70` across **197 cleaned orders** (`830` units sold)
- **Total Profit:** `$33,888.65` (**27.36%** profit margin; **$628.78** average order value)
- **Top Revenue Category:** **Electronics** (`$73,142.50`, 59.0% of sales), while **Office Supplies** leads in profit margin (**45.76%**)
- **Top Product:** **ProBook 14 Laptop** (`54` units, `$42,840.00` revenue, `$9,792.00` profit)
- **Top Region & Channel:** **East** (`$41,012.80`) and **Mobile App** (`$48,525.35`, `$746.54` AOV)
- **Q4 Surge:** October&ndash;December accounts for `$42,907.70` (34.6% of annual revenue), peaking in December (`$16,946.40`)
- **Discount Margin Erosion:** `0%` discount orders average a **33.18%** margin, `5%–10%` discounts drop to **28.96%**, and `15%–25%` discounts fall sharply to **17.34%**

## Sample Visualizations

![Monthly Revenue and Profit Trend](outputs/monthly_revenue_profit.png)
![Category Performance](outputs/category_performance.png)
![Regional Revenue](outputs/regional_revenue.png)
![Discount vs Profit Margin](outputs/discount_vs_margin.png)

## Beginner Step-by-Step Guide to Run Locally

### Step 1: Open the Interactive Dashboard (No Setup Needed)
Double-click `dashboard/index.html` (or open it in Chrome/Edge/Firefox) to view the KPIs and switch the monthly chart between **Revenue**, **Profit**, and **Orders**.

### Step 2: Set Up Python Virtual Environment (Windows PowerShell)
```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```
*(Using `python -m pip` avoids Windows Smart App Control issues with `.exe` wrapper scripts.)*

### Step 3: Run the Python Analysis Script
```powershell
.\.venv\Scripts\python.exe src\analyze_sales.py
```
This writes `data/retail_sales_cleaned.csv`, prints KPI summaries, and saves all 4 PNG charts in `outputs/`.

### Step 4: Run All 7 SQL Queries (Built-in SQLite)
```powershell
.\.venv\Scripts\python.exe src\run_sql_checks.py
```
This loads `data/retail_sales_cleaned.csv` into an in-memory SQLite database and runs every query in `sql/retail_analysis_queries.sql`.

### Step 5: Open the Jupyter Notebook
Open `notebooks/retail_sales_analysis.ipynb` in VS Code (with the Jupyter extension) or launch JupyterLab:
```powershell
.\.venv\Scripts\python.exe -m jupyter lab
```
