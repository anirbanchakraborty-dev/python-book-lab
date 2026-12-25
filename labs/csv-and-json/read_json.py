import json

with open("library.json", encoding="utf-8") as file:
    library = json.load(file)

print(type(library), library["open"])
print(library["books"][0]["title"])
for book in library["books"]:
    left = book["copies"] - len(book["borrowed"])
    print(f"{book['title']}: {left} of {book['copies']} on the shelf")
