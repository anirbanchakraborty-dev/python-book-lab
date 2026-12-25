import csv
from decimal import Decimal

total = Decimal("0")
with open("clean.csv", encoding="utf-8", newline="") as file:
    for row in csv.DictReader(file):
        total += Decimal(row["amount"])

print("Total:", total)
