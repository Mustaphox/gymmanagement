"""
Add sample products for testing POS system
"""
from database import execute_query

def add_sample_products():
    print("Adding sample products...")
    
    products = [
        ("PROT001", "Whey Protein 1kg", 250.00, 180.00, 20, 5),
        ("PROT002", "Mass Gainer 3kg", 350.00, 250.00, 15, 3),
        ("SUPP001", "BCAA 300g", 120.00, 80.00, 30, 5),
        ("SUPP002", "Creatine 500g", 150.00, 100.00, 25, 5),
        ("GEAR001", "Gym Gloves", 80.00, 50.00, 40, 10),
        ("GEAR002", "Lifting Belt", 200.00, 140.00, 12, 3),
        ("GEAR003", "Shaker Bottle", 30.00, 15.00, 50, 10),
        ("DRINK001", "Energy Drink", 15.00, 8.00, 100, 20),
        ("DRINK002", "Protein Bar", 25.00, 12.00, 80, 15),
        ("CLOTH001", "Gym T-Shirt", 120.00, 70.00, 35, 10),
    ]
    
    for sku, name, price, cost, stock, low_limit in products:
        # Check if product exists
        exists = execute_query("SELECT id FROM products WHERE sku=?", (sku,), fetch_one=True)
        
        if not exists:
            execute_query("""
                INSERT INTO products (sku, name, price, cost_price, stock, low_stock_limit)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (sku, name, price, cost, stock, low_limit), commit=True)
            print(f"[OK] Added: {name}")
        else:
            print(f"[SKIP] Already exists: {name}")
    
    print("\n[SUCCESS] Sample products added!")

if __name__ == "__main__":
    add_sample_products()
