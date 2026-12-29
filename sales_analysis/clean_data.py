"""Clean the raw Amazon sales CSV and load it into SQLite.

Run:  python sales_analysis/clean_data.py
"""
import sqlite3
from pathlib import Path

import pandas as pd

HERE = Path(__file__).parent
RAW_FILE = HERE / "data" / "Amazon Sale Report.csv"
DB_FILE = HERE / "sales.db"

# The same state is spelled in different ways in the raw file.
STATE_FIXES = {
    "NEW DELHI": "DELHI",
    "ORISSA": "ODISHA",
    "PONDICHERRY": "PUDUCHERRY",
    "RAJSHTHAN": "RAJASTHAN",
    "RAJSTHAN": "RAJASTHAN",
    "RJ": "RAJASTHAN",
    "PB": "PUNJAB",
    "PUNJAB/MOHALI/ZIRAKPUR": "PUNJAB",
    "AR": "ARUNACHAL PRADESH",
    "NL": "NAGALAND",
}

# 13 raw statuses become 4 simple outcomes.
FAILED_AFTER_SHIPPING = {
    "Shipped - Returned to Seller",
    "Shipped - Returning to Seller",
    "Shipped - Rejected by Buyer",
    "Shipped - Lost in Transit",
    "Shipped - Damaged",
}


def get_outcome(status):
    if status == "Cancelled":
        return "Cancelled"
    if status in FAILED_AFTER_SHIPPING:
        return "Returned or lost"
    if status.startswith("Pending"):
        return "Pending"
    return "Shipped"


def clean(raw):
    df = raw.drop(columns=["index", "Unnamed: 22"], errors="ignore").drop_duplicates()
    state = df["ship-state"].str.strip().str.upper().replace(STATE_FIXES).fillna("UNKNOWN").str.title()
    return pd.DataFrame({
        "order_id": df["Order ID"],
        "order_date": pd.to_datetime(df["Date"], format="%m/%d/%Y").dt.strftime("%Y-%m-%d"),
        "outcome": df["Status"].map(get_outcome),
        "shipped_by": df["Fulfilment"].replace({"Merchant": "Seller"}),
        "category": df["Category"].str.strip().str.title(),
        "size": df["Size"],
        "sku": df["SKU"],
        "quantity": df["Qty"],
        "amount_rs": df["Amount"],  # blanks stay blank, they are not turned into 0
        "state": state,
    })


def main():
    raw = pd.read_csv(RAW_FILE, low_memory=False)
    orders = clean(raw)
    with sqlite3.connect(DB_FILE) as conn:
        orders.to_sql("orders", conn, if_exists="replace", index=False)
    print(f"Rows in raw file:        {len(raw):,}")
    print(f"Exact duplicates removed: {len(raw) - len(orders)}")
    print(f"Rows loaded:             {len(orders):,}")
    print(f"Rows with no amount:     {orders['amount_rs'].isna().sum():,}")
    print(f"State names:             {raw['ship-state'].nunique()} -> {orders['state'].nunique()}")


if __name__ == "__main__":
    main()
