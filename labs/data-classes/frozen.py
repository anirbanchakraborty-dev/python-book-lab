from dataclasses import FrozenInstanceError, dataclass, replace


@dataclass(frozen=True)
class Place:
    """A place on a map, which stays where it is."""

    name: str
    column: int
    row: int


harbor = Place("Harbor", 4, 7)
try:
    harbor.row = 8
except FrozenInstanceError as error:
    print("FrozenInstanceError:", error)
print(harbor)

visits = {harbor: 3}
print(visits[Place("Harbor", 4, 7)])

moved = replace(harbor, row=8)
print(moved)
print(harbor)
