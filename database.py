import sqlite3

conn   = sqlite3.connect("company.db")
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS employee (
        id         INTEGER PRIMARY KEY AUTOINCREMENT,
        first_name TEXT,
        last_name  TEXT,
        age        INTEGER,
        department TEXT,
        salary     REAL,
        type       TEXT
    )
""")
conn.commit()
