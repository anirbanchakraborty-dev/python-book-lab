"""A property comes before the object's own names."""


class Room:
    def __init__(self, celsius):
        self.celsius = celsius

    @property
    def fahrenheit(self):
        print("  (worked out now)")
        return self.celsius * 9 / 5 + 32

    @fahrenheit.setter
    def fahrenheit(self, value):
        print("  (turned into Celsius)")
        self.celsius = (value - 32) * 5 / 9


room = Room(20)
print("reads", room.fahrenheit)
room.fahrenheit = 50
print("celsius is", room.celsius)
print("the object holds only", vars(room))

vars(room)["fahrenheit"] = "a note"
print("the object now holds", vars(room))
print("the property still wins:", room.fahrenheit)
