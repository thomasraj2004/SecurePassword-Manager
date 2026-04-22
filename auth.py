"""
auth.py - User registration and login logic.
Passwords are hashed with SHA-256 (via hashlib) before storage.
Plain-text passwords are NEVER stored in the database.
"""

import hashlib
from typing import Optional, Tuple
import db


def hash_password(plain_password: str) -> str:
    """
    Hash a plain-text password using SHA-256.
    Returns the hex digest string.
    """
    return hashlib.sha256(plain_password.encode("utf-8")).hexdigest()


def register_user(username: str, password: str) -> Tuple[bool, str]:
    """
    Register a new user account.

    Args:
        username: Desired username (must be unique).
        password: Plain-text password to hash and store.

    Returns:
        (True, "success message") on success.
        (False, "error message") on failure.
    """
    username = username.strip()

    # Basic validation
    if not username or not password:
        return False, "Username and password cannot be empty."
    if len(username) < 3:
        return False, "Username must be at least 3 characters."
    if len(password) < 6:
        return False, "Password must be at least 6 characters."

    password_hash = hash_password(password)
    success = db.create_user(username, password_hash)

    if success:
        return True, "Account created successfully! Please log in."
    else:
        return False, "Username already exists. Please choose another."


def login_user(username: str, password: str) -> Tuple[bool, str, Optional[int]]:
    """
    Verify login credentials.

    Args:
        username: The username to look up.
        password: Plain-text password to verify against stored hash.

    Returns:
        (True, "welcome message", user_id) on success.
        (False, "error message", None) on failure.
    """
    username = username.strip()

    if not username or not password:
        return False, "Please enter your username and password.", None

    user = db.get_user(username)

    if user is None:
        return False, "Username not found. Please register first.", None

    # Compare hash of input password against stored hash
    if user["password_hash"] != hash_password(password):
        return False, "Incorrect password. Please try again.", None

    return True, f"Welcome back, {username}!", user["id"]
