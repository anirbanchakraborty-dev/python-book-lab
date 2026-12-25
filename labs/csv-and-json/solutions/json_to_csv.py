import csv
import json

with open("library.json", encoding="utf-8") as file:
    books = json.load(file)["books"]

with open("books.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["title", "copies", "borrowed"])
    writer.writeheader()
    for book in books:
        row = {
            "title": book["title"],
            "copies": book["copies"],
            "borrowed": ", ".join(book["borrowed"]),
        }
        writer.writerow(row)

with open("books.csv", encoding="utf-8") as file:
    print(file.read(), end="")
