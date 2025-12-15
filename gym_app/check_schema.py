import sqlite3

conn = sqlite3.connect('gym.db')
cursor = conn.cursor()

# Check attendance table
print("=== ATTENDANCE TABLE ===")
cursor.execute("PRAGMA table_info(attendance)")
for row in cursor.fetchall():
    print(row)

print("\n=== PRODUCTS TABLE ===")
cursor.execute("PRAGMA table_info(products)")
for row in cursor.fetchall():
    print(row)

conn.close()
