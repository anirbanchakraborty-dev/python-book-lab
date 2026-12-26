"""Finds one loan among 100,000 without an index and then with one."""

import sqlite3
from contextlib import closing

from counting import count_steps, plan

ROWS = 100_000
QUESTION = "SELECT book FROM old_loans WHERE reader = ?"

with closing(sqlite3.connect(":memory:")) as db:
    db.execute("CREATE TABLE old_loans (reader TEXT, book TEXT)")
    db.executemany(
        "INSERT INTO old_loans VALUES (?, ?)",
        ((f"reader {number * 7 % ROWS}", f"book {number}") for number in range(ROWS)),
    )
    for way in ["without an index", "with an index"]:
        steps = count_steps(db, QUESTION, ("reader 700",))
        print(way)
        print("    answer:", db.execute(QUESTION, ("reader 700",)).fetchall())
        print("    plan:", plan(db, QUESTION, ("reader 700",)))
        print("    more steps than rows:", steps > ROWS)
        print("    fewer than 100 steps:", steps < 100)
        db.execute("CREATE INDEX IF NOT EXISTS by_reader ON old_loans (reader)")
