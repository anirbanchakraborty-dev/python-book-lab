"""Decorates two classes: one is written down, both can be printed."""

shapes = {}


def listed(cls):
    """Write the class down by its name, and give it back unchanged."""
    shapes[cls.__name__.lower()] = cls
    return cls


def printable(cls):
    """Add a __repr__ that shows every value of the object."""

    def show(self):
        values = [f"{name}={value!r}" for name, value in vars(self).items()]
        return f"{cls.__name__}({', '.join(values)})"

    cls.__repr__ = show
    return cls


@listed
@printable
class Square:
    def __init__(self, side):
        self.side = side


@listed
@printable
class Circle:
    def __init__(self, radius):
        self.radius = radius


print(Square(3), Circle(2))
print(list(shapes))
print(shapes["circle"](5))
