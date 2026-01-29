import sqlite3
import os

def connect_db():
    if not os.path.exists("data"):
        os.makedirs("data")
    print("DB created successfully")
    return sqlite3.connect("data/invoices.db")


def create_table():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS invoices (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            client TEXT,
            amount REAL,
            date TEXT
        )
    """)
    conn.commit()
    conn.close()
    print("Table created successfully")
