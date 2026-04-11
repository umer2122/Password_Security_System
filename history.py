import hashlib
from database import connect

def save_password(username, password):

    conn = connect()
    cursor = conn.cursor()

    hashed = hashlib.sha256(password.encode()).hexdigest()

    cursor.execute("INSERT INTO password_history (username, password_hash) VALUES (?, ?)",
                   (username, hashed))

    conn.commit()


def check_password_reuse(username, password):

    conn = connect()
    cursor = conn.cursor()

    hashed = hashlib.sha256(password.encode()).hexdigest()

    cursor.execute("SELECT * FROM password_history WHERE username=? AND password_hash=?",
                   (username, hashed))

    return cursor.fetchone() is not None