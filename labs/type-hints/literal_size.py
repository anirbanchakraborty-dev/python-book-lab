from typing import Literal


def price(size: Literal["small", "large"]) -> int:
    """Return the price of a cup of tea."""
    if size == "small":
        return 3
    return 5


print(price("small"))
print(price("large"))
print(price("smal"))
