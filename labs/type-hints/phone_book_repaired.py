def find_number(book: dict[str, str], name: str) -> str | None:
    """Return the number of a person, or None if the book has no such name."""
    return book.get(name)


numbers = {"Anna": "555 0142", "Mei": "555 0178"}
for name in ["Anna", "Omar"]:
    number = find_number(numbers, name)
    if number is None:
        print("There is no number for " + name)
    else:
        print("Call " + number)
