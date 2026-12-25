from dataclasses import dataclass, field


@dataclass
class Cup:
    """A cup that holds a drink."""

    drink: str
    spoons: int = 0
    size = "small"
    extras: list[str] = field(default_factory=list)


first = Cup("tea")
second = Cup("tea")
second.size = "large"
print(first == second)
first.extras.append("milk")
print(first == second)
print(second)
