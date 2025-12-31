import sqlite3

DB_PATH = "backend/aura_db/emotions.db"

def get_emotion_timeline(user_id: str, limit: int = 50):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("""
    SELECT emotion, context, timestamp
    FROM emotion_logs
    WHERE user_id = ?
    ORDER BY timestamp DESC
    LIMIT ?
    """, (user_id, limit))

    rows = cur.fetchall()
    conn.close()

    return [
        {
            "emotion": r[0],
            "context": r[1],
            "timestamp": r[2]
        }
        for r in rows
    ]
