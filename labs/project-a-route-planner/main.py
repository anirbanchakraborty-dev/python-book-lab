"""Finds a route on a map of roads from the command line."""

import sys

from directions import directions
from errors import RouteError
from planner import by_km, by_minutes, find_route
from road_map import RoadMap
from storage import read_roads

USAGE = """Usage: python3 main.py MAP.csv COMMAND
  towns
  shortest START GOAL
  quickest START GOAL"""


def carry_out(road_map: RoadMap, words: list[str]) -> list[str] | None:
    """Do what a command asks and return its lines, or None if it is unknown."""
    match words:
        case ["towns"]:
            return road_map.towns()
        case ["shortest", start, goal]:
            return directions(find_route(road_map, start, goal, by_km))
        case ["quickest", start, goal]:
            return directions(find_route(road_map, start, goal, by_minutes))
        case _:
            return None


def main(arguments: list[str]) -> int:
    """Carry out one command and return the exit code."""
    if len(arguments) < 2:
        print(USAGE, file=sys.stderr)
        return 1
    try:
        lines = carry_out(RoadMap(read_roads(arguments[0])), arguments[1:])
    except RouteError as error:
        print("Refused:", error, file=sys.stderr)
        return 1
    except FileNotFoundError as error:
        print(f"There is no file called {error.filename}.", file=sys.stderr)
        return 1
    if lines is None:
        print(USAGE, file=sys.stderr)
        return 1
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
