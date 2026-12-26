"""Moves the library catalog out of a JSON file and into a database."""

import json
import sqlite3
import sys
from contextlib import closing
from pathlib import Path

from library_db import TABLES, open_library

DATABASE = Path("library.db")


def move(data, db):
    """Make the tables and fill them, all of it or nothing."""
    loans = [
        {"book": book["code"]} | book["loan"] for book in data["books"] if book["loan"]
    ]
    with db:
        db.execute("BEGIN")
        for table in TABLES:
            db.execute(table)
        db.executemany("INSERT INTO members VALUES (:code, :name)", data["members"])
        db.executemany(
            "INSERT INTO books VALUES (:code, :title, :author, :status)", data["books"]
        )
        db.executemany("INSERT INTO loans VALUES (:book, :member, :due)", loans)


def fresh_library():
    """Return a library in memory, filled from catalog.json."""
    db = open_library(":memory:")
    move(json.loads(Path("catalog.json").read_text(encoding="utf-8")), db)
    return db


def main(arguments):
    """Move one file and return the exit code."""
    name = arguments[0] if arguments else "catalog.json"
    if DATABASE.exists():
        print(f"There is already a {DATABASE}.", file=sys.stderr)
        return 1
    data = json.loads(Path(name).read_text(encoding="utf-8"))
    try:
        with closing(open_library(DATABASE)) as db:
            move(data, db)
            for table in ["members", "books", "loans"]:
                count = db.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
                print(f"{table}: {count}")
    except sqlite3.IntegrityError as error:
        DATABASE.unlink()  # it was made a moment ago and holds nothing
        print(f"Refused: {error}. Nothing was moved.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
