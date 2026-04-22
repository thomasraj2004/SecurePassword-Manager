"""
crypto.py - Handles all encryption and decryption operations.
Uses Fernet symmetric encryption from the 'cryptography' library.
A Fernet key is generated once and saved to 'key.key' file.
"""

import os
from cryptography.fernet import Fernet

KEY_FILE = "key.key"


def load_or_create_key() -> bytes:
    """
    Load the Fernet key from file, or create a new one if it doesn't exist.
    This key is used to encrypt and decrypt all stored passwords.
    IMPORTANT: If key.key is deleted, all encrypted passwords become unreadable!
    """
    if os.path.exists(KEY_FILE):
        with open(KEY_FILE, "rb") as f:
            return f.read()
    else:
        key = Fernet.generate_key()
        with open(KEY_FILE, "wb") as f:
            f.write(key)
        return key


# Load key once at module import time
_KEY = load_or_create_key()
_FERNET = Fernet(_KEY)


def encrypt_password(plain_password: str) -> bytes:
    """
    Encrypt a plain-text password string using Fernet.
    Returns the encrypted bytes.
    """
    return _FERNET.encrypt(plain_password.encode("utf-8"))


def decrypt_password(encrypted_password: bytes) -> str:
    """
    Decrypt Fernet-encrypted bytes back to a plain-text password string.
    Raises an exception if decryption fails (e.g. wrong key or corrupted data).
    """
    return _FERNET.decrypt(encrypted_password).decode("utf-8")
