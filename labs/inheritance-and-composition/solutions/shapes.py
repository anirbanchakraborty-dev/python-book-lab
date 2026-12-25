import math


class Rectangle:
    """A rectangle with a width and a height."""

    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        """Return the area."""
        return self.width * self.height


class Square(Rectangle):
    """A rectangle whose sides are all the same."""

    def __init__(self, side):
        super().__init__(side, side)


class Circle:
    """A circle, which is not a kind of rectangle."""

    def __init__(self, radius):
        self.radius = radius

    def area(self):
        """Return the area."""
        return math.pi * self.radius**2


shapes = [Rectangle(4, 2.5), Square(3), Circle(1)]
for shape in shapes:
    print(f"{type(shape).__name__:<10}{shape.area():6.2f}")
print(f"{'In all':<10}{sum(shape.area() for shape in shapes):6.2f}")
