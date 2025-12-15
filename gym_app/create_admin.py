import sqlite3
from database import get_connection

def create_admin():
    conn = get_connection()
    c = conn.cursor()
    
    # Check if admin exists
    exists = c.execute("SELECT id FROM users WHERE username='admin'").fetchone()
    
    if exists:
        print("Updating admin password to 'admin'")
        c.execute("UPDATE users SET password_hash='admin' WHERE username='admin'")
    else:
        print("Creating user 'admin' with password 'admin'")
        c.execute("INSERT INTO users (username, password_hash, full_name, role) VALUES (?, ?, ?, ?)", 
                  ('admin', 'admin', 'System Admin', 'ADMIN'))
    
    conn.commit()
    conn.close()
    print("User 'admin' / 'admin' is ready.")

if __name__ == '__main__':
    create_admin()
