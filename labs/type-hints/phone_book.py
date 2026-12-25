def find_number(book: dict[str, str], name: str) -> str | None:
    """Return the number of a person, or None if the book has no such name."""
    return book.get(name)


numbers = {"Anna": "555 0142", "Mei": "555 0178"}
print("Call " + find_number(numbers, "Anna"))
print("Call " + find_number(numbers, "Omar"))
