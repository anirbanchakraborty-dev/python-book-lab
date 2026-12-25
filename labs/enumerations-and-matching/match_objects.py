from dataclasses import dataclass


@dataclass
class Cash:
    """Coins and notes."""

    given: int


@dataclass
class Card:
    """A bank card."""

    number: str
    blocked: bool = False


@dataclass
class Voucher:
    """A voucher for one purchase."""

    code: str
    value: int


type Payment = Cash | Card | Voucher


def pay(price: int, payment: Payment) -> str:
    """Return what the till says."""
    match payment:
        case Cash(given) if given < price:
            return f"{price - given} is missing"
        case Cash(given):
            return f"paid, {given - price} back"
        case Card(blocked=True):
            return "the card is blocked"
        case Card(number=number):
            return f"paid with the card ending in {number[-4:]}"
        case Voucher(value=value) if value >= price:
            return "paid with a voucher"
        case Voucher():
            return "the voucher is too small"


print(pay(12, Cash(20)))
print(pay(12, Cash(10)))
print(pay(12, Card("0000 1111 2222 3333")))
print(pay(12, Card("0000 1111 2222 4444", blocked=True)))
print(pay(12, Voucher("SPRING", 10)))
