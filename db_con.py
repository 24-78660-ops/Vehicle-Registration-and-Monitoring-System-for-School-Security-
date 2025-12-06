import sqlite3
from pathlib import Path

DEFAULT_DB = "rams.db"

SCHEMA = """
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS register (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    type TEXT,
    name TEXT,
    age INTEGER,
    address TEXT,
    contact_number TEXT,
    department TEXT,
    sr_code TEXT,
    work_type TEXT,
    sticker_code TEXT UNIQUE,
    qr_file TEXT
);

CREATE TABLE IF NOT EXISTS vehicle (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    vtype TEXT,
    plate TEXT,
    license_no TEXT,
    sticker_no TEXT,
    sticker_file TEXT,
    vcolor TEXT,
    status TEXT,
    last_seen TEXT,
    FOREIGN KEY(user_id) REFERENCES register(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS entry_exit_log (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    sticker_code TEXT,
    timestamp TEXT,
    direction TEXT,
    FOREIGN KEY(user_id) REFERENCES register(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS admin (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL
);
"""

class DBConnection:
    def __init__(self, db_file=DEFAULT_DB):
        db_path = Path(db_file)
        self.conn = sqlite3.connect(str(db_path), check_same_thread=False)
        self.conn.row_factory = sqlite3.Row
        self.cursor = self.conn.cursor()
        self.cursor.executescript(SCHEMA)
        self.conn.commit()

    def insert(self, sql, params=()):
        self.cursor.execute(sql, params)
        self.conn.commit()
        return self.cursor.lastrowid

    def update(self, sql, params=()):
        self.cursor.execute(sql, params)
        self.conn.commit()
        return self.cursor.rowcount

    def fetch(self, sql, params=()):
        self.cursor.execute(sql, params)
        return self.cursor.fetchall()

    def fetch_one(self, sql, params=()):
        self.cursor.execute(sql, params)
        return self.cursor.fetchone()

    def delete(self, sql, params=()):
        self.cursor.execute(sql, params)
        self.conn.commit()
        return self.cursor.rowcount

    def close(self):
        try:
            self.cursor.close()
        except Exception:
            pass
        try:
            self.conn.close()
        except Exception:
            pass
