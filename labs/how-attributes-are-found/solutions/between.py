"""A checked attribute that can be used for any name in any class."""


class Between:
    """Accept only values from low to high."""

    def __init__(self, low, high):
        self.low = low
        self.high = high

    def __set_name__(self, owner, name):
        self.name = name

    def __get__(self, thing, owner):
        if thing is None:  # asked of the class, not of an object
            return self
        return vars(thing)[self.name]

    def __set__(self, thing, value):
        if not self.low <= value <= self.high:
            raise ValueError(
                f"{self.name} must be from {self.low} to {self.high}, not {value}"
            )
        vars(thing)[self.name] = value


class Lamp:
    brightness = Between(0, 100)
    hours = Between(1, 24)

    def __init__(self, brightness, hours):
        self.brightness = brightness
        self.hours = hours


desk = Lamp(80, 6)
hall = Lamp(20, 24)
print(desk.brightness, hall.brightness)
try:
    desk.brightness = 120
except ValueError as error:
    print("ValueError:", error)
print("unchanged:", desk.brightness)
try:
    Lamp(50, 0)
except ValueError as error:
    print("ValueError:", error)
