import csv

visitors = [
    {"name": "Mira", "town": "Harbor End", "age": 34},
    {"name": "Omar", "town": "Lowfield, North", "age": 9},
]

with open("visitors.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["name", "town", "age"])
    writer.writeheader()
    writer.writerows(visitors)

with open("visitors.csv", encoding="utf-8") as file:
    print(file.read(), end="")
