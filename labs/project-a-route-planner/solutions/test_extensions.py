"""Checks the three extensions."""

import pytest
from avoid_road import without
from errors import RouteError
from planner import by_km, find_route
from road_map import RoadMap
from several_places import round_trip, total_km
from storage import read_roads
from suggest_name import changes, suggest


def test_avoided_road_changes_the_route():
    roads = without(read_roads("six_towns.csv"), {"Bridge Street"})
    assert find_route(RoadMap(roads), "Alder", "Fern", by_km).km == 16


def test_unknown_road_is_refused():
    with pytest.raises(RouteError, match="Broadway"):
        without(read_roads("six_towns.csv"), {"Broadway"})


def test_round_trip():
    trip, tried = round_trip(
        RoadMap(read_roads("six_towns.csv")), "Alder", ["Elm", "Birch"]
    )
    assert (total_km(trip), tried) == (24, 2)
    assert trip[0].towns[0] == trip[-1].towns[-1] == "Alder"
    assert {route.towns[-1] for route in trip} == {"Elm", "Birch", "Alder"}


@pytest.mark.parametrize(
    ("first", "second", "expected"),
    [("", "", 0), ("elm", "", 3), ("elm", "fern", 3), ("dell", "bell", 1)],
)
def test_changes(first, second, expected):
    assert changes(first, second) == expected


def test_suggestion():
    assert suggest("Ceder", ["Birch", "Cedar"]) == "Cedar"
    assert suggest("Paris", ["Birch", "Cedar"]) is None
