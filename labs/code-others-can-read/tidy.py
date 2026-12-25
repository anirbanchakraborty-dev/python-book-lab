import math


def area(width: float, height: float) -> float:
    """Return the area of a room, in square meters."""
    return width * height


rooms = {"kitchen": (4, 3), "hall": (1.5, 6), "bedroom": (3.5, 4)}
total = 0
for name, (width, height) in rooms.items():
    print(name, area(width, height))
    total += area(width, height)
print("paint for the ceiling, in tins:", math.ceil(total / 12))
