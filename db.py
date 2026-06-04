"""Database helper module for SQLite storage."""

import sqlite3
from typing import Dict, List, Optional

DB_FILE = "swim_analytics.db"


def get_connection(db_path: str = DB_FILE) -> sqlite3.Connection:
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn


def create_schema(conn: sqlite3.Connection) -> None:
    cursor = conn.cursor()
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS swimmers (
            swimmer_id TEXT PRIMARY KEY,
            first_name TEXT,
            last_name TEXT,
            team TEXT
        )
        """
    )
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS performances (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            swimmer_id TEXT NOT NULL,
            event TEXT NOT NULL,
            distance INTEGER,
            stroke TEXT,
            time_seconds REAL NOT NULL,
            date TEXT NOT NULL,
            meet_name TEXT,
            source TEXT,
            FOREIGN KEY(swimmer_id) REFERENCES swimmers(swimmer_id)
        )
        """
    )
    conn.commit()


def insert_swimmer(conn: sqlite3.Connection, swimmer: Dict) -> None:
    cursor = conn.cursor()
    cursor.execute(
        """
        INSERT OR IGNORE INTO swimmers (swimmer_id, first_name, last_name, team)
        VALUES (:swimmer_id, :first_name, :last_name, :team)
        """,
        swimmer,
    )
    conn.commit()


def insert_performances(conn: sqlite3.Connection, performances: List[Dict]) -> None:
    cursor = conn.cursor()
    cursor.executemany(
        """
        INSERT INTO performances (
            swimmer_id, event, distance, stroke, time_seconds, date, meet_name, source
        ) VALUES (
            :swimmer_id, :event, :distance, :stroke, :time_seconds, :date, :meet_name, :source
        )
        """,
        performances,
    )
    conn.commit()


def fetch_performances(conn: sqlite3.Connection, swimmer_id: str, event: Optional[str] = None) -> List[sqlite3.Row]:
    cursor = conn.cursor()
    if event:
        cursor.execute(
            """
            SELECT * FROM performances
            WHERE swimmer_id = ? AND event = ?
            ORDER BY date ASC
            """,
            (swimmer_id, event),
        )
    else:
        cursor.execute(
            """
            SELECT * FROM performances
            WHERE swimmer_id = ?
            ORDER BY date ASC
            """,
            (swimmer_id,),
        )
    return cursor.fetchall()


def get_personal_best(conn: sqlite3.Connection, swimmer_id: str, event: str) -> Optional[float]:
    cursor = conn.cursor()
    cursor.execute(
        """
        SELECT MIN(time_seconds) AS best_time
        FROM performances
        WHERE swimmer_id = ? AND event = ?
        """,
        (swimmer_id, event),
    )
    row = cursor.fetchone()
    return row["best_time"] if row else None
