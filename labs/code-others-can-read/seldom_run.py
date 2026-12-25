def price(age: int) -> int:
    """Return the price of a ticket for an age."""
    if age < 0:
        print("An age cannot be", aeg)
        return 0
    if age < 18:
        return 4
    return 9


print(price(12), price(40))
