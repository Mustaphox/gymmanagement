import sqlite3
import datetime
import random
from database import init_db, get_connection

def seed():
    init_db()
    conn = get_connection()
    c = conn.cursor()
    
    # Check if data exists
    check = c.execute("SELECT count(*) FROM users").fetchone()[0]
    if check > 0:
        print("Database already seeded.")
        return

    print("🌱 Seeding database...")

    # 1. Users (Staff)
    # Password: 'password' hashed (bcrypt placeholder or real hash logic in app)
    # For demo, storing plain text with prefix to simulate hash or just plain text
    pw = "password" 
    
    users = [
        ('admin', pw, 'Admin User', 'ADMIN'),
        ('reception', pw, 'Sarah Rec', 'RECEPTIONIST'),
        ('coach_ahmed', pw, 'Ahmed Ali', 'TRAINER'),
        ('coach_mike', pw, 'Mike Tyson', 'TRAINER'),
        ('coach_sara', pw, 'Sara Fit', 'TRAINER'),
        ('accountant', pw, 'Mr. Money', 'ACCOUNTANT'),
    ]
    c.executemany("INSERT INTO users (username, password_hash, full_name, role) VALUES (?,?,?,?)", users)

    # 2. Trainers Data
    # Get trainer IDs
    trainers = c.execute("SELECT id FROM users WHERE role='TRAINER'").fetchall()
    for t in trainers:
        c.execute("INSERT INTO trainer_data (user_id, salary, rating) VALUES (?, ?, ?)", (t[0], 5000.0, 4.8))

    # 3. Members (10)
    names = ["Khalid", "Fahad", "Mohammed", "Noura", "Layla", "Omar", "Zaid", "Hassan", "Yasser", "Salma"]
    for i, name in enumerate(names):
        phone = f"05000000{i}"
        status = 'ACTIVE' if i < 7 else 'EXPIRED'
        trainer_id = trainers[i % len(trainers)][0]
        c.execute("""INSERT INTO members (full_name, phone, age, gender, weight, height, status, trainer_id) 
                     VALUES (?, ?, ?, ?, ?, ?, ?, ?)""", 
                  (f"{name} Al-Saud", phone, 20+i, 'M' if i%2==0 else 'F', 70+i, 170+i, status, trainer_id))

    # 4. Products
    products = [
        ('Whey Protein', 'Supplements', 250, 50, '1111'),
        ('Creatine', 'Supplements', 120, 30, '2222'),
        ('BCAA', 'Supplements', 90, 40, '3333'),
        ('Gym T-Shirt', 'Clothing', 60, 100, '4444'),
        ('Water', 'Drinks', 2, 500, '5555')
    ]
    c.executemany("INSERT INTO products (name, category, price, stock, barcode) VALUES (?,?,?,?,?)", products)

    # 5. Subscriptions & Attendance & Sales
    member_rows = c.execute("SELECT id FROM members").fetchall()
    for m in member_rows:
        mid = m[0]
        # Sub
        start = datetime.date.today()
        end = start + datetime.timedelta(days=30)
        c.execute("INSERT INTO subscriptions (member_id, plan_name, start_date, end_date, price) VALUES (?,?,?,?,?)",
                  (mid, 'Monthly', start, end, 300))
        
        # Attendance (Random 1-5 times)
        for _ in range(3):
            d = datetime.date.today() - datetime.timedelta(days=random.randint(0, 10))
            c.execute("INSERT INTO attendance (member_id, date_only) VALUES (?,?)", (mid, d))
            
        # Sales (Buy 1 product)
        c.execute("INSERT INTO sales (user_id, member_id, total_amount) VALUES (?, ?, ?)", (1, mid, 250))
        sid = c.lastrowid
        c.execute("INSERT INTO sale_items (sale_id, product_id, quantity, unit_price) VALUES (?,?,?,?)", (sid, 1, 1, 250))

    # 6. Expenses
    c.execute("INSERT INTO expenses (title, category, amount) VALUES ('Gym Rent', 'Rent', 10000)")
    c.execute("INSERT INTO expenses (title, category, amount) VALUES ('Electricity', 'Utilities', 1500)")

    # 7. Equipment
    eqs = [('Treadmill 1', 'WORKING'), ('Treadmill 2', 'MAINTENANCE'), ('Bench Press', 'WORKING')]
    for e in eqs:
        c.execute("INSERT INTO equipment (name, status) VALUES (?,?)", e)

    conn.commit()
    conn.close()
    print("✅ Seed Complete.")

if __name__ == '__main__':
    seed()
