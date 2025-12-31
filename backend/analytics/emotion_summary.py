import sqlite3

DB_PATH = "backend/aura_db/emotions.db"

def get_emotion_summary(user_id: str):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("""
    SELECT emotion, COUNT(*) 
    FROM emotion_logs
    WHERE user_id = ?
    GROUP BY emotion
    """, (user_id,))
    emotions = dict(cur.fetchall())

    cur.execute("""
    SELECT context, COUNT(*)
    FROM emotion_logs
    WHERE user_id = ?
    GROUP BY context
    """, (user_id,))
    contexts = dict(cur.fetchall())

    cur.execute("""
    SELECT pattern, COUNT(*)
    FROM emotion_logs
    WHERE user_id = ?
    GROUP BY pattern
    """, (user_id,))
    patterns = dict(cur.fetchall())

    conn.close()

    return {
        "emotions": emotions,
        "contexts": contexts,
        "patterns": patterns
    }
