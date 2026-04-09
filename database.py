import sqlite3
import hashlib
import os

# ✅ FIX: Use absolute path so DB is always in same location
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_NAME = os.path.join(BASE_DIR, "users.db")


# ---------- INIT DATABASE ----------
def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        username TEXT PRIMARY KEY,
        password TEXT NOT NULL,
        email TEXT NOT NULL
    )
    """)

    conn.commit()
    conn.close()


# ---------- HASH PASSWORD ----------
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


# ---------- REGISTER ----------
def register_user(username, password, email):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    hashed = hash_password(password)

    try:
        cursor.execute(
            "INSERT INTO users (username, password, email) VALUES (?, ?, ?)",
            (username, hashed, email)
        )
        conn.commit()
        return True

    except sqlite3.IntegrityError:
        # Username already exists
        return False

    finally:
        conn.close()


# ---------- LOGIN ----------
def login_user(username, password):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    hashed = hash_password(password)

    cursor.execute(
        "SELECT * FROM users WHERE username=? AND password=?",
        (username, hashed)
    )

    result = cursor.fetchone()
    conn.close()

    return result is not None


# ---------- GET EMAIL ----------
def get_user_email(username):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT email FROM users WHERE username=?",
        (username,)
    )

    result = cursor.fetchone()
    conn.close()

    return result[0] if result else None

# ---------- UPDATE PASSWORD ----------
def update_password(username, new_password):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    hashed = hash_password(new_password)

    cursor.execute(
        "UPDATE users SET password=? WHERE username=?",
        (hashed, username)
    )

    conn.commit()
    # ✅ Check if update actually happened
    if cursor.rowcount == 0:
        conn.close()
        return False

    conn.close()
    return True


# ✅ IMPORTANT: Initialize DB when file loads
init_db()