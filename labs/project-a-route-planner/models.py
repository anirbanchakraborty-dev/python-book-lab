"""The records of a route planner."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Road:
    """A road from one town to the next, which can be driven both ways."""

    name: str
    start: str
    end: str
    km: float
    minutes: float

    def turned(self) -> "Road":
        """Return the same road driven the other way."""
        return Road(self.name, self.end, self.start, self.km, self.minutes)


@dataclass(frozen=True)
class Route:
    """The roads of a journey in the order in which they are driven."""

    roads: list[Road]

    @property
    def km(self) -> float:
        return sum(road.km for road in self.roads)

    @property
    def minutes(self) -> float:
        return sum(road.minutes for road in self.roads)

    @property
    def towns(self) -> list[str]:
        """Return every town on the way, the first and the last included."""
        return [self.roads[0].start, *(road.end for road in self.roads)]
