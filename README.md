# 🔐 PassVault – Secure Password Manager

A fully-featured desktop password manager built with Python, Tkinter, SQLite, and Fernet encryption.

---

## 📁 Project Structure

```
password_manager/
├── main.py       Entry point — launches the app
├── auth.py       Registration & login logic (SHA-256 hashing)
├── db.py         SQLite database setup and all CRUD operations
├── crypto.py     Fernet encryption / decryption helpers
├── gui.py        All Tkinter GUI screens
├── utils.py      Random strong-password generator
├── README.md     This file
│
│  (auto-generated on first run)
├── password_manager.db   SQLite database file
└── key.key               Fernet encryption key — KEEP THIS SAFE!
```

---

## 🚀 Quick Start

### 1. Install Python 3

Download from https://www.python.org/downloads/ (3.8 or higher recommended).

### 2. Install Dependencies

Tkinter ships with Python. Only one extra package is needed:

```bash
pip install cryptography
```

### 3. Run the App

```bash
cd password_manager
python main.py
```

That's it! The database (`password_manager.db`) and encryption key (`key.key`) are created automatically on the first run.

---

## 🗄️ Database Design

**users**

| Column        | Type    | Notes                  |
|---------------|---------|------------------------|
| id            | INTEGER | Primary key            |
| username      | TEXT    | Unique                 |
| password_hash | TEXT    | SHA-256 hex digest     |

**passwords**

| Column             | Type    | Notes                          |
|--------------------|---------|--------------------------------|
| id                 | INTEGER | Primary key                    |
| user_id            | INTEGER | Foreign key → users.id         |
| website            | TEXT    | Site or app name               |
| username           | TEXT    | Login username / email         |
| encrypted_password | BLOB    | Fernet-encrypted bytes         |

---

## 🔐 Security Notes

- **Master password**: Hashed with SHA-256 via `hashlib`. The plain-text password is never stored.
- **Stored passwords**: Encrypted with Fernet (AES-128-CBC + HMAC-SHA256) from the `cryptography` library.
- **key.key**: The Fernet symmetric key. **Back this file up!** If it is lost or deleted, all stored passwords become permanently unreadable.
- **password_manager.db**: Contains only encrypted blobs — useless without `key.key`.

---

## ✨ Features

| Feature              | Description                                          |
|----------------------|------------------------------------------------------|
| Register / Login     | SHA-256 hashed master password, per-user vault       |
| Add Password         | Stores website, username, and encrypted password     |
| View Passwords       | Lists all entries; click **View** to decrypt & copy  |
| Search               | Case-insensitive partial match on website name       |
| Delete               | Removes an entry after confirmation                  |
| Password Generator   | Random passwords with letters, numbers, and symbols  |

---

## 📦 Dependencies

| Package        | Purpose                          | Install            |
|----------------|----------------------------------|--------------------|
| tkinter        | GUI framework (stdlib)           | Ships with Python  |
| sqlite3        | Database (stdlib)                | Ships with Python  |
| hashlib        | SHA-256 hashing (stdlib)         | Ships with Python  |
| cryptography   | Fernet encryption                | `pip install cryptography` |
