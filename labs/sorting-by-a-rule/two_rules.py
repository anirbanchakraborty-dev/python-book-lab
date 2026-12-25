books = [
    ("Rome", "history"),
    ("Soups", "cooking"),
    ("Egypt", "history"),
    ("Bread", "cooking"),
    ("Clay", "art"),
]

print(("cooking", "Bread") < ("cooking", "Soups") < ("history", "Egypt"))
for title, shelf in sorted(books, key=lambda book: (book[1], book[0])):
    print(f"{shelf:<9}{title}")
