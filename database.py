import sqlite3
import hashlib
from pathlib import Path

# Store the database in the project folder.
DB_PATH = Path(__file__).resolve().parent / "task_manager.db"


def connect_db():
    return sqlite3.connect(DB_PATH)


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


def initialize_database():
    with connect_db() as conn:
        cursor = conn.cursor()

        # Create users table.
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL
            )
        """)

        # Create tasks table.
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                title TEXT NOT NULL,
                description TEXT,
                due_date TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'Pending',
                FOREIGN KEY (user_id) REFERENCES users(id)
            )
        """)

        # Create a demo login if it does not exist.
        cursor.execute(
            "SELECT id FROM users WHERE username = ?",
            ("admin",)
        )

        if cursor.fetchone() is None:
            cursor.execute(
                """INSERT INTO users (username, password_hash)
                   VALUES (?, ?)""",
                ("admin", hash_password("admin123"))
            )


def verify_login(username, password):
    with connect_db() as conn:
        cursor = conn.cursor()
        cursor.execute(
            """SELECT id FROM users
               WHERE username = ? AND password_hash = ?""",
            (username.strip(), hash_password(password))
        )
        result = cursor.fetchone()
        return result[0] if result else None


def add_task(user_id, title, description, due_date):
    with connect_db() as conn:
        conn.execute(
            """INSERT INTO tasks
               (user_id, title, description, due_date, status)
               VALUES (?, ?, ?, ?, 'Pending')""",
            (user_id, title, description, due_date)
        )


def get_tasks(user_id):
    with connect_db() as conn:
        cursor = conn.cursor()
        cursor.execute(
            """SELECT id, title, description, due_date, status
               FROM tasks
               WHERE user_id = ?
               ORDER BY due_date, id""",
            (user_id,)
        )
        return cursor.fetchall()


def delete_task(task_id, user_id):
    with connect_db() as conn:
        conn.execute(
            "DELETE FROM tasks WHERE id = ? AND user_id = ?",
            (task_id, user_id)
        )


def toggle_task_status(task_id, user_id, current_status):
    new_status = (
        "Completed" if current_status == "Pending" else "Pending"
    )

    with connect_db() as conn:
        conn.execute(
            """UPDATE tasks SET status = ?
               WHERE id = ? AND user_id = ?""",
            (new_status, task_id, user_id)
        )


def get_task_counts(user_id):
    with connect_db() as conn:
        cursor = conn.cursor()
        cursor.execute(
            """SELECT
                   COUNT(*),
                   SUM(CASE WHEN status = 'Pending' THEN 1 ELSE 0 END),
                   SUM(CASE WHEN status = 'Completed' THEN 1 ELSE 0 END)
               FROM tasks
               WHERE user_id = ?""",
            (user_id,)
        )
        total, pending, completed = cursor.fetchone()
        return total or 0, pending or 0, completed or 0
