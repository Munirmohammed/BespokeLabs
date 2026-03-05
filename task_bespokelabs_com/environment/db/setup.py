import sqlite3
from db.models import DB_PATH

def init_db():
    conn = sqlite3.connect(DB_PATH)
    # Table creation
    conn.execute('''
        CREATE TABLE IF NOT EXISTS logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            level TEXT,
            message TEXT
        )
    ''')
    conn.commit()
    conn.close()
