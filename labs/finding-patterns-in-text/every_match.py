import re

DATE = re.compile(r"\d{4}-\d{2}-\d{2}")

with open("notes.txt", encoding="utf-8") as file:
    for number, line in enumerate(file, start=1):
        for found in DATE.finditer(line):
            print(f"line {number}, place {found.start()}: {found.group()}")
