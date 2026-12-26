"""Tries rows that the keys and rules of the tables refuse."""

import sqlite3
from contextlib import closing

from library_db import TABLES
from move_catalog import fresh_library

ROWS = [
    ("a new book", "INSERT INTO books VALUES ('B6', 'Salt', 'Ida Holm', 'available')"),
    ("a used code", "INSERT INTO books VALUES ('B1', 'Sand', 'Ida Holm', 'available')"),
    ("no title", "INSERT INTO books VALUES ('B7', NULL, 'Ida Holm', 'available')"),
    ("a wrong status", "INSERT INTO books VALUES ('B7', 'Sand', 'Ida Holm', 'gone')"),
    ("a loan to nobody", "INSERT INTO loans VALUES ('B3', 'M9', '2027-04-05')"),
]

with closing(fresh_library()) as db:
    for what, statement in ROWS:
        try:
            with db:
                db.execute(statement)
            print(f"{what}: added")
        except sqlite3.IntegrityError as error:
            print(f"{what}: {error}")

print("\nwithout PRAGMA foreign_keys = ON")
with closing(sqlite3.connect(":memory:")) as db:
    for table in TABLES:
        db.execute(table)
    with db:
        db.execute("INSERT INTO loans VALUES ('B3', 'M9', '2027-04-05')")
    print("a loan to nobody: added")
