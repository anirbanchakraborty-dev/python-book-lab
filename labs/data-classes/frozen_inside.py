from dataclasses import dataclass


@dataclass(frozen=True)
class Route:
    """A bus route with the names of its stops."""

    name: str
    stops: list[str]


bus = Route("Bus 4", ["Market", "Harbor"])
bus.stops.append("Hospital")
print(bus)

try:
    print({bus})
except TypeError as error:
    print("TypeError:", error)
