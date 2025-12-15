import sqlite3
import os

DB_FILE = 'gym.db'

def apply_updates():
    print("Applying Database Fixes...")
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()

    # 1. Products Fixes
    try:
        c.execute("ALTER TABLE products ADD COLUMN sku TEXT UNIQUE")
        print("Added sku column.")
    except: pass

    try:
        c.execute("ALTER TABLE products ADD COLUMN cost_price REAL DEFAULT 0")
        print("Added cost_price column.")
    except: pass
    
    try:
        c.execute("ALTER TABLE products ADD COLUMN low_stock_limit INTEGER DEFAULT 5")
        print("Added low_stock_limit column.")
    except: pass

    # 2. Attendance Fixes
    try:
        c.execute("ALTER TABLE attendance ADD COLUMN source TEXT DEFAULT 'MANUAL'")
        print("Added source column to attendance.")
    except: pass
    
    try:
        c.execute("ALTER TABLE attendance ADD COLUMN duration_minutes INTEGER")
        print("Added duration_minutes column.")
    except: pass

    try:
        c.execute("ALTER TABLE attendance ADD COLUMN trainer_id INTEGER")
        print("Added trainer_id column.")
    except: pass

    conn.commit()
    conn.close()
    print("Database Updates Applied.")

if __name__ == '__main__':
    apply_updates()
