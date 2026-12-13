"""Local account storage for the Streamlit landing and login experience."""

import hashlib
import hmac
import os
import sqlite3


DATABASE_PATH = os.path.join(os.path.dirname(__file__), "accounts.db")


def create_tables():
    """Create the accounts table if it does not exist."""
    with sqlite3.connect(DATABASE_PATH) as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                password_salt TEXT NOT NULL,
                password_hash TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
            """
        )


def normalize_email(email):
    """Normalize an email address before validation or storage."""
    return email.strip().lower()


def hash_password(password, salt=None):
    """Hash a password with a unique PBKDF2-SHA256 salt."""
    if salt is None:
        salt = os.urandom(16).hex()
    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt.encode("utf-8"),
        120000,
    ).hex()
    return salt, password_hash


def create_account(name, email, password):
    """Create an account, returning an error or a success message."""
    name = name.strip()
    email = normalize_email(email)

    if len(name) < 2:
        return None, "Please enter your full name."
    if "@" not in email or "." not in email:
        return None, "Please enter a valid email address."
    if len(password) < 8:
        return None, "Password must be at least 8 characters."

    create_tables()
    salt, password_hash = hash_password(password)
    try:
        with sqlite3.connect(DATABASE_PATH) as connection:
            cursor = connection.execute(
                """
                INSERT INTO users (name, email, password_salt, password_hash)
                VALUES (?, ?, ?, ?)
                """,
                (name, email, salt, password_hash),
            )
        return {"id": cursor.lastrowid, "name": name, "email": email}, None
    except sqlite3.IntegrityError:
        return None, "An account with this email already exists."


def authenticate(email, password):
    """Return a user record only when both credentials are correct."""
    email = normalize_email(email)
    create_tables()
    with sqlite3.connect(DATABASE_PATH) as connection:
        row = connection.execute(
            """
            SELECT id, name, email, password_salt, password_hash
            FROM users
            WHERE email = ?
            """,
            (email,),
        ).fetchone()

    if row is None:
        return None

    _, expected_hash = hash_password(password, row[3])
    if not hmac.compare_digest(expected_hash, row[4]):
        return None
    return {"id": row[0], "name": row[1], "email": row[2]}
