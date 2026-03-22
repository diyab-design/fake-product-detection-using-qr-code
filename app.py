from flask import Flask, render_template, redirect
import sqlite3
from datetime import datetime, timedelta
import os
app = Flask(__name__)
app.config['DATABASE'] = os.path.join(os.path.dirname(__file__), 'products.db')
app = Flask(__name__)

def get_db():
    conn = sqlite3.connect(app.config['DATABASE'])
    conn.row_factory = sqlite3.Row
    return conn

def check_authenticity(product_id):
    conn = get_db()
    cursor = conn.cursor()

    # Check if product exists
    product = cursor.execute(
        "SELECT * FROM products WHERE product_id=?", (product_id,)
    ).fetchone()

    if not product:
        return None, "Fake"  # product not in database

    # Count total scans
    total_scans = cursor.execute(
        "SELECT COUNT(*) FROM scans WHERE product_id=?", (product_id,)
    ).fetchone()[0]

    # Count scans in last 1 hour
    one_hour_ago = datetime.now() - timedelta(hours=1)
    recent_scans = cursor.execute(
        "SELECT COUNT(*) FROM scans WHERE product_id=? AND timestamp >= ?",
        (product_id, one_hour_ago)
    ).fetchone()[0]

    conn.close()

    # AI logic (rule-based)
    if total_scans < 5 and recent_scans < 3:
        return product, "Authentic"
    elif total_scans < 15 or recent_scans < 8:
        return product, "Suspicious"
    else:
        return product, "Fake"

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/scan/<product_id>')
def scan(product_id):
    # Log the scan
    conn = get_db()
    conn.execute("INSERT INTO scans (product_id) VALUES (?)", (product_id,))
    conn.commit()
    conn.close()

    # Check authenticity
    product, status = check_authenticity(product_id)
    return render_template('result.html', product=product, status=status, pid=product_id)

@app.route('/admin')
def admin():
    conn = get_db()
    products = conn.execute("SELECT * FROM products").fetchall()
    scans = conn.execute(
        "SELECT product_id, COUNT(*) as count FROM scans GROUP BY product_id"
    ).fetchall()
    conn.close()
    return render_template('admin.html', products=products, scans=scans)

if __name__ == '__main__':
    app.run(debug=False, host='0.0.0.0', port=5000)