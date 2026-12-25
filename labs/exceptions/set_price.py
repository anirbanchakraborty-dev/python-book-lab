def with_tax(price, percent):
    """Return a price with tax added, for a price of zero or more."""
    if price < 0:
        raise ValueError(f"a price cannot be {price}")
    return price * (1 + percent / 100)


print(with_tax(50, 20))
print(with_tax(-50, 20))
