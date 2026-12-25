import csv

with open("purchases.csv", encoding="utf-8", newline="") as file:
    for row in csv.DictReader(file):
        print(row["Price"])
