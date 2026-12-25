PRICES = {"tea": 2.5, "soup": 6.0}


def price_of(dish: str) -> float:
    """Return the price of one dish."""
    price = PRICES.get(dish)
    if price is None:
        breakpoint()
    return price


def line_total(line: str) -> float:
    """Return the price of a line such as 2 tea."""
    count, dish = line.split()
    return int(count) * price_of(dish)


def bill(lines: list[str]) -> float:
    """Return the price of a whole order."""
    total = 0
    for line in lines:
        total += line_total(line)
    return total


print("To pay:", bill(["2 tea", "1 soup", "3 Tea"]))
