import csv

with open("purchases.csv", encoding="utf-8", newline="") as file:
    quantities = [row["quantity"] for row in csv.DictReader(file)]

print(quantities)
print("Things bought:", sum(quantities))
