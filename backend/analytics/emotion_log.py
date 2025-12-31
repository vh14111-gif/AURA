# backend/analytics/emotion_log.py
import sqlite3
from datetime import datetime

DB_PATH = "backend/aura_db/emotions.db"

def init_emotion_db():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS emotion_logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id TEXT,
        emotion TEXT,
        context TEXT,
        pattern TEXT,
        timestamp TEXT
    )
    """)

    conn.commit()
    conn.close()


def log_event(user_id: str, emotion: str, context: str, pattern: str):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("""
    INSERT INTO emotion_logs (user_id, emotion, context, pattern, timestamp)
    VALUES (?, ?, ?, ?, ?)
    """, (
        user_id,
        emotion,
        context,
        pattern,
        datetime.utcnow().isoformat()
    ))

    conn.commit()
    conn.close()
