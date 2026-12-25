import math

type Shape = tuple[str, float] | tuple[str, float, float]


def area(shape: Shape) -> float:
    """Return the area of a shape such as ("circle", 2)."""
    match shape:
        case ("circle", radius):
            return math.pi * radius**2
        case ("square", side):
            return side**2
        case ("rectangle", width, height) if width > 0 and height > 0:
            return width * height
        case _:
            raise ValueError(f"{shape} is not a shape")


shapes: list[Shape] = [
    ("circle", 2),
    ("square", 3),
    ("rectangle", 4, 2.5),
    ("rectangle", 4, -1),
    ("star", 5),
]
for shape in shapes:
    try:
        print(f"{shape[0]:<10}{area(shape):6.2f}")
    except ValueError as error:
        print("Refused:", error)
