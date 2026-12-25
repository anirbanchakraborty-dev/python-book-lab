def price_with_tax(price: float, percent: float = 20) -> float:
    """Return a price with tax added."""
    return price * (1 + percent / 100)


people: int = 4
print(price_with_tax(50) * people)
print(price_with_tax.__annotations__)
