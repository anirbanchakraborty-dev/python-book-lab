def add_tax(price):
    """Return a price with a tenth added."""
    tax = price // 10
    return price + tax


def order_price(price, count):
    """Return what several of one thing cost, with tax."""
    before_tax = price * count
    return add_tax(before_tax)


def print_order(name, price, count):
    """Print one line of an order."""
    total = order_price(price, count)
    print(name, total)


print_order("Tea", 4, 5)
print("done")
