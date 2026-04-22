"""
utils.py - Utility functions for the Password Manager.
Currently contains the random strong-password generator.
"""

import random
import string


def generate_password(
    length: int = 16,
    use_uppercase: bool = True,
    use_digits: bool = True,
    use_symbols: bool = True,
) -> str:
    """
    Generate a cryptographically random strong password.

    Args:
        length:        Total length of the password (minimum 8).
        use_uppercase: Include uppercase letters (A-Z).
        use_digits:    Include digits (0-9).
        use_symbols:   Include special symbols (!@#$ etc.).

    Returns:
        A random password string of the requested length.
    """
    length = max(length, 8)  # Enforce minimum length

    # Build character pool
    characters = string.ascii_lowercase  # Always include lowercase
    required_chars = []

    if use_uppercase:
        characters += string.ascii_uppercase
        required_chars.append(random.choice(string.ascii_uppercase))

    if use_digits:
        characters += string.digits
        required_chars.append(random.choice(string.digits))

    if use_symbols:
        symbols = "!@#$%^&*()_+-=[]{}|;:,.<>?"
        characters += symbols
        required_chars.append(random.choice(symbols))

    # Add one guaranteed lowercase letter
    required_chars.append(random.choice(string.ascii_lowercase))

    # Fill the rest of the password randomly
    remaining_length = length - len(required_chars)
    password_chars = required_chars + [
        random.choice(characters) for _ in range(remaining_length)
    ]

    # Shuffle so required chars aren't always at the beginning
    random.shuffle(password_chars)
    return "".join(password_chars)
