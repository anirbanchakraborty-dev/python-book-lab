DELIVERY = 5


def with_delivery(price):
    """Return a price with delivery added."""
    return price + DELIVERY


print(with_delivery(20))
print(with_delivery(42))
