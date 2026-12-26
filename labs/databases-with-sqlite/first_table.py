"""Makes a table, adds three rows and asks for them again."""

import sqlite3
from contextlib import closing

with closing(sqlite3.connect(":memory:")) as db:
    db.execute("CREATE TABLE books (code TEXT, title TEXT, pages INTEGER)")
    db.execute("INSERT INTO books VALUES ('B1', 'The Harbor', 310)")
    db.execute("INSERT INTO books VALUES ('B2', 'Bread at Home', 128)")
    db.execute("INSERT INTO books VALUES ('B3', 'Small Rivers', 204)")

    for row in db.execute("SELECT * FROM books"):
        print(row)
    print(db.execute("SELECT title FROM books WHERE pages > 200").fetchall())
    print(db.execute("SELECT title FROM books WHERE code = 'B2'").fetchone())
    print(db.execute("SELECT title FROM books WHERE code = 'B9'").fetchone())
