from collections import defaultdict
from datetime import date
from decimal import Decimal

expenses = [
    {"date": date(2027, 1, 4), "category": "food", "amount": Decimal("18.35")},
    {"date": date(2027, 1, 9), "category": "travel", "amount": Decimal("42.00")},
    {"date": date(2027, 2, 17), "category": "food", "amount": Decimal("31.05")},
]


def add_by(expenses, key):
    """Return the total amount for each value that key() gives."""
    totals = defaultdict(Decimal)
    for expense in expenses:
        totals[key(expense)] += expense["amount"]
    return dict(totals)


def month_of(expense):
    """Return the month of an expense as text, such as 2027-01."""
    return f"{expense['date']:%Y-%m}"


print(add_by(expenses, lambda expense: expense["category"]))
print(add_by(expenses, month_of))
