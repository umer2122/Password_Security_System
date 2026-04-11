from database import connect

def log_activity(username, strength, breached):

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO logs (username, strength, breached)
    VALUES (?, ?, ?)
    """, (username, strength, int(breached)))

    conn.commit()


def get_logs():

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM logs ORDER BY timestamp DESC")

    return cursor.fetchall()