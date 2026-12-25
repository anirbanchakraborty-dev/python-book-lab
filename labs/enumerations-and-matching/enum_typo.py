from enum import Enum


class Size(Enum):
    """The sizes of a cup of tea."""

    SMALL = "small"
    LARGE = "large"


print(Size.SMALL)
print(Size.SMAL)
