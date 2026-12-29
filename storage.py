from datetime import datetime, timezone, timedelta

DB = Path(__file__).resolve().parents[1] / "factory.sqlite3"
from pathlib import Path

from pathlib import Path
from datetime import datetime, timezone, timedelta
DB = Path(__file__).resolve().parents[1] / "factory.sqlite3"
def record(video, output, duration):
    with sqlite3.connect(DB) as con:
from datetime import datetime, timezone, timedelta
from pathlib import Path

DB = Path(__file__).resolve().parents[1] / "factory.sqlite3"

def record(video, output, duration):
    with sqlite3.connect(DB) as con:
        con.execute("""CREATE TABLE IF NOT EXISTS videos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            created_at TEXT NOT NULL,
            title TEXT NOT NULL,
            hook TEXT NOT NULL UNIQUE,
            output_path TEXT NOT NULL,
            duration REAL NOT NULL,
            status TEXT NOT NULL
        )"")
from datetime import datetime, timezone, timedelta
from pathlib import Path

DB = Path(__file__).resolve().parents[1] / "factory.sqlite3"

def record(video, output, duration):
    with sqlite3.connect(DB) as con:
