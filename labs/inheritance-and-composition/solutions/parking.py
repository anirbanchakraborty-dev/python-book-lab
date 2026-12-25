class ParkingError(Exception):
    """Anything that a car park refuses."""


class ParkFull(ParkingError):
    """Every place is taken."""


class NotParked(ParkingError):
    """The car is not in the car park."""


class CarPark:
    """A car park with a fixed number of places."""

    def __init__(self, places):
        self.places = places
        self._cars = set()

    def enter(self, plate):
        """Let a car in, if there is a place."""
        if len(self._cars) == self.places:
            raise ParkFull(f"no place for {plate}")
        self._cars.add(plate)

    def leave(self, plate):
        """Let a car out."""
        if plate not in self._cars:
            raise NotParked(f"{plate} is not here")
        self._cars.remove(plate)


park = CarPark(2)
moves = [
    (park.enter, "KM 482"),
    (park.enter, "TR 119"),
    (park.enter, "LO 700"),
    (park.leave, "LO 700"),
    (park.leave, "TR 119"),
    (park.enter, "LO 700"),
]
for move, plate in moves:
    try:
        move(plate)
        print("Done:", plate)
    except ParkingError as error:
        print(f"{type(error).__name__}: {error}")
