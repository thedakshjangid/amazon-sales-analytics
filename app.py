from flask import Flask, request, jsonify
from datetime import datetime
import sqlite3
import os

app = Flask(__name__)
DB_FILE = 'inventory.db'

def get_db_connection():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn

def validate_sales_payload(data):
    """
    Ensures required fields exist, data types are correct, and quantities are logical.
    """
    if not isinstance(data, dict):
        return False, "Body must be a JSON object"

    required_fields = ['product_id', 'quantity_sold', 'sale_price', 'sale_date']
    for field in required_fields:
        if field not in data:
            return False, f"Missing required field: {field}"
    
    if type(data['quantity_sold']) is not int or data['quantity_sold'] <= 0:
        return False, "quantity_sold must be a positive integer"
        
    if type(data['sale_price']) not in (int, float) or data['sale_price'] < 0:
        return False, "sale_price must be 0 or more"
        
    try:
        datetime.strptime(data['sale_date'], '%Y-%m-%d')
    except (TypeError, ValueError):
        return False, "sale_date must be in YYYY-MM-DD format"
        
    return True, "Valid payload"

@app.route('/api/sales', methods=['POST'])
def record_sale():
    """
    Ingests raw sales data, performs validation, and updates the inventory database.
    """
    payload = request.get_json(silent=True)
    
    # 1. Data Validation
    is_valid, message = validate_sales_payload(payload)
    if not is_valid:
        return jsonify({"status": "error", "message": f"Data Quality Error: {message}"}), 400
        
    # 2. Save the sale and reduce the stock in one transaction
    conn = get_db_connection()
    cursor = conn.cursor()
    
    try:
        # Check if product exists
        cursor.execute("SELECT id FROM products WHERE id = ?", (payload['product_id'],))
        product = cursor.fetchone()
        
        if not product:
            return jsonify({"status": "error", "message": "Product not found"}), 404
            
        # Reduce stock only if there is enough. Checking and updating in one
        # statement means two sales at the same time cannot oversell.
        cursor.execute(
            "UPDATE products SET current_stock = current_stock - ? WHERE id = ? AND current_stock >= ?",
            (payload['quantity_sold'], payload['product_id'], payload['quantity_sold'])
        )
        if cursor.rowcount == 0:
            return jsonify({"status": "error", "message": "Insufficient stock"}), 400

        # Record sale
        cursor.execute(
            "INSERT INTO sales (product_id, quantity, sale_price, sale_date) VALUES (?, ?, ?, ?)",
            (payload['product_id'], payload['quantity_sold'], payload['sale_price'], payload['sale_date'])
        )
        
        conn.commit()
    except sqlite3.Error as e:
        conn.rollback()
        return jsonify({"status": "error", "message": f"Database Error: {str(e)}"}), 500
    finally:
        conn.close()
        
    return jsonify({"status": "success", "message": "Sale recorded and stock updated."}), 201

@app.route('/api/inventory', methods=['GET'])
def get_inventory():
    """
    Returns the current stock and price of every product.
    """
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute("SELECT id, sku, name, category, current_stock, unit_price FROM products")
    inventory = [dict(row) for row in cursor.fetchall()]
    conn.close()
    
    return jsonify(inventory), 200

def init_db():
    if not os.path.exists(DB_FILE):
        conn = sqlite3.connect(DB_FILE)
        with open('schema.sql', 'r') as f:
            conn.executescript(f.read())
        conn.commit()
        conn.close()
        print("Initialized database schema.")

if __name__ == '__main__':
    init_db()
    app.run(port=5000)
