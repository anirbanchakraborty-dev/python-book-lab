"""Finds a member by name, with a query built by joining text."""

import sqlite3
from contextlib import closing

from move_catalog import fresh_library

TYPED = ["Anna Berg", "Nora O'Brien", "x' OR 'a' = 'a", "x'; DELETE FROM loans; --"]

with closing(fresh_library()) as db:
    for name in TYPED:
        query = f"SELECT code, name FROM members WHERE name = '{name}'"
        print(query)
        try:
            print("   ", db.execute(query).fetchall())
        except sqlite3.Error as error:
            print(f"    {type(error).__name__}: {error}")
