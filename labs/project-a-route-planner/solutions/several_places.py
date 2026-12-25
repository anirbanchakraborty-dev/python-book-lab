"""Extension: visits several places in the best order, and returns home."""

import sys
from itertools import permutations
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from directions import directions  # noqa: E402
from errors import RouteError  # noqa: E402
from models import Route  # noqa: E402
from planner import by_km, find_route  # noqa: E402
from road_map import RoadMap  # noqa: E402
from storage import read_roads  # noqa: E402

MOST = 7


def total_km(trip: list[Route]) -> float:
    """Return the length of all the legs together."""
    return sum(route.km for route in trip)


def round_trip(
    road_map: RoadMap, home: str, places: list[str]
) -> tuple[list[Route], int]:
    """Return the legs of the shortest round trip, and the number of orders tried."""
    if len(places) > MOST:
        raise RouteError(f"No more than {MOST} places can be visited")
    legs = {}
    for start, goal in permutations([home, *places], 2):
        legs[start, goal] = find_route(road_map, start, goal, by_km)
    best: list[Route] = []
    tried = 0
    for order in permutations(places):
        tried += 1
        stops = [home, *order, home]
        trip = [legs[pair] for pair in zip(stops, stops[1:])]
        if not best or total_km(trip) < total_km(best):
            best = trip
    return best, tried


def main(arguments: list[str]) -> int:
    """Print the round trip from the first town through the others."""
    if len(arguments) < 3:
        print("Usage: python3 several_places.py MAP.csv HOME PLACE...", file=sys.stderr)
        return 1
    name, home, *places = arguments
    try:
        trip, tried = round_trip(RoadMap(read_roads(name)), home, places)
    except RouteError as error:
        print("Refused:", error, file=sys.stderr)
        return 1
    for route in trip:
        print("\n".join(directions(route)))
        print()
    print(f"The whole trip: {total_km(trip):g} km. Orders tried: {tried}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
