-- Database Fixes & Updates
-- Run this against 'gym.db'

-- 1. Products Table Update
-- Ensure SKU, Cost, Low Stock exist
CREATE TABLE IF NOT EXISTS products_new (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    category TEXT,
    price REAL NOT NULL,
    cost_price REAL DEFAULT 0,
    stock INTEGER DEFAULT 0,
    sku TEXT UNIQUE,
    low_stock_limit INTEGER DEFAULT 5,
    barcode TEXT -- distinct from SKU? usually same, we'll map both
);

-- Copy data if old table exists (migration logic handles in python usually, but this is the SQL structure)
-- Assuming we stick to Python migration for safety to not lose data.

-- 2. Sales Table
CREATE TABLE IF NOT EXISTS sales (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    total_amount REAL NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 3. Sale Items
CREATE TABLE IF NOT EXISTS sale_items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    sale_id INTEGER NOT NULL,
    product_id INTEGER NOT NULL,
    quantity INTEGER NOT NULL,
    unit_price REAL NOT NULL,
    FOREIGN KEY(sale_id) REFERENCES sales(id),
    FOREIGN KEY(product_id) REFERENCES products(id)
);

-- 4. Attendance Updates
-- Add Source and Duration if missing
-- We will use ALTER in the python script to be safe.
-- Structure should be:
-- id, member_id, check_in, check_out, duration_minutes, source (QR/MANUAL), trainer_id, date_only
