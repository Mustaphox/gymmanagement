"""
Test script to verify all database queries work correctly
"""
import sqlite3
from database import execute_query

def test_dashboard():
    print("\n=== Testing Dashboard Queries ===")
    try:
        # Members count
        c_members = execute_query("SELECT count(*) FROM members", fetch_one=True)
        print(f"[OK] Members count: {c_members[0] if c_members else 0}")
        
        # Active members
        c_active = execute_query("SELECT count(*) FROM members WHERE status='ACTIVE'", fetch_one=True)
        print(f"[OK] Active members: {c_active[0] if c_active else 0}")
        
        # Today's revenue
        c_rev_sales = execute_query("SELECT sum(total_amount) FROM sales WHERE date(created_at)=date('now')", fetch_one=True)
        print(f"[OK] Today's sales revenue: {c_rev_sales[0] if c_rev_sales and c_rev_sales[0] else 0}")
        
        # Low stock
        lows = execute_query("SELECT name, stock, low_stock_limit FROM products WHERE stock <= low_stock_limit", fetch_all=True)
        print(f"[OK] Low stock items: {len(lows) if lows else 0}")
        
        # Sales chart data
        data = execute_query("""
            SELECT date(created_at) as d, sum(total_amount) 
            FROM sales 
            WHERE created_at >= date('now', '-5 days') 
            GROUP BY d ORDER BY d
        """, fetch_all=True)
        print(f"[OK] Sales chart data points: {len(data) if data else 0}")
        
    except Exception as e:
        print(f"[ERROR] Dashboard test failed: {e}")

def test_attendance():
    print("\n=== Testing Attendance Queries ===")
    try:
        # Get a test member
        mem = execute_query("SELECT id, full_name, trainer_id FROM members LIMIT 1", fetch_one=True)
        if mem:
            print(f"[OK] Test member found: {mem['full_name']}")
        else:
            print("[WARN] No members in database")
        
        # Attendance history
        rows = execute_query("""
            SELECT a.date_only, time(a.check_in) as cin, time(a.check_out) as cout, 
                   a.duration_minutes, m.full_name
            FROM attendance a JOIN members m ON a.member_id=m.id
            ORDER BY a.check_in DESC LIMIT 10
        """, fetch_all=True)
        print(f"[OK] Attendance records: {len(rows) if rows else 0}")
        
    except Exception as e:
        print(f"[ERROR] Attendance test failed: {e}")

def test_pos():
    print("\n=== Testing POS Queries ===")
    try:
        # Products list
        rows = execute_query("SELECT * FROM products LIMIT 10", fetch_all=True)
        print(f"[OK] Products in database: {len(rows) if rows else 0}")
        
        # Products with stock
        prods = execute_query("SELECT * FROM products WHERE stock > 0", fetch_all=True)
        print(f"[OK] Products with stock: {len(prods) if prods else 0}")
        
        # Sales history
        sales = execute_query("SELECT * FROM sales LIMIT 10", fetch_all=True)
        print(f"[OK] Sales records: {len(sales) if sales else 0}")
        
    except Exception as e:
        print(f"[ERROR] POS test failed: {e}")

def test_members():
    print("\n=== Testing Members Queries ===")
    try:
        rows = execute_query("SELECT * FROM members ORDER BY id DESC LIMIT 10", fetch_all=True)
        print(f"[OK] Members found: {len(rows) if rows else 0}")
    except Exception as e:
        print(f"[ERROR] Members test failed: {e}")

def test_subscriptions():
    print("\n=== Testing Subscriptions Queries ===")
    try:
        rows = execute_query("""
            SELECT s.*, m.full_name 
            FROM subscriptions s 
            JOIN members m ON s.member_id = m.id 
            ORDER BY s.id DESC LIMIT 10
        """, fetch_all=True)
        print(f"[OK] Subscriptions found: {len(rows) if rows else 0}")
    except Exception as e:
        print(f"[ERROR] Subscriptions test failed: {e}")

def test_finance():
    print("\n=== Testing Finance Queries ===")
    try:
        exp = execute_query("SELECT sum(amount) FROM expenses", fetch_one=True)
        print(f"[OK] Total expenses: {exp[0] if exp and exp[0] else 0}")
        
        sales = execute_query("SELECT sum(total_amount) FROM sales", fetch_one=True)
        print(f"[OK] Total sales: {sales[0] if sales and sales[0] else 0}")
        
        subs = execute_query("SELECT sum(price) FROM subscriptions", fetch_one=True)
        print(f"[OK] Total subscriptions: {subs[0] if subs and subs[0] else 0}")
    except Exception as e:
        print(f"[ERROR] Finance test failed: {e}")

def check_schema():
    print("\n=== Checking Database Schema ===")
    conn = sqlite3.connect('gym.db')
    cursor = conn.cursor()
    
    # Check attendance columns
    cursor.execute("PRAGMA table_info(attendance)")
    att_cols = [row[1] for row in cursor.fetchall()]
    required_att = ['id', 'member_id', 'check_in', 'check_out', 'date_only', 'trainer_id', 'duration_minutes', 'source']
    for col in required_att:
        if col in att_cols:
            print(f"[OK] attendance.{col} exists")
        else:
            print(f"[ERROR] attendance.{col} MISSING!")
    
    # Check products columns
    cursor.execute("PRAGMA table_info(products)")
    prod_cols = [row[1] for row in cursor.fetchall()]
    required_prod = ['id', 'name', 'price', 'stock', 'sku', 'cost_price', 'low_stock_limit']
    for col in required_prod:
        if col in prod_cols:
            print(f"[OK] products.{col} exists")
        else:
            print(f"[ERROR] products.{col} MISSING!")
    
    conn.close()

if __name__ == "__main__":
    print("="*60)
    print("GYM MANAGEMENT SYSTEM - DATABASE TEST")
    print("="*60)
    
    check_schema()
    test_dashboard()
    test_attendance()
    test_pos()
    test_members()
    test_subscriptions()
    test_finance()
    
    print("\n" + "="*60)
    print("[SUCCESS] All tests completed!")
    print("="*60)
