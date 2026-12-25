import re

with open("notes.txt", encoding="utf-8") as file:
    text = file.read()

print(re.findall(r"\d\d\d\d-\d\d-\d\d", text))
