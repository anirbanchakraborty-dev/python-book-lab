"""Names the attributes with __slots__, so there is no dictionary."""


class Point:
    __slots__ = ("x", "y")

    def __init__(self, x, y):
        self.x = x
        self.y = y


point = Point(3, 4)
print(point.x, point.y)
print("has a dictionary:", hasattr(point, "__dict__"))
print("in the class, x is a", type(vars(Point)["x"]).__name__)
try:
    point.z = 5
except AttributeError:
    print("AttributeError: there is no slot for z")
