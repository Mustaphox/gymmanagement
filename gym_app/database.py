import sqlite3
import os

DB_FILE = 'gym.db'

def get_connection():
    # Ensure DB exists
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    # Enable foreign keys
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn

def init_db():
    if not os.path.exists('schema.sql'):
        print("Error: schema.sql not found.")
        return
    
    conn = get_connection()
    with open('schema.sql', 'r') as f:
        conn.executescript(f.read())
    conn.close()

def execute_query(query, params=(), fetch_one=False, fetch_all=False, commit=False):
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(query, params)
        if commit:
            conn.commit()
            return cursor.lastrowid
        if fetch_one:
            result = cursor.fetchone()
            return result if result else None
        if fetch_all:
            return cursor.fetchall()
        return None
    except sqlite3.Error as e:
        print(f"Database Error: {e}")
        # Return appropriate empty values instead of None
        if fetch_all:
            return []
        if fetch_one:
            return None
        return None
    finally:
        conn.close()

