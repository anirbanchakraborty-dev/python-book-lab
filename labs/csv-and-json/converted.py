import csv
from datetime import date
from decimal import Decimal


def read_purchases(name):
    """Return the rows of a purchases file, with each value in its own type."""
    with open(name, encoding="utf-8", newline="") as file:
        return [
            {
                "date": date.fromisoformat(row["date"]),
                "item": row["item"],
                "price": Decimal(row["price"]),
                "quantity": int(row["quantity"]),
            }
            for row in csv.DictReader(file)
        ]


purchases = read_purchases("purchases.csv")
print(purchases[0])
march = [row for row in purchases if row["date"].month == 3]
print(len(march), "purchases in March")
print("Dearest:", max(purchases, key=lambda row: row["price"])["item"])
