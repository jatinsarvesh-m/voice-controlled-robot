import sqlite3
from pathlib import Path
DB_PATH = Path(__file__).resolve().parent.parent / "robot_history.db"

def initialize_db():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS command_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            raw_command TEXT NOT NULL, parsed_command TEXT NOT NULL,
            status TEXT NOT NULL, message TEXT NOT NULL, x INTEGER NOT NULL, y INTEGER NOT NULL)""")

def log_command(raw, parsed, status, message, x, y):
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("INSERT INTO command_history (raw_command, parsed_command, status, message, x, y) VALUES (?, ?, ?, ?, ?, ?)",
                     (raw, parsed, status, message, x, y))

def get_recent_commands(limit=20):
    with sqlite3.connect(DB_PATH) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute("SELECT timestamp, raw_command, parsed_command, status, message, x, y FROM command_history ORDER BY id DESC LIMIT ?", (limit,)).fetchall()
    return [dict(row) for row in rows]
