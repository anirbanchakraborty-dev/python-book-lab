"""A small property, without a setter, written as a descriptor."""


class OwnProperty:
    def __init__(self, function):
        self.function = function

    def __set_name__(self, owner, name):
        self.name = name

    def __get__(self, thing, owner):
        return self.function(thing)

    def __set__(self, thing, value):
        raise AttributeError(f"{self.name} cannot be set")


class Garden:
    def __init__(self, width, length):
        self.width = width
        self.length = length

    @OwnProperty
    def area(self):
        return self.width * self.length


garden = Garden(4, 5)
print(garden.area)
garden.width = 10
print(garden.area)
try:
    garden.area = 7
except AttributeError as error:
    print("AttributeError:", error)
