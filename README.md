# Retail Sales Data Analysis (2025)

An end-to-end **Data Analyst portfolio project** demonstrating data cleaning, Python exploratory data analysis (EDA), SQL business querying, data visualization, and interactive dashboard reporting on a 2025 retail sales dataset.

**Skills & Tools:** Python (`pandas`, `matplotlib`, `seaborn`), SQL (`SQLite` / PostgreSQL-compatible), Jupyter Notebook (`nbclient`), Interactive HTML/CSS/SVG Dashboard, Git & GitHub.

---

## Executive Summary (Verified Results)

| Metric | Verified Result |
| :--- | :--- |
| **Raw &rarr; Cleaned Orders** | `200` raw rows &rarr; **`197` unique orders** (`3` duplicate `Order_ID` rows removed) |
| **Total Units Sold** | **`830` units** |
| **Total Revenue** | **`$123,869.70`** |
| **Total Net Profit** | **`$33,888.65`** |
| **Overall Profit Margin** | **`27.36%`** |
| **Average Order Value (AOV)** | **`$628.78`** |
| **Peak Revenue Month** | **December 2025** (`$16,946.40` across `31` orders, `30.26%` margin) |

---

## Business Questions & Key Findings

1. **Category Performance:**
   - **Electronics** generates the largest revenue share (`$73,142.50`, `59.0%` of total sales across `73` orders; `26.74%` margin).
   - **Furniture** contributes `$40,740.00` (`32.9%` of sales across `55` orders; `23.95%` margin).
   - **Office Supplies** leads in profitability with a **`45.76%` profit margin** (`$9,987.20` sales, `$4,570.40` profit across `69` orders).
2. **Regional & Channel Breakdown:**
   - **East** is the top-performing region (`$41,012.80` revenue, `$10,910.62` profit across `52` orders), followed by **North** (`$29,093.55`), **West** (`$28,358.10`), and **South** (`$25,405.25`).
   - **Mobile App** leads all sales channels (`$48,525.35` revenue, `$746.54` AOV), ahead of **Online** (`$42,436.05`, `$642.97` AOV) and **In-Store** (`$32,908.30`, `$498.61` AOV).
3. **Q4 Seasonality:**
   - October&ndash;December accounts for **`$42,907.70`** (`34.6%` of annual revenue) and `76` of `197` orders, peaking in December (`$16,946.40`).
4. **Discount Margin Erosion:**

   | Discount Tier | Orders | Revenue | Profit | Profit Margin |
   | :--- | :---: | :---: | :---: | :---: |
   | **0% (No Discount)** | 79 | `$58,110.20` | `$19,283.85` | **`33.18%`** |
   | **5% &ndash; 10%** | 53 | `$27,564.20` | `$7,983.07` | **`28.96%`** |
   | **15% &ndash; 25%** | 65 | `$38,195.30` | `$6,621.73` | **`17.34%`** |

5. **Top 5 Products by Revenue:**

   | Product Name | Category | Units Sold | Revenue | Profit |
   | :--- | :--- | :---: | :---: | :---: |
   | ProBook 14 Laptop | Electronics | 54 | `$42,840.00` | `$9,792.00` |
   | Standing Desk 48in | Furniture | 50 | `$18,123.00` | `$3,423.00` |
| 27-inch IPS Monitor | Electronics | 50 | `$15,376.00` | `$4,496.00` |
| Mesh Office Chair | Furniture | 53 | `$12,597.00` | `$3,640.00` |
| Noise-Canceling Headphones | Electronics | 71 | `$12,312.00` | `$4,218.00` |

---

## Actionable Business Recommendations
- **Cap Aggressive Promotional Discounts:** Orders discounted `15%–25%` drop to a `17.34%` margin (nearly half of full-price `33.18%`). Restrict broad promos to `<= 10%` and reserve deeper discounts for slow-moving stock.
- **Bundle High-Margin Office Supplies:** Pair Office Supplies (`45.76%` margin) as checkout add-ons with high-ticket Electronics (`ProBook 14 Laptop`, `27-inch IPS Monitor`) to lift net profit per order.
- **Prioritize Mobile App & Q4 Inventory:** With `Mobile App` achieving the highest AOV (`$746.54`) and Q4 contributing `34.6%` of annual sales, allocate Q4 promotional budget and stock readiness toward mobile shoppers and East region fulfillment.

---

## Visualizations

![Monthly Revenue and Profit Trend](outputs/monthly_revenue_profit.png)
![Category Performance](outputs/category_performance.png)
![Regional Revenue](outputs/regional_revenue.png)
![Discount vs Profit Margin](outputs/discount_vs_margin.png)

---

## Data Cleaning & Pipeline Architecture

```text
retail-sales-data-analysis/
├── data/
│   ├── retail_sales.csv              # Raw dataset (200 rows, incl. intentional quality issues)
│   └── retail_sales_cleaned.csv      # Cleaned dataset (197 unique orders)
├── notebooks/
│   └── retail_sales_analysis.ipynb   # Executed EDA notebook with saved outputs & chart
├── sql/
│   └── retail_analysis_queries.sql   # 7 SQL queries (KPIs, trends, products, discounts)
├── src/
│   ├── analyze_sales.py              # Cleaning pipeline, KPI summary, and PNG chart export
│   └── run_sql_checks.py             # Automated SQLite runner for all 7 SQL queries
├── dashboard/
│   └── index.html                    # Offline-ready interactive dashboard (Revenue/Profit/Orders)
├── outputs/                          # Verified Matplotlib/Seaborn charts
├── requirements.txt
├── .gitignore
└── README.md
```

**Data Cleaning Rules Applied (`src/analyze_sales.py`):**
- Deduplicated on `Order_ID` (`200` &rarr; `197` rows).
- Standardized whitespace and title-casing on categorical fields (`Region`, `Category`, `Sub_Category`, `Customer_Segment`, `Sales_Channel`).
- Imputed `2` missing `Discount` values as `0.0` and `1` missing `Customer_Segment` entry as `"Unknown"`.
- Derived `Order_Month` and `Profit_Margin_Pct` features.

---

## Verification Summary
All components were tested and verified on **Python 3.12.10**:
- `src/analyze_sales.py`: Passed (cleaned dataset exported, 4 charts generated).
- `src/run_sql_checks.py`: Passed (`7/7` SQL queries executed in SQLite, matching Python KPIs).
- `notebooks/retail_sales_analysis.ipynb`: Passed (`5/5` code cells executed with outputs saved).
- `dashboard/index.html`: Verified standalone HTML/CSS/JS with interactive **Revenue / Profit / Orders** chart toggle.

---

## How to Run Locally (Windows PowerShell)

1. **Open the Interactive Dashboard (No Setup Needed):**
   Open `dashboard/index.html` directly in any web browser.
2. **Create Virtual Environment & Install Dependencies:**
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\python.exe -m pip install -r requirements.txt
   ```
3. **Run Python Cleaning & Chart Pipeline:**
   ```powershell
   .\.venv\Scripts\python.exe src\analyze_sales.py
   ```
4. **Run All 7 SQL Queries via Built-in SQLite:**
   ```powershell
   .\.venv\Scripts\python.exe src\run_sql_checks.py
   ```
5. **Explore the Jupyter Notebook:**
   Open `notebooks/retail_sales_analysis.ipynb` in VS Code or launch JupyterLab:
   ```powershell
   .\.venv\Scripts\python.exe -m jupyter lab
   ```
