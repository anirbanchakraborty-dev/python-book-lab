def fare(age: int) -> int:
    """Return the price of a bus ticket for an age."""
    if age < 6:
        return 0
    if age <= 18:
        return 4
    if age < 65:
        return 9
    return 6
