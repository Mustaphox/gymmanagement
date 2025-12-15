# Run this to apply updates
import sqlite3
import os

def update_db():
    print("Updating DB schema...")
    conn = sqlite3.connect('gym.db')
    c = conn.cursor()
    
    # 1. Products: SKU, Cost, Low Limit
    try: c.execute("ALTER TABLE products ADD COLUMN sku TEXT UNIQUE") 
    except: pass
    try: c.execute("ALTER TABLE products ADD COLUMN cost_price REAL DEFAULT 0") 
    except: pass
    try: c.execute("ALTER TABLE products ADD COLUMN low_stock_limit INTEGER DEFAULT 5") 
    except: pass
    
    # 2. Attendance: Duration, Source
    try: c.execute("ALTER TABLE attendance ADD COLUMN duration_minutes INTEGER") 
    except: pass
    try: c.execute("ALTER TABLE attendance ADD COLUMN source TEXT DEFAULT 'MANUAL'") 
    except: pass
    try: c.execute("ALTER TABLE attendance ADD COLUMN trainer_id INTEGER") 
    except: pass
    
    conn.commit()
    conn.close()
    print("DB Updated.")

if __name__ == '__main__':
    update_db()
