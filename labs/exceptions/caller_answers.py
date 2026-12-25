def with_tax(price, percent):
    """Return a price with tax added, for a price of zero or more."""
    if price < 0:
        raise ValueError(f"a price cannot be {price}")
    return price * (1 + percent / 100)


for price in [50, -50, 80]:
    try:
        print(f"{price} becomes {with_tax(price, 20):.2f}")
    except ValueError as error:
        print(f"Left out: {error}")
