import sqlite3
import os

DB_FILE = 'gym.db'

def migrate_database():
    """Add missing columns to existing tables"""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    
    print("Starting database migration...")
    
    try:
        # Check and add missing columns to attendance table
        print("\n=== Migrating ATTENDANCE table ===")
        
        # Add trainer_id column
        try:
            cursor.execute("ALTER TABLE attendance ADD COLUMN trainer_id INTEGER")
            print("[OK] Added trainer_id column")
        except sqlite3.OperationalError as e:
            if "duplicate column" in str(e).lower():
                print("- trainer_id already exists")
            else:
                raise
        
        # Add duration_minutes column
        try:
            cursor.execute("ALTER TABLE attendance ADD COLUMN duration_minutes INTEGER")
            print("[OK] Added duration_minutes column")
        except sqlite3.OperationalError as e:
            if "duplicate column" in str(e).lower():
                print("- duration_minutes already exists")
            else:
                raise
        
        # Add source column
        try:
            cursor.execute("ALTER TABLE attendance ADD COLUMN source TEXT DEFAULT 'MANUAL'")
            print("[OK] Added source column")
        except sqlite3.OperationalError as e:
            if "duplicate column" in str(e).lower():
                print("- source already exists")
            else:
                raise
        
        # Check and add missing columns to products table
        print("\n=== Migrating PRODUCTS table ===")
        
        # Add cost_price column
        try:
            cursor.execute("ALTER TABLE products ADD COLUMN cost_price REAL DEFAULT 0")
            print("[OK] Added cost_price column")
        except sqlite3.OperationalError as e:
            if "duplicate column" in str(e).lower():
                print("- cost_price already exists")
            else:
                raise
        
        # Add sku column (rename barcode if exists)
        try:
            cursor.execute("ALTER TABLE products ADD COLUMN sku TEXT")
            print("[OK] Added sku column")
            # Copy barcode to sku if barcode exists
            try:
                cursor.execute("UPDATE products SET sku = barcode WHERE barcode IS NOT NULL")
                print("[OK] Copied barcode values to sku")
            except:
                pass
        except sqlite3.OperationalError as e:
            if "duplicate column" in str(e).lower():
                print("- sku already exists")
            else:
                raise
        
        # Add low_stock_limit column
        try:
            cursor.execute("ALTER TABLE products ADD COLUMN low_stock_limit INTEGER DEFAULT 5")
            print("[OK] Added low_stock_limit column")
        except sqlite3.OperationalError as e:
            if "duplicate column" in str(e).lower():
                print("- low_stock_limit already exists")
            else:
                raise
        
        conn.commit()
        print("\n[SUCCESS] Database migration completed successfully!")
        
    except Exception as e:
        conn.rollback()
        print(f"\n[ERROR] Migration failed: {e}")
        raise
    finally:
        conn.close()

if __name__ == "__main__":
    migrate_database()
