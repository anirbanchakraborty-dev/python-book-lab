"""Checks the route planner on the map that was worked out on paper."""

import pytest

from planner import by_km, by_minutes, find_route
from road_map import RoadMap
from storage import read_roads


SIX_TOWNS = RoadMap(read_roads("six_towns.csv"))


def test_shortest_route():
    route = find_route(SIX_TOWNS, "Alder", "Fern", by_km)
    assert route.towns == ["Alder", "Cedar", "Birch", "Dell", "Fern"]
    assert route.km == 14


def test_quickest_route():
    route = find_route(SIX_TOWNS, "Alder", "Fern", by_minutes)
    assert route.towns == ["Alder", "Birch", "Dell", "Fern"]
    assert route.minutes == 15


@pytest.mark.parametrize(
    ("goal", "km"),
    [("Cedar", 3), ("Birch", 5), ("Dell", 9), ("Elm", 12), ("Fern", 14)],
)
def test_every_distance_from_alder(goal, km):
    assert find_route(SIX_TOWNS, "Alder", goal, by_km).km == km
