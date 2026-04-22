"""
db.py - All database operations for the Password Manager.
Creates and manages two tables: 'users' and 'passwords'.
Uses SQLite3 - no external DB server required.
"""

import sqlite3
from typing import Optional, List, Tuple

DB_FILE = "password_manager.db"


def get_connection() -> sqlite3.Connection:
    """Create and return a new database connection."""
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row  # Allows accessing columns by name
    return conn


def initialize_database() -> None:
    """
    Create the database tables if they don't exist yet.
    Called once when the app starts.
    """
    conn = get_connection()
    cursor = conn.cursor()

    # Users table: stores login credentials
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id            INTEGER PRIMARY KEY AUTOINCREMENT,
            username      TEXT    UNIQUE NOT NULL,
            password_hash TEXT    NOT NULL
        )
    """)

    # Passwords table: stores encrypted website credentials
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS passwords (
            id                 INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id            INTEGER NOT NULL,
            website            TEXT    NOT NULL,
            username           TEXT    NOT NULL,
            encrypted_password BLOB    NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    """)

    conn.commit()
    conn.close()


# ─── User Operations ──────────────────────────────────────────────────────────

def create_user(username: str, password_hash: str) -> bool:
    """
    Insert a new user into the database.
    Returns True on success, False if username already exists.
    """
    try:
        conn = get_connection()
        conn.execute(
            "INSERT INTO users (username, password_hash) VALUES (?, ?)",
            (username, password_hash)
        )
        conn.commit()
        conn.close()
        return True
    except sqlite3.IntegrityError:
        # UNIQUE constraint violation - username taken
        return False


def get_user(username: str) -> Optional[sqlite3.Row]:
    """
    Fetch a user row by username.
    Returns the Row object or None if not found.
    """
    conn = get_connection()
    user = conn.execute(
        "SELECT * FROM users WHERE username = ?", (username,)
    ).fetchone()
    conn.close()
    return user


# ─── Password Operations ──────────────────────────────────────────────────────

def add_password(user_id: int, website: str, username: str, encrypted_password: bytes) -> None:
    """Insert a new encrypted password entry for the given user."""
    conn = get_connection()
    conn.execute(
        "INSERT INTO passwords (user_id, website, username, encrypted_password) VALUES (?, ?, ?, ?)",
        (user_id, website, username, encrypted_password)
    )
    conn.commit()
    conn.close()


def get_all_passwords(user_id: int) -> List[sqlite3.Row]:
    """Return all password entries belonging to the given user."""
    conn = get_connection()
    rows = conn.execute(
        "SELECT * FROM passwords WHERE user_id = ? ORDER BY website ASC",
        (user_id,)
    ).fetchall()
    conn.close()
    return rows


def search_passwords(user_id: int, keyword: str) -> List[sqlite3.Row]:
    """
    Search password entries by website name (case-insensitive, partial match).
    Returns matching rows for the given user.
    """
    conn = get_connection()
    rows = conn.execute(
        "SELECT * FROM passwords WHERE user_id = ? AND website LIKE ?",
        (user_id, f"%{keyword}%")
    ).fetchall()
    conn.close()
    return rows


def delete_password(password_id: int, user_id: int) -> bool:
    """
    Delete a password entry by its ID, ensuring it belongs to the current user.
    Returns True if a row was deleted, False otherwise.
    """
    conn = get_connection()
    cursor = conn.execute(
        "DELETE FROM passwords WHERE id = ? AND user_id = ?",
        (password_id, user_id)
    )
    conn.commit()
    deleted = cursor.rowcount > 0
    conn.close()
    return deleted
