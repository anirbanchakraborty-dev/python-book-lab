import csv
import sys
from collections import defaultdict
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path

COLUMNS = ["date", "category", "amount"]


def read_row(row):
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


def read_expenses(name):
    """Return the good rows of a file and a message for each bad one."""
    expenses, problems = [], []
    with open(name, encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        for column in COLUMNS:
            if column not in (reader.fieldnames or []):
                raise ValueError(f"{name} has no column called {column}")
        for row in reader:
            try:
                expenses.append(read_row(row))
            except ValueError as error:
                problems.append(f"line {reader.line_num}: {error}")
    return expenses, problems


def category_of(expense):
    """Return the category of an expense."""
    return expense["category"]


def month_of(expense):
    """Return the month of an expense as text, such as 2027-01."""
    return f"{expense['date']:%Y-%m}"


def add_by(expenses, key):
    """Return the total amount for each value that key() gives."""
    totals = defaultdict(Decimal)
    for expense in expenses:
        totals[key(expense)] += expense["amount"]
    return dict(totals)


def table(title, pairs):
    """Return a title and one line for each name and amount."""
    return [title] + [f"  {name:<12}{amount:>10.2f}" for name, amount in pairs]


def report(expenses, problems):
    """Return the whole report as text."""
    categories = add_by(expenses, category_of)
    months = add_by(expenses, month_of)
    total = sum((expense["amount"] for expense in expenses), Decimal("0"))

    largest_first = sorted(categories.items(), key=lambda pair: (-pair[1], pair[0]))
    lines = table("By category", largest_first)
    lines += table("By month", sorted(months.items()))
    lines += table("In all", [("total", total)])
    lines.append(f"Rows added: {len(expenses)}. Rows left out: {len(problems)}.")
    lines += [f"  {problem}" for problem in problems]
    return "\n".join(lines) + "\n"


def main():
    """Read the file the command line names, then print and save its report."""
    if len(sys.argv) != 2:
        print("Usage: python3 expense_report.py FILE.csv", file=sys.stderr)
        sys.exit(1)
    try:
        expenses, problems = read_expenses(sys.argv[1])
    except FileNotFoundError:
        print(f"There is no file called {sys.argv[1]}.", file=sys.stderr)
        sys.exit(1)
    except ValueError as error:
        print(error, file=sys.stderr)
        sys.exit(1)
    text = report(expenses, problems)
    print(text, end="")
    Path("report.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
