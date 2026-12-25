import csv
from datetime import date
from decimal import Decimal, InvalidOperation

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


good = 0
with open("expenses.csv", encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)
    for row in reader:
        try:
            read_row(row)
        except ValueError as error:
            print(f"line {reader.line_num}: {error}")
        else:
            good += 1

print(good, "rows are good")
