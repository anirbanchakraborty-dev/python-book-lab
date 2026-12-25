def price(size: str) -> int:
    """Return the price of a cup of tea."""
    if size == "small":
        return 3
    return 5


print(price("small"))
print(price("smal"))
