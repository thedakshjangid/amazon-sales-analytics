-- One row in "orders" is one product line of an order.
-- Net sales = amount of all lines that were not cancelled, returned or lost.

-- Q1. What are the main totals?
SELECT COUNT(*) AS order_lines,
       COUNT(DISTINCT order_id) AS orders,
       ROUND(SUM(CASE WHEN outcome IN ('Shipped', 'Pending') THEN amount_rs END)) AS net_sales_rs,
       ROUND(100.0 * SUM(outcome = 'Cancelled') / COUNT(*), 1) AS cancelled_pct
FROM orders;

-- Q2. How do sales change by month? (per day, because the months are not all complete)
SELECT strftime('%Y-%m', order_date) AS month,
       COUNT(DISTINCT order_date) AS days,
       COUNT(*) AS order_lines,
       ROUND(1.0 * COUNT(*) / COUNT(DISTINCT order_date)) AS lines_per_day,
       ROUND(SUM(CASE WHEN outcome IN ('Shipped', 'Pending') THEN amount_rs END)
             / COUNT(DISTINCT order_date)) AS net_sales_per_day_rs
FROM orders
GROUP BY month
ORDER BY month;

-- Q3. Which categories bring in the money?
SELECT category,
       COUNT(*) AS order_lines,
       ROUND(SUM(amount_rs)) AS net_sales_rs,
       ROUND(100.0 * SUM(amount_rs) / SUM(SUM(amount_rs)) OVER (), 1) AS share_pct
FROM orders
WHERE outcome IN ('Shipped', 'Pending')
GROUP BY category
ORDER BY net_sales_rs DESC;

-- Q4. Who has more cancellations: orders shipped by Amazon or by the seller?
SELECT shipped_by,
       COUNT(*) AS order_lines,
       SUM(outcome = 'Cancelled') AS cancelled,
       ROUND(100.0 * SUM(outcome = 'Cancelled') / COUNT(*), 1) AS cancelled_pct
FROM orders
GROUP BY shipped_by;

-- Q5. Is that gap there in every big category, or does one category cause it?
SELECT category,
       ROUND(100.0 * SUM(shipped_by = 'Amazon' AND outcome = 'Cancelled')
             / SUM(shipped_by = 'Amazon'), 1) AS amazon_cancelled_pct,
       ROUND(100.0 * SUM(shipped_by = 'Seller' AND outcome = 'Cancelled')
             / SUM(shipped_by = 'Seller'), 1) AS seller_cancelled_pct
FROM orders
GROUP BY category
HAVING COUNT(*) >= 10000
ORDER BY COUNT(*) DESC;

-- Q6. Which states buy the most?
SELECT state,
       COUNT(*) AS order_lines,
       ROUND(SUM(CASE WHEN outcome IN ('Shipped', 'Pending') THEN amount_rs END)) AS net_sales_rs,
       ROUND(100.0 * SUM(outcome = 'Cancelled') / COUNT(*), 1) AS cancelled_pct
FROM orders
GROUP BY state
ORDER BY net_sales_rs DESC
LIMIT 10;
