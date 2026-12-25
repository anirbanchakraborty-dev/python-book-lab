import csv

total = ""
with open("purchases.csv", encoding="utf-8", newline="") as file:
    for row in csv.DictReader(file):
        total += row["quantity"]

print("Things bought:", total)
