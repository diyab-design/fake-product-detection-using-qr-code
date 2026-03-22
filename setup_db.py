import sqlite3

conn = sqlite3.connect('products.db')
cursor = conn.cursor()

# Create products table
cursor.execute('''
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY,
    product_id TEXT UNIQUE,
    name TEXT,
    category TEXT
)
''')

# Create scans table
cursor.execute('''
CREATE TABLE IF NOT EXISTS scans (
    id INTEGER PRIMARY KEY,
    product_id TEXT,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
)
''')

# Insert all 10 Verda products from your report
products = [
    ("VERDA001", "Eco Soap",              "Personal Care"),
    ("VERDA002", "Bamboo Toothbrush",     "Oral Care"),
    ("VERDA003", "Organic Shampoo",       "Hair Care"),
    ("VERDA004", "Reusable Bottle",       "Lifestyle"),
    ("VERDA005", "Herbal Face Wash",      "Skincare"),
    ("VERDA006", "Natural Lip Balm",      "Skincare"),
    ("VERDA007", "Compostable Trash Bags","Household"),
    ("VERDA008", "Organic Body Lotion",   "Skincare"),
    ("VERDA009", "Bamboo Cutlery Set",    "Lifestyle"),
    ("VERDA010", "Reusable Grocery Bag",  "Lifestyle"),
]

cursor.executemany(
    "INSERT OR IGNORE INTO products (product_id, name, category) VALUES (?,?,?)",
    products
)

conn.commit()
conn.close()
print("✅ Database ready!")