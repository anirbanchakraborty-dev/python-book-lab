"""The first stage: one route on a map that is written in the program."""

from models import Road
from planner import by_km, find_route
from road_map import RoadMap

road_map = RoadMap(
    [
        Road("Highway 1", "Alder", "Birch", 7, 6),
        Road("Mill Road", "Alder", "Cedar", 3, 5),
        Road("Bridge Street", "Cedar", "Birch", 2, 4),
    ]
)
route = find_route(road_map, "Alder", "Birch", by_km)
print(route.towns)
print(route.km, "km")
