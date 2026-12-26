"""Keeps the typed text out of the query, and the code out of the table."""

import hashlib
import hmac
import secrets
import sqlite3


def slow_hash(code, salt):
    return hashlib.scrypt(code.encode("utf-8"), salt=salt, n=2**14, r=8, p=5)


members = sqlite3.connect(":memory:")
members.execute("CREATE TABLE member (name TEXT, salt BLOB, hash BLOB)")
salt = secrets.token_bytes(16)
members.execute(
    "INSERT INTO member VALUES (?, ?, ?)", ("Anna", salt, slow_hash("k7mp2", salt))
)


def sign_in(name, code):
    row = members.execute(
        "SELECT salt, hash FROM member WHERE name = ?", (name,)
    ).fetchone()
    return row is not None and hmac.compare_digest(slow_hash(code, row[0]), row[1])


for name, code in [("Anna", "k7mp2"), ("Anna", "wrong"), ("Anna", "' OR 'a' = 'a")]:
    print(f"{name}, {code}:", f"welcome, {name}" if sign_in(name, code) else "refused")
members.close()
