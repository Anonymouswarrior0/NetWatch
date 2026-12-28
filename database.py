import sqlite3
from pathlib import Path
from datetime import datetime, timezone

DB_PATH = Path(__file__).parent / "netwatch.db"


def init_database():
    conn = sqlite3.connect(DB_PATH)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS network_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            ip TEXT,
            status TEXT,
            latency REAL,
            timestamp TEXT
        )
    """)

    conn.commit()
    conn.close()


def save_results(devices):
    conn = sqlite3.connect(DB_PATH)

    for device in devices:
        latency = device["latency"]

        if latency == "N/A":
            latency = None
        else:
            latency = float(latency.replace(" ms", ""))

        conn.execute("""
            INSERT INTO network_logs
            (name, ip, status, latency, timestamp)
            VALUES (?, ?, ?, ?, ?)
        """, (
            device["name"],
            device["ip"],
            device["status"],
            latency,
            datetime.now(timezone.utc).isoformat()
        ))

    conn.commit()
    conn.close()


def get_history():
    conn = sqlite3.connect(DB_PATH)

    names = conn.execute(
        "SELECT DISTINCT name FROM network_logs"
    ).fetchall()

    history = {}

    for (name,) in names:
        rows = conn.execute("""
            SELECT timestamp, latency
            FROM network_logs
            WHERE name = ?
            ORDER BY id DESC
            LIMIT 20
        """, (name,)).fetchall()

        history[name] = [
            {
                "x": datetime.fromisoformat(timestamp).timestamp() * 1000,
                "y": latency
            }
            for timestamp, latency in reversed(rows)
        ]

    conn.close()
    return history