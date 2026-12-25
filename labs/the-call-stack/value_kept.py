def order_price(price, count):
    """Return what several of one thing cost."""
    before_tax = price * count
    return before_tax + before_tax // 10


kept = order_price(4, 5)
print(kept)
print(kept + 1)
