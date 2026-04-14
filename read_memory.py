import sqlite3

# Read main.sqlite
conn = sqlite3.connect(r'D:\openclawbackup\memory\main.sqlite')
cursor = conn.cursor()

# Get tables
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = [t[0] for t in cursor.fetchall()]
print("Tables in main.sqlite:", tables)

# Read memory table
if 'memory' in tables:
    cursor.execute("SELECT * FROM memory ORDER BY timestamp DESC;")
    rows = cursor.fetchall()
    print(f"\nFound {len(rows)} memory entries:")
    for row in rows:
        print(row)

conn.close()
