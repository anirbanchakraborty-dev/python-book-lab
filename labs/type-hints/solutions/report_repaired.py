import csv
import sys
from collections import defaultdict
from collections.abc import Callable
from datetime import date
from decimal import Decimal, InvalidOperation
from typing import TypedDict

COLUMNS = ["date", "category", "amount"]


class Expense(TypedDict):
    """One row of the file, with real values."""

    date: date
    category: str
    amount: Decimal


def read_row(row: dict[str, str]) -> Expense:
    """Return a row with real values, or raise ValueError saying what is wrong."""
    for column in COLUMNS:
        if not row[column]:
            raise ValueError(f"there is no {column}")
    try:
        day = date.fromisoformat(row["date"])
    except ValueError:
        raise ValueError(f"{row['date']} is not a date") from None
    try:
        amount = Decimal(row["amount"])
    except InvalidOperation:
        raise ValueError(f"{row['amount']} is not an amount") from None
    if not amount.is_finite() or amount <= 0:
        raise ValueError(f"{row['amount']} is not above zero")
    return {"date": day, "category": row["category"].lower(), "amount": amount}


def read_expenses(name: str) -> tuple[list[Expense], list[str]]:
    """Return the good rows of a file and a message for each bad one."""
    expenses: list[Expense] = []
    problems: list[str] = []
    with open(name, encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            try:
                expenses.append(read_row(row))
            except ValueError as error:
                problems.append(f"line {reader.line_num}: {error}")
    return expenses, problems


def category_of(expense: Expense) -> str:
    """Return the category of an expense."""
    return expense["category"]


def month_of(expense: Expense) -> str:
    """Return the month of an expense as text, such as 2027-01."""
    return f"{expense['date']:%Y-%m}"


def add_by(
    expenses: list[Expense], key: Callable[[Expense], str]
) -> dict[str, Decimal]:
    """Return the total amount for each value that key() gives."""
    totals: dict[str, Decimal] = defaultdict(Decimal)
    for expense in expenses:
        totals[key(expense)] += expense["amount"]
    return dict(totals)


def main() -> None:
    """Print the totals of the file that the command line names."""
    expenses, problems = read_expenses(sys.argv[1])
    for key in [category_of, month_of]:
        for name, amount in sorted(add_by(expenses, key).items()):
            print(f"  {name:<12}{amount:>10.2f}")
    print(f"Rows added: {len(expenses)}. Rows left out: {len(problems)}.")


if __name__ == "__main__":
    main()
