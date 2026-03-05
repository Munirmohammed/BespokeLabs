import sqlite3
import pytest
import os
import subprocess

def test_main_execution():
    """
    Test that the main.py executes successfully without crashing 
    and returns an exit code of 0.
    """
    result = subprocess.run(["python", "/app/main.py"], capture_output=True, text=True)
    assert result.returncode == 0, f"Process failed with errors:\n{result.stderr}\n\nSTDOUT:\n{result.stdout}"

def test_database_records():
    """
    Test that the database is generated with the correct number of valid records.
    """
    db_path = "/app/data/logs.db"
    assert os.path.exists(db_path), f"Database was not created at {db_path}."

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Check if table exists
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='logs';")
    assert cursor.fetchone() is not None, "Table 'logs' does not exist."

    # Validate the data count: 1000 lines generated - 1 malformed = 999 records
    cursor.execute("SELECT COUNT(*) FROM logs")
    count = cursor.fetchone()[0]

    assert count == 999, f"Expected 999 log entries, but found {count}."

    # Validate data is accurate
    cursor.execute("SELECT level FROM logs WHERE id=1")
    level = cursor.fetchone()[0]
    assert level in ["INFO", "WARN", "ERROR", "DEBUG"], "Levels are parsed incorrectly."
