"""Counts the small steps that SQLite takes to answer a question."""


def count_steps(db, statement, values=()):
    """Carry out a statement and return the number of steps it took."""
    steps = 0

    def one_more():
        nonlocal steps
        steps += 1

    db.set_progress_handler(one_more, 1)
    db.execute(statement, values).fetchall()
    db.set_progress_handler(None, 1)
    return steps


def plan(db, statement, values=()):
    """Return the way in which SQLite would find the rows."""
    rows = db.execute("EXPLAIN QUERY PLAN " + statement, values).fetchall()
    return "; ".join(row[-1] for row in rows)
