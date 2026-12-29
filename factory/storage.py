import sqlite3
from datetime import datetime, timezone
from pathlib import Path

DB = Path(__file__).resolve().parents[1] / "factory.sqlite3"

def record(video, output, duration):
    with sqlite3.connect(DB) as con:
        con.execute('''CREATE TABLE IF NOT EXISTS videos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            created_at TEXT NOT NULL,
            title TEXT NOT NULL,
            hook TEXT NOT NULL UNIQUE,
            output_path TEXT NOT NULL,
            duration REAL NOT NULL,
            status TEXT NOT NULL
        )''')
        con.execute(
            "INSERT OR IGNORE INTO videos "
            "(created_at,title,hook,output_path,duration,status) VALUES (?,?,?,?,?,?)",
            (datetime.now(timezone.utc).isoformat(), video.title, video.hook,
             str(output), duration, "ready_for_review")
        )
