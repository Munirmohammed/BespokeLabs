# Circular import Bug: This imports operations which imports models 
from db.operations import get_db_connection

DB_PATH = "data/logs.db"

class LogEntry:
    def __init__(self, timestamp, level, message):
        self.timestamp = timestamp
        self.level = level
        self.message = message
