import sqlite3
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(ROOT))
import app as api


@pytest.fixture
def client(tmp_path, monkeypatch):
    db = tmp_path / "test.db"
    monkeypatch.setattr(api, "DB_FILE", str(db))
    with sqlite3.connect(db) as conn:
        conn.executescript((ROOT / "schema.sql").read_text())
    return api.app.test_client()


def sale(**changes):
    return {"product_id": 3, "quantity_sold": 5, "sale_price": 120.0, "sale_date": "2023-10-03", **changes}


def stock(client, product_id=3):
    return next(p["current_stock"] for p in client.get("/api/inventory").json if p["id"] == product_id)


def test_sale_reduces_stock(client):
    assert client.post("/api/sales", json=sale()).status_code == 201
    assert stock(client) == 40


def test_can_sell_exactly_what_is_left_but_no_more(client):
    assert client.post("/api/sales", json=sale(quantity_sold=46)).status_code == 400
    assert stock(client) == 45
    assert client.post("/api/sales", json=sale(quantity_sold=45)).status_code == 201
    assert stock(client) == 0


def test_unknown_product(client):
    assert client.post("/api/sales", json=sale(product_id=99)).status_code == 404


@pytest.mark.parametrize("bad", [
    {"quantity_sold": 0}, {"quantity_sold": "5"}, {"quantity_sold": True},
    {"sale_price": -1}, {"sale_date": "03-10-2023"}, {"sale_date": None},
])
def test_bad_values_are_rejected(client, bad):
    assert client.post("/api/sales", json=sale(**bad)).status_code == 400
    assert stock(client) == 45


def test_missing_field_and_non_json(client):
    assert client.post("/api/sales", json={"product_id": 1}).status_code == 400
    assert client.post("/api/sales", data="hello").status_code == 400
