"""Changes one row, then forgets the WHERE and takes the change back."""

from contextlib import closing

from move_catalog import fresh_library


def show_status(db):
    rows = db.execute("SELECT code, status FROM books ORDER BY code")
    print("   ", ", ".join(f"{code} {status}" for code, status in rows))


with closing(fresh_library()) as db:
    show_status(db)
    with db:
        done = db.execute("UPDATE books SET status = 'lost' WHERE code = 'B3'")
    print("rows changed:", done.rowcount)
    show_status(db)

    done = db.execute("UPDATE books SET status = 'lost'")
    print("rows changed:", done.rowcount)
    show_status(db)
    db.rollback()
    print("taken back")
    show_status(db)
