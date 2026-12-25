import csv
from decimal import Decimal, InvalidOperation

total = Decimal("0")
with open("stall.csv", encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)
    for row in reader:
        try:
            total += Decimal(row["price"])
        except InvalidOperation:
            print(f"line {reader.line_num}: {row['price']} is not a price")

print("Total:", total)
