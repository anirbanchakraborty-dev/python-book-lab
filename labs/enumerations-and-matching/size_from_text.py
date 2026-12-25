from enum import Enum


class Size(Enum):
    """The sizes of a cup of tea."""

    SMALL = "small"
    LARGE = "large"


while True:
    try:
        size = Size(input("Size: ").strip().lower())
        break
    except ValueError as error:
        print(error)
        print("Choose from", ", ".join(size.value for size in Size))
print("One cup,", size.value)
