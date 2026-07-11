-- MySQL Database Schema for Amazon Sales Analytics & Inventory
-- This schema normalizes product data, inventory logs, and raw sales data for ETL processes.

CREATE TABLE products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    sku VARCHAR(50) UNIQUE NOT NULL,
    name VARCHAR(255) NOT NULL,
    category VARCHAR(100),
    current_stock INTEGER NOT NULL DEFAULT 0,
    unit_price DECIMAL(10, 2) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE sales (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_id INTEGER NOT NULL,
    quantity INTEGER NOT NULL,
    sale_price DECIMAL(10, 2) NOT NULL,
    sale_date DATE NOT NULL,
    recorded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (product_id) REFERENCES products(id)
);

CREATE TABLE inventory_reconciliation_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_id INTEGER NOT NULL,
    previous_stock INTEGER NOT NULL,
    new_stock INTEGER NOT NULL,
    reason VARCHAR(255) NOT NULL,
    logged_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (product_id) REFERENCES products(id)
);

-- Mock Initial Data
INSERT INTO products (sku, name, category, current_stock, unit_price) VALUES
('AMZ-ELC-001', 'Wireless Noise-Cancelling Headphones', 'Electronics', 150, 89.99),
('AMZ-SPO-120', 'Yoga Mat Premium', 'Sports & Fitness', 300, 25.50),
('AMZ-OFF-332', 'Ergonomic Office Chair', 'Office Supplies', 45, 120.00),
('AMZ-HOM-984', 'Smart LED Bulb 4-Pack', 'Home & Garden', 500, 35.99);

INSERT INTO sales (product_id, quantity, sale_price, sale_date) VALUES
(1, 2, 89.99, '2023-10-01'),
(2, 5, 25.50, '2023-10-01'),
(1, 1, 89.99, '2023-10-02'),
(4, 10, 35.99, '2023-10-02');
