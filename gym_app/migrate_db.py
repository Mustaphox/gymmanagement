import sqlite3
from database import DB_FILE

def migrate():
    print("Checking database schema...")
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    
    try:
        # Check if SKU exists in products
        c.execute("SELECT sku FROM products LIMIT 1")
    except sqlite3.OperationalError:
        print("Column 'sku' missing in products. Adding it...")
        try:
            c.execute("ALTER TABLE products ADD COLUMN sku TEXT UNIQUE")
            print("Added 'sku' column.")
        except Exception as e:
            print(f"Error adding sku: {e}")

    try:
        # Check if cost_price exists
        c.execute("SELECT cost_price FROM products LIMIT 1")
    except sqlite3.OperationalError:
        print("Column 'cost_price' missing. Adding...")
        c.execute("ALTER TABLE products ADD COLUMN cost_price REAL DEFAULT 0")

    try:
        # Check if low_stock_limit exists
        c.execute("SELECT low_stock_limit FROM products LIMIT 1")
    except sqlite3.OperationalError:
        print("Column 'low_stock_limit' missing. Adding...")
        c.execute("ALTER TABLE products ADD COLUMN low_stock_limit INTEGER DEFAULT 5")

    conn.commit()
    conn.close()
    print("Migration complete.")

if __name__ == '__main__':
    migrate()
