import json
import os
import sqlite3
import uuid
from datetime import datetime, timedelta, timezone
from pathlib import Path

from cryptography.fernet import Fernet, InvalidToken

BASE_DIR = Path(__file__).resolve().parent
_data_setting = Path(os.getenv("VINEHOST_DATA_DIR", "data"))
DATA_DIR = _data_setting if _data_setting.is_absolute() else BASE_DIR / _data_setting
DATA_DIR.mkdir(parents=True, exist_ok=True)
DB_PATH = DATA_DIR / "enquiries.db"
RETENTION_DAYS = 365


def get_cipher():
    key = os.getenv("VINEHOST_DATA_KEY", "").strip()
    if not key or key == "GENERATE_YOUR_OWN_KEY":
        raise RuntimeError("VINEHOST_DATA_KEY is missing. Generate a Fernet key and put it in your .env file.")
    try:
        return Fernet(key.encode("ascii"))
    except (ValueError, TypeError, UnicodeEncodeError) as exc:
        raise RuntimeError("VINEHOST_DATA_KEY is not a valid Fernet key.") from exc


def get_connection():
    connection = sqlite3.connect(str(DB_PATH), timeout=20)
    connection.execute("PRAGMA busy_timeout = 20000")
    connection.execute("PRAGMA journal_mode = WAL")
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def initialize_database():
    get_cipher()  # Fail early rather than accepting unencrypted personal data.
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS enquiries (
                id TEXT PRIMARY KEY,
                created_at TEXT NOT NULL,
                encrypted_data BLOB NOT NULL
            )
        """)
        connection.execute("CREATE INDEX IF NOT EXISTS idx_enquiries_created_at ON enquiries(created_at)")


def save_enquiry(data):
    if not isinstance(data, dict):
        raise TypeError("Enquiry data must be a dictionary.")
    cipher = get_cipher()
    enquiry_id = str(uuid.uuid4())
    created_at = datetime.now(timezone.utc).isoformat()
    payload = json.dumps(data, ensure_ascii=False).encode("utf-8")
    encrypted_data = cipher.encrypt(payload)
    with get_connection() as connection:
        connection.execute(
            "INSERT INTO enquiries (id, created_at, encrypted_data) VALUES (?, ?, ?)",
            (enquiry_id, created_at, encrypted_data),
        )
    return enquiry_id


def get_enquiries():
    cipher = get_cipher()
    with get_connection() as connection:
        rows = connection.execute(
            "SELECT id, created_at, encrypted_data FROM enquiries ORDER BY created_at DESC"
        ).fetchall()
    results = []
    for enquiry_id, created_at, encrypted_data in rows:
        try:
            decrypted = cipher.decrypt(encrypted_data)
            customer_data = json.loads(decrypted.decode("utf-8"))
        except (InvalidToken, UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise RuntimeError(
                f"Could not decrypt enquiry {enquiry_id}. Check that the original VINEHOST_DATA_KEY is being used."
            ) from exc
        results.append({"id": enquiry_id, "created_at": created_at, "data": customer_data})
    return results


def delete_enquiry(enquiry_id):
    with get_connection() as connection:
        cursor = connection.execute("DELETE FROM enquiries WHERE id = ?", (enquiry_id,))
        return cursor.rowcount > 0


def purge_expired_enquiries():
    cutoff = (datetime.now(timezone.utc) - timedelta(days=RETENTION_DAYS)).isoformat()
    with get_connection() as connection:
        cursor = connection.execute("DELETE FROM enquiries WHERE created_at < ?", (cutoff,))
        return cursor.rowcount
