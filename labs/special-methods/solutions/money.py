class Money:
    """An amount in cents of one currency."""

    def __init__(self, cents, currency):
        self.cents = cents
        self.currency = currency

    def __str__(self):
        return f"{self.cents // 100}.{self.cents % 100:02} {self.currency}"

    def __add__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        if self.currency != other.currency:
            raise ValueError(f"cannot add {other.currency} to {self.currency}")
        return Money(self.cents + other.cents, self.currency)


bread = Money(320, "EUR")
soup = Money(495, "EUR")
print(bread + soup)

try:
    print(bread + Money(100, "USD"))
except ValueError as error:
    print("Refused:", error)

try:
    print(bread + 100)
except TypeError as error:
    print("Refused:", error)
