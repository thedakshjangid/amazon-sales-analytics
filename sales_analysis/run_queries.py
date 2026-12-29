"""Run queries.sql, print each answer, and save the small tables used by Power BI."""
import sqlite3
from pathlib import Path

import pandas as pd

HERE = Path(__file__).parent

SUMMARY_SQL = """
SELECT strftime('%Y-%m', order_date) AS month, category, shipped_by, outcome, state,
       COUNT(*) AS order_lines,
       ROUND(COALESCE(SUM(amount_rs), 0), 2) AS amount_rs
FROM orders
GROUP BY 1, 2, 3, 4, 5
"""


def main():
    with sqlite3.connect(HERE / "sales.db") as conn:
        for query in (HERE / "queries.sql").read_text().split(";"):
            if "SELECT" not in query:
                continue
            title = [line for line in query.splitlines() if line.startswith("-- Q")][0]
            print("\n" + title.lstrip("- "))
            answer = pd.read_sql(query, conn)
            print(answer.to_string(index=False))
            if title.startswith("-- Q2"):
                answer.to_csv(HERE / "output" / "sales_by_month.csv", index=False)
            if title.startswith("-- Q5"):
                answer.to_csv(HERE / "output" / "cancelled_by_category.csv", index=False)
            if title.startswith("-- Q6"):
                answer.to_csv(HERE / "output" / "top_states.csv", index=False)
        summary = pd.read_sql(SUMMARY_SQL, conn)
    summary.to_csv(HERE / "output" / "sales_summary.csv", index=False)
    print(f"\nSaved output/sales_summary.csv ({len(summary):,} rows)")


if __name__ == "__main__":
    main()
