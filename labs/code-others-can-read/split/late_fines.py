from datetime import date

CENTS_A_DAY = 20
MOST_FOR_ONE_BOOK = 500


def fine(due: date, today: date) -> int:
    days_late = max(0, (today - due).days)
    return min(days_late * CENTS_A_DAY, MOST_FOR_ONE_BOOK)


def late_fines(loans: list[tuple[str, date]], today: date) -> int:
    total = 0
    for _, due in loans:
        total += fine(due, today)
    return total


if __name__ == "__main__":
    loans = [("The Harbor", date(2027, 3, 22)), ("Winter Bread", date(2027, 2, 1))]
    print(late_fines(loans, date(2027, 3, 29)), "cents")
