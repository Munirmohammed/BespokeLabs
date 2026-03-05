import sqlite3
from db.models import DB_PATH

# Singleton connection across threads -> breaks in SQLite
_global_conn = None

def get_db_connection():
    global _global_conn
    if _global_conn is None:
        _global_conn = sqlite3.connect(DB_PATH)
    return _global_conn

def insert_logs(entries):
    # Using global conn in threads -> SQLite objects created in a thread can only be used in that same thread.
    conn = get_db_connection()
    cursor = conn.cursor()
    count = 0
    for entry in entries:
        cursor.execute(
            "INSERT INTO logs (timestamp, level, message) VALUES (?, ?, ?)",
            (entry.timestamp, entry.level, entry.message)
        )
        count += 1
    conn.commit()
    return count
