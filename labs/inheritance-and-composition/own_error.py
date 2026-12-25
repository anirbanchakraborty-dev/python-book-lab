class NotEnoughMoney(ValueError):
    """More was asked for than an account holds."""

    def __init__(self, missing):
        super().__init__(f"{missing} more is needed")
        self.missing = missing


def pay(balance, price):
    """Return what is left after a payment."""
    if price > balance:
        raise NotEnoughMoney(price - balance)
    return balance - price


for price in [12, 45]:
    try:
        print("Left:", pay(20, price))
    except NotEnoughMoney as error:
        print("Refused:", error)
        print("Ask a friend for", error.missing)
