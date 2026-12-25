"""Works out what is owed for books that come back late."""

from datetime import date

CENTS_A_DAY = 20
# Beyond this, people kept the book rather than pay, so the library set a limit.
MOST_FOR_ONE_BOOK = 500


def fine(due: date, today: date) -> int:
    """Return what is owed for one book, in cents.

    >>> fine(date(2027, 3, 22), date(2027, 3, 29))
    140
    >>> fine(date(2027, 3, 22), date(2027, 3, 1))
    0
    """
    days_late = max(0, (today - due).days)
    return min(days_late * CENTS_A_DAY, MOST_FOR_ONE_BOOK)


def late_fines(loans: list[tuple[str, date]], today: date) -> int:
    """Return what is owed for all the loans, in cents.

    A loan is the title of a book and the last day on which it may come back.
    """
    total = 0
    for _, due in loans:
        total += fine(due, today)
    return total


if __name__ == "__main__":
    loans = [("The Harbor", date(2027, 3, 22)), ("Winter Bread", date(2027, 2, 1))]
    print(late_fines(loans, date(2027, 3, 29)), "cents")
