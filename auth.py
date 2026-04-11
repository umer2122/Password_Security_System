import bcrypt
from database import connect

def register_user(username, password):

    conn = connect()
    cursor = conn.cursor()

    hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt())

    try:
        cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)",
                       (username, hashed))
        conn.commit()
        return True
    except:
        return False


def login_user(username, password):

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("SELECT password FROM users WHERE username=?", (username,))
    user = cursor.fetchone()

    if user:
        stored_password = user[0]

        if bcrypt.checkpw(password.encode(), stored_password):
            return True

    return False