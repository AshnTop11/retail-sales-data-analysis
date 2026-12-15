"""Run all SQL analysis queries against the cleaned dataset using SQLite."""

import sqlite3
from pathlib import Path
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parent.parent
CLEANED_DATA_PATH = PROJECT_ROOT / "data" / "retail_sales_cleaned.csv"
SQL_PATH = PROJECT_ROOT / "sql" / "retail_analysis_queries.sql"


def load_sql_statements(sql_path: Path) -> list[str]:
    """Split a SQL file into non-empty executable statements."""
    raw_sql = sql_path.read_text(encoding="utf-8")
    statements = []
    for chunk in raw_sql.split(";"):
        lines = [
            line for line in chunk.strip().splitlines()
            if line.strip() and not line.strip().startswith("--")
        ]
        if lines:
            statements.append("\n".join(lines))
    return statements


def main() -> None:
    if not CLEANED_DATA_PATH.exists():
        raise FileNotFoundError(
            f"Cleaned data not found at {CLEANED_DATA_PATH}. Run src/analyze_sales.py first."
        )

    df = pd.read_csv(CLEANED_DATA_PATH)
    statements = load_sql_statements(SQL_PATH)

    with sqlite3.connect(":memory:") as conn:
        df.to_sql("retail_sales_cleaned", conn, index=False, if_exists="replace")
        for idx, stmt in enumerate(statements, start=1):
            print(f"=== SQL Query {idx} ===")
            result = pd.read_sql_query(stmt, conn)
            print(result.to_string(index=False))
            print()


if __name__ == "__main__":
    main()
