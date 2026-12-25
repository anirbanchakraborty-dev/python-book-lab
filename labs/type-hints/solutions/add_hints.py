def initials(name: str) -> str:
    """Return the first letters of a name."""
    return "".join(word[0].upper() for word in name.split())


def count_words(text: str) -> dict[str, int]:
    """Return how often each word appears."""
    counts: dict[str, int] = {}
    for word in text.split():
        counts[word] = counts.get(word, 0) + 1
    return counts


def first_even(numbers: list[int]) -> int | None:
    """Return the first even number, or None if there is none."""
    for number in numbers:
        if number % 2 == 0:
            return number
    return None


def show(names: list[str], width: int = 10) -> None:
    """Print names in a column."""
    for name in names:
        print(f"{name:>{width}}")


show([initials("mei lin"), initials("omar haddad")])
print(count_words("tea and cake and tea"))
print(first_even([3, 8, 5]), first_even([3, 5]))
