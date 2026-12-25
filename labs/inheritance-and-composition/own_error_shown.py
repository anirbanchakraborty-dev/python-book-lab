class NotEnoughMoney(ValueError):
    """More was asked for than an account holds."""


def pay(balance, price):
    """Return what is left after a payment."""
    if price > balance:
        raise NotEnoughMoney(f"{price - balance} more is needed")
    return balance - price


print("Left:", pay(20, 12))
print("Left:", pay(20, 45))
