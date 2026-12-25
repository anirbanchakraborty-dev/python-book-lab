def add_tax(price):
    """Return a price with a tenth added."""
    print("        enter add_tax: price", price)
    tax = price // 10
    print("        leave add_tax: tax", tax, "returns", price + tax)
    return price + tax


def order_price(price, count):
    """Return what several of one thing cost, with tax."""
    print("    enter order_price: price", price, "count", count)
    before_tax = price * count
    result = add_tax(before_tax)
    print("    leave order_price: before_tax", before_tax, "returns", result)
    return result


def print_order(name, price, count):
    """Print one line of an order."""
    print("enter print_order: name", name, "price", price, "count", count)
    total = order_price(price, count)
    print(name, total)
    print("leave print_order: total", total)


print_order("Tea", 4, 5)
print("done")
