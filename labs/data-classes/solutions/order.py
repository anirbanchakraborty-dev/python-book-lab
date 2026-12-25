from dataclasses import asdict, dataclass, field
from decimal import Decimal


@dataclass(frozen=True)
class Line:
    """One line of an order."""

    item: str
    price: Decimal
    count: int = 1

    @property
    def cost(self) -> Decimal:
        """The price of all pieces on this line."""
        return self.price * self.count


@dataclass
class Order:
    """What one customer has ordered."""

    customer: str
    lines: list[Line] = field(default_factory=list)

    @property
    def total(self) -> Decimal:
        """The cost of all lines."""
        return sum((line.cost for line in self.lines), Decimal("0"))


order = Order("Mei")
print(order.total)
order.lines.append(Line("notebook", Decimal("3.20"), 3))
order.lines.append(Line("pencil", Decimal("0.85")))
for line in order.lines:
    print(f"{line.count} x {line.item:<10}{line.cost:>6}")
print("Total:", order.total)
print(asdict(order.lines[0]))
