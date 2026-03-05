#!/bin/bash
# Golden Solution to fix the repository issues.
# Run from the /app directory or dynamically locate files

APP_DIR=${APP_DIR:-/app}

# 1. Fix Circular Import
# Remove the circular import from models.py
# Use Python for cross-platform compatibility
python3 << 'PYEOF'
import os
models_path = os.path.join(os.environ.get('APP_DIR', '/app'), 'db', 'models.py')
with open(models_path, 'r') as f:
    lines = f.readlines()
with open(models_path, 'w') as f:
    for line in lines:
        if 'from db.operations import get_db_connection' not in line:
            f.write(line)
PYEOF

# 2. Fix the Threading Issue
# Instead of a global connection, create a thread-local connection or new connection per execution with timeout
cat << 'EOF' > "$APP_DIR/db/operations.py"
import sqlite3
from db.models import DB_PATH

def insert_logs(entries):
    # Create thread-safe connections with timeout to avoid 'database is locked' errors
    conn = sqlite3.connect(DB_PATH, timeout=30.0)
    cursor = conn.cursor()
    count = 0
    for entry in entries:
        cursor.execute(
            "INSERT INTO logs (timestamp, level, message) VALUES (?, ?, ?)",
            (entry.timestamp, entry.level, entry.message)
        )
        count += 1
    conn.commit()
    conn.close()
    return count
EOF

# 3. Fix the Parser exception
# Catch the malformed splits and safely continue without crashing
cat << 'EOF' > "$APP_DIR/parser.py"
from db.models import LogEntry

def parse_logfile(filepath, chunk_size=50):
    chunks = []
    current_chunk = []

    with open(filepath, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue

            parts = line.split(" - ", 2)
            if len(parts) != 3:
                continue # Skip malformed lines

            entry = LogEntry(timestamp=parts[0], level=parts[1], message=parts[2])
            current_chunk.append(entry)

            if len(current_chunk) >= chunk_size:
                chunks.append(current_chunk)
                current_chunk = []

    if current_chunk:
        chunks.append(current_chunk)

    return chunks
EOF
