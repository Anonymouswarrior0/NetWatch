import sqlite3
from pathlib import Path
from datetime import datetime, timezone

DB_PATH = Path(__file__).parent / "netwatch.db"


def init_database():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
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
    cursor = conn.cursor()

    timestamp = datetime.now(timezone.utc).isoformat()

    for device in devices:
        latency = device["latency"]

        try:
            latency = float(str(latency).replace("ms", "").strip())
        except (ValueError, TypeError):
            latency = None

        cursor.execute("""
            INSERT INTO network_logs
            (name, ip, status, latency, timestamp)
            VALUES (?, ?, ?, ?, ?)
        """, (
            device["name"],
            device["ip"],
            device["status"],
            latency,
            timestamp
        ))

    conn.commit()
    conn.close()


def get_history():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT DISTINCT name FROM network_logs
    """)

    names = cursor.fetchall()
    history = {}

    for (name,) in names:
        cursor.execute("""
            SELECT timestamp, latency
            FROM network_logs
            WHERE name = ?
            ORDER BY id DESC
            LIMIT 20
        """, (name,))

        rows = cursor.fetchall()
        rows.reverse()

        history[name] = []

        for timestamp, latency in rows:
            dt = datetime.fromisoformat(timestamp)

            history[name].append({
                "x": dt.timestamp() * 1000,
                "y": latency
            })

    conn.close()
    return history


def get_uptime():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT name,
        ROUND(
            100.0 * SUM(
                CASE WHEN status = 'ONLINE'
                THEN 1 ELSE 0 END
            ) / COUNT(*), 2
        )
        FROM network_logs
        GROUP BY name
    """)

    results = cursor.fetchall()
    conn.close()

    return dict(results)