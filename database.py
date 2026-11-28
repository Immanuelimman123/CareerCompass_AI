
import sqlite3
import json
import bcrypt

from contextlib import contextmanager
from config import DATABASE_PATH


# ==========================================
# DATABASE CONNECTION
# ==========================================

@contextmanager
def get_connection():

    connection = sqlite3.connect(DATABASE_PATH)

    connection.row_factory = sqlite3.Row

    connection.execute("PRAGMA foreign_keys = ON")

    try:
        yield connection
        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


# ==========================================
# INITIALIZE DATABASE
# ==========================================

def init_db():

    with get_connection() as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password_hash BLOB NOT NULL,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS assessments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                selected_role TEXT NOT NULL,
                match_score REAL NOT NULL,
                result_json TEXT NOT NULL,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id)
            )
        """)


# ==========================================
# USER REGISTRATION
# ==========================================

def register_user(name, email, password):

    name = name.strip()
    email = email.strip().lower()

    if not name or not email or not password:
        return False, "All fields are required."

    if "@" not in email or "." not in email.split("@")[-1]:
        return False, "Enter a valid email address."

    if len(password) < 8:
        return False, "Password must contain at least 8 characters."

    if len(password.encode("utf-8")) > 72:
        return False, "Password is too long."

    password_hash = bcrypt.hashpw(
        password.encode("utf-8"),
        bcrypt.gensalt()
    )

    try:

        with get_connection() as conn:

            conn.execute("""
                INSERT INTO users
                (name, email, password_hash)
                VALUES (?, ?, ?)
            """, (
                name,
                email,
                password_hash
            ))

        return True, "Account created successfully."

    except sqlite3.IntegrityError:

        return False, "Email already registered."


# ==========================================
# USER LOGIN
# ==========================================

def login_user(email, password):

    email = email.strip().lower()

    if len(password.encode("utf-8")) > 72:
        return None

    with get_connection() as conn:

        user = conn.execute("""
            SELECT * FROM users
            WHERE email = ?
        """, (email,)).fetchone()

    if user is None:
        return None

    valid_password = bcrypt.checkpw(
        password.encode("utf-8"),
        user["password_hash"]
    )

    if not valid_password:
        return None

    return {
        "id": user["id"],
        "name": user["name"],
        "email": user["email"]
    }


# ==========================================
# SAVE ASSESSMENT HISTORY
# ==========================================

def save_assessment(user_id, result):

    with get_connection() as conn:

        cursor = conn.execute("""
            INSERT INTO assessments
            (
                user_id,
                selected_role,
                match_score,
                result_json
            )
            VALUES (?, ?, ?, ?)
        """, (
            user_id,
            result["selected_role"],
            result["skill_gap"]["match_percentage"],
            json.dumps(result, ensure_ascii=False)
        ))

        return cursor.lastrowid


# ==========================================
# GET USER HISTORY
# ==========================================

def get_history(user_id):

    with get_connection() as conn:

        rows = conn.execute("""
            SELECT
                id,
                selected_role,
                match_score,
                created_at
            FROM assessments
            WHERE user_id = ?
            ORDER BY id DESC
        """, (user_id,)).fetchall()

    return [dict(row) for row in rows]


# ==========================================
# GET INDIVIDUAL ASSESSMENT
# ==========================================

def get_assessment(user_id, assessment_id):

    with get_connection() as conn:

        row = conn.execute("""
            SELECT result_json
            FROM assessments
            WHERE id = ? AND user_id = ?
        """, (
            assessment_id,
            user_id
        )).fetchone()

    if row is None:
        return None

    return json.loads(row["result_json"])


# ==========================================
# DASHBOARD STATISTICS
# ==========================================

def get_dashboard_stats(user_id):

    with get_connection() as conn:

        row = conn.execute("""
            SELECT
                COUNT(*) AS total_assessments,
                COALESCE(MAX(match_score), 0) AS best_match,
                COUNT(DISTINCT selected_role) AS careers_explored
            FROM assessments
            WHERE user_id = ?
        """, (user_id,)).fetchone()

    return dict(row)


if __name__ == "__main__":

    init_db()

    print("Database initialized successfully.")
