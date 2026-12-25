from enum import Enum


class Size(Enum):
    """The sizes of a cup of tea."""

    SMALL = "small"
    MEDIUM = "medium"
    LARGE = "large"


PRICES = {Size.SMALL: 3, Size.MEDIUM: 4, Size.LARGE: 5}

cup = Size.SMALL
print(cup)
print(repr(cup))
print(cup.name, cup.value)
print(PRICES[cup])

for size in Size:
    print(size.value, PRICES[size])
print(len(Size))

print(Size("large"))
print(Size("large") is Size.LARGE)
print(Size.LARGE == "large")
