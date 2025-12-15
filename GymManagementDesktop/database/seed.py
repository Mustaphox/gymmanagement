import sqlite3
import datetime
import os
from schema import init_db, DB_NAME

def seed_db():
    print(f"Seeding database at: {DB_NAME}")
    init_db()
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()

    c.execute("DELETE FROM sale_items")
    c.execute("DELETE FROM sales")
    c.execute("DELETE FROM products")
    c.execute("DELETE FROM attendance")
    c.execute("DELETE FROM subscriptions")
    c.execute("DELETE FROM members")
    c.execute("DELETE FROM users")

    pw_hash = '$2b$12$eX6lqojCO.v/i.y/eW5H.e7/e.e/e.e/e.e/e.e/e' 
    
    staff = [
        ('admin', pw_hash, 'ADMIN', 'Director Manager'),
        ('trainer1', pw_hash, 'TRAINER', 'Ahmed Coach'),
        ('reception', pw_hash, 'RECEPTIONIST', 'Sarah Recep')
    ]
    c.executemany("INSERT INTO users (username, password_hash, role, full_name) VALUES (?, ?, ?, ?)", staff)

    products = [
        ('Whey Protein', 'Supplements', 250.0, 20),
        ('C4 Pre-Workout', 'Supplements', 180.0, 15),
        ('T-Shirt Gym', 'Clothing', 50.0, 100),
        ('Boxing Gloves', 'Equipment', 120.0, 5)
    ]
    c.executemany("INSERT INTO products (name, category, price, stock) VALUES (?, ?, ?, ?)", products)

    members = [
        ('Khalid Al-Saud', '0501234567', 25, 'M', 75.0, 175.0, 'ACTIVE'),
        ('Fahad Al-Otaibi', '0559988776', 30, 'M', 80.0, 180.0, 'ACTIVE'),
        ('Noura Ahmed', '0566677889', 24, 'F', 60.0, 165.0, 'ACTIVE')
    ]
    for m in members:
        c.execute("INSERT INTO members (full_name, phone, age, gender, weight, height, status) VALUES (?, ?, ?, ?, ?, ?, ?)", m)

    c.execute("SELECT id FROM members")
    member_ids = [row[0] for row in c.fetchall()]
    
    today = datetime.date.today()
    next_month = today + datetime.timedelta(days=30)
    
    for mid in member_ids:
        c.execute('''INSERT INTO subscriptions (member_id, plan_name, start_date, end_date, price, is_active) 
                     VALUES (?, ?, ?, ?, ?, ?)''', 
                  (mid, 'Monthly Plan', today, next_month, 300.0, 1))
        
        c.execute("INSERT INTO attendance (member_id, date_only) VALUES (?, ?)", (mid, today))

    conn.commit()
    conn.close()
    print("✅ Database Seeded Successfully.")

if __name__ == '__main__':
    seed_db()
