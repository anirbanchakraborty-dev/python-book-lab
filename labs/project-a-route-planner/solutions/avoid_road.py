"""Extension: finds the best route that keeps off some roads."""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from directions import directions  # noqa: E402
from errors import RouteError  # noqa: E402
from models import Road  # noqa: E402
from planner import by_km, find_route  # noqa: E402
from road_map import RoadMap  # noqa: E402
from storage import read_roads  # noqa: E402


def without(roads: list[Road], avoided: set[str]) -> list[Road]:
    """Return the roads whose name is not avoided. Refuse an unknown name."""
    unknown = avoided - {road.name for road in roads}
    if unknown:
        raise RouteError(f"No road is called {', '.join(sorted(unknown))}")
    return [road for road in roads if road.name not in avoided]


def main(arguments: list[str]) -> int:
    """Print the shortest route that avoids the roads named after the towns."""
    if len(arguments) < 4:
        print(
            "Usage: python3 avoid_road.py MAP.csv START GOAL ROAD...", file=sys.stderr
        )
        return 1
    name, start, goal, *avoided = arguments
    try:
        roads = without(read_roads(name), set(avoided))
        print("\n".join(directions(find_route(RoadMap(roads), start, goal, by_km))))
    except RouteError as error:
        print("Refused:", error, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
