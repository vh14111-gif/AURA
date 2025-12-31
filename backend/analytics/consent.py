import sqlite3
from datetime import datetime

DB_PATH = "backend/aura_db/consent.db"

def init_consent_db():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS consent (
        user_id TEXT,
        doctor_id TEXT,
        granted INTEGER,
        timestamp TEXT,
        PRIMARY KEY (user_id, doctor_id)
    )
    """)

    conn.commit()
    conn.close()


def grant_consent(user_id: str, doctor_id: str):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("""
    INSERT OR REPLACE INTO consent
    VALUES (?, ?, 1, ?)
    """, (user_id, doctor_id, datetime.utcnow().isoformat()))

    conn.commit()
    conn.close()


def revoke_consent(user_id: str, doctor_id: str):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("""
    UPDATE consent SET granted = 0 WHERE user_id = ? AND doctor_id = ?
    """, (user_id, doctor_id))

    conn.commit()
    conn.close()


def has_consent(user_id: str, doctor_id: str) -> bool:
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("""
    SELECT granted FROM consent
    WHERE user_id = ? AND doctor_id = ?
    """, (user_id, doctor_id))

    row = cur.fetchone()
    conn.close()

    return row is not None and row[0] == 1
