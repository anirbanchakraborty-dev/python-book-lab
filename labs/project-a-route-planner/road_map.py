"""The map: a dictionary that gives each town the roads that leave it."""

from errors import UnknownTown
from models import Road


class RoadMap:
    """Towns joined by roads."""

    def __init__(self, roads: list[Road]) -> None:
        self.leaving: dict[str, list[Road]] = {}
        for road in roads:
            self.add(road)

    def add(self, road: Road) -> None:
        """Store the road under both of its towns."""
        for one_way in (road, road.turned()):
            if one_way.start not in self.leaving:
                self.leaving[one_way.start] = []
            self.leaving[one_way.start].append(one_way)

    def towns(self) -> list[str]:
        """Return the names of all towns in order."""
        return sorted(self.leaving)

    def roads_from(self, town: str) -> list[Road]:
        """Return the roads that leave a town."""
        if town not in self.leaving:
            raise UnknownTown(f"{town} is not on the map")
        return self.leaving[town]
