"""Finds the best route between two towns."""

from collections.abc import Callable
from heapq import heappop, heappush

from errors import NoWay, SamePlace
from models import Road, Route
from road_map import RoadMap

Cost = Callable[[Road], float]


def by_km(road: Road) -> float:
    """Make the best route the shortest one."""
    return road.km


def by_minutes(road: Road) -> float:
    """Make the best route the quickest one."""
    return road.minutes


def find_route(road_map: RoadMap, start: str, goal: str, cost: Cost) -> Route:
    """Return the route with the smallest cost, or raise a RouteError."""
    road_map.roads_from(start)
    road_map.roads_from(goal)
    if start == goal:
        raise SamePlace(f"The journey starts and ends in {start}")
    best: dict[str, float] = {start: 0}
    came_by: dict[str, Road] = {}
    finished: set[str] = set()
    queue: list[tuple[float, str]] = [(0, start)]
    while queue:
        so_far, town = heappop(queue)
        if town == goal:
            return walk_back(came_by, start, goal)
        if town in finished:
            continue
        finished.add(town)
        for road in road_map.roads_from(town):
            total = so_far + cost(road)
            if road.end not in best or total < best[road.end]:
                best[road.end] = total
                came_by[road.end] = road
                heappush(queue, (total, road.end))
    raise NoWay(f"No roads lead from {start} to {goal}")


def walk_back(came_by: dict[str, Road], start: str, goal: str) -> Route:
    """Follow the roads from the goal to the start, and turn them round."""
    roads = []
    town = goal
    while town != start:
        roads.append(came_by[town])
        town = came_by[town].start
    roads.reverse()
    return Route(roads)
