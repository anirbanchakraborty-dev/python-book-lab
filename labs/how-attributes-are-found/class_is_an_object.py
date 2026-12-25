"""A class is itself an object, and type makes it."""


class Cup:
    size = 250

    def describe(self):
        return f"{self.size} ml"


print("type of a cup:", type(Cup()).__name__)
print("type of the class:", type(Cup).__name__)


def describe(self):
    return f"{self.size} ml"


Mug = type("Mug", (), {"size": 350, "describe": describe})
print("made by a call to type:", Mug.__name__, Mug().describe())

Travel = type("Travel", (Mug,), {"lid": True})
print("with a parent class:", Travel().describe(), Travel.lid)
