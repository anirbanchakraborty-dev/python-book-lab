def with_tax(price: float, percent: float) -> float:
    """Return a price with the tax added."""
    if price < 0:
        raise ValueError(f"a price cannot be {price}")
    return price * (100 + percent) / 100
