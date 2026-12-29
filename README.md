# Amazon Sales Analysis & Stock API

Which products bring in the money, and which orders get cancelled most?

The main part analyses about **129,000 real order lines** from an Indian clothing seller on Amazon.in (31 March to 29 June 2022). A second, smaller part is a Flask API that records a sale and reduces the stock.

## What I found

| | |
|---|---|
| Orders | 120,378 (128,969 product lines) |
| Net sales | Rs 7.03 crore |
| Cancelled | 14.2% of order lines |

1. **Two categories make most of the money.** Sets (49.8%) and kurtas (27.1%) are about 77% of net sales.
2. **Orders the seller ships are cancelled more often** than orders Amazon ships: 17.5% vs 12.8%. The gap is there in all four big categories.
3. **Sales slowed down.** Net sales fell from about Rs 8.6 lakh a day in April to Rs 7.3 lakh a day in June.

![Cancelled share by category](sales_analysis/output/cancelled_by_category.png)

**What I would suggest:** move some of the seller-shipped products to Amazon shipping as a small test, and see if cancellations fall.

## What this data cannot say

- It shows that seller-shipped orders are cancelled more, not why. Seller-shipped orders also use the slower Standard delivery, so slow delivery could be the real reason.
- Returns can't be compared, because the file only records returns for seller-shipped orders.
- It has no costs, so there is no profit here. It covers one seller and three months.

## How I cleaned the data

- Removed 6 exact duplicate rows.
- Joined different spellings of the same state (69 names became 38, for example "RJ" and "Rajsthan" became Rajasthan).
- Grouped 13 order statuses into 4: shipped, pending, cancelled, returned or lost.
- Left 7,792 blank amounts blank instead of turning them into 0. Almost all of them are cancelled orders.

Net sales means the amount of all lines that were not cancelled, returned or lost.

## Run the analysis

The raw file is 68 MB, so it is not in this repo. Download "Amazon Sale Report.csv" from Kaggle (search for "E-Commerce Sales Dataset") and put it in `sales_analysis/data/`.

```bash
pip install -r requirements.txt
python sales_analysis/clean_data.py    # clean the CSV and load it into SQLite
python sales_analysis/run_queries.py   # run the 6 SQL queries
python sales_analysis/make_chart.py    # draw the chart
```

The queries are in [queries.sql](sales_analysis/queries.sql). The Power BI dashboard is in `powerbi/`: open `AmazonSalesDashboard.pbip` and click Refresh.

## Stock API

`app.py` is a small Flask API using SQLite and 4 made-up products. It is separate from the analysis above.

- `POST /api/sales` checks the sale, saves it and reduces the stock in one transaction. It refuses a sale if there is not enough stock.
- `GET /api/inventory` returns the current stock and prices.

```bash
python app.py
python -m pytest tests
```

## AI help

An AI assistant (Claude) helped write the code and text in this project.
