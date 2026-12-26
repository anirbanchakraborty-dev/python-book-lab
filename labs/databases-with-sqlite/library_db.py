"""The three tables of the library, and the way to open them."""

import sqlite3

TABLES = [
    """CREATE TABLE members (
        code TEXT NOT NULL PRIMARY KEY,
        name TEXT NOT NULL)""",
    """CREATE TABLE books (
        code TEXT NOT NULL PRIMARY KEY,
        title TEXT NOT NULL,
        author TEXT NOT NULL,
        status TEXT NOT NULL CHECK (status IN ('available', 'lent', 'lost')))""",
    """CREATE TABLE loans (
        book TEXT NOT NULL PRIMARY KEY REFERENCES books (code),
        member TEXT NOT NULL REFERENCES members (code),
        due TEXT NOT NULL)""",
]


def open_library(path="library.db"):
    """Return a connection that checks every reference to another table."""
    db = sqlite3.connect(path)
    db.execute("PRAGMA foreign_keys = ON")
    return db
