import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).parent.parent / "sales_analysis"))
from clean_data import clean, get_outcome


def row(**changes):
    return {"index": 0, "Order ID": "1", "Date": "4/30/2022", "Status": "Shipped", "Fulfilment": "Merchant",
            "Category": "kurta", "Size": "M", "SKU": "A", "Qty": 1, "Amount": 400.0, "ship-state": " rajsthan ", **changes}


def test_exact_duplicates_are_removed():
    assert len(clean(pd.DataFrame([row(), row(index=1), row(index=2, Qty=2)]))) == 2


def test_state_date_and_blank_amount():
    out = clean(pd.DataFrame([row(Amount=None)])).iloc[0]
    assert out["state"] == "Rajasthan"
    assert out["order_date"] == "2022-04-30"
    assert pd.isna(out["amount_rs"])


def test_outcomes():
    assert get_outcome("Cancelled") == "Cancelled"
    assert get_outcome("Shipped - Returned to Seller") == "Returned or lost"
    assert get_outcome("Pending - Waiting for Pick Up") == "Pending"
    assert get_outcome("Shipped - Delivered to Buyer") == "Shipped"
