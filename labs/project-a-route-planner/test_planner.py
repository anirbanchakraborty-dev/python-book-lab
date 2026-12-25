"""Checks the parts of the route planner and what it refuses."""

import random

import pytest

from directions import directions
from errors import MapDamaged, NoWay, SamePlace, UnknownTown
from main import carry_out, main
from models import Road, Route
from planner import by_km, find_route
from road_map import RoadMap
from storage import read_roads

HEAD = "road,from,to,km,minutes\n"


def test_road_can_be_driven_both_ways():
    road_map = RoadMap([Road("Mill Road", "Alder", "Cedar", 3, 5)])
    assert find_route(road_map, "Cedar", "Alder", by_km).towns == ["Cedar", "Alder"]


def test_same_road_is_named_once():
    first = Road("Highway 1", "Alder", "Birch", 7, 6)
    second = Road("Highway 1", "Birch", "Dell", 4, 3)
    assert directions(Route([first, second])) == [
        "Start in Alder.",
        "Take Highway 1 to Dell, 11 km.",
        "In all 11 km, 9 minutes.",
    ]


@pytest.mark.parametrize(
    ("start", "goal", "error"),
    [
        ("Alder", "Paris", UnknownTown),
        ("Paris", "Alder", UnknownTown),
        ("Alder", "Alder", SamePlace),
        ("Alder", "Isle", NoWay),
    ],
)
def test_refused_journeys(start, goal, error):
    roads = [Road("Mill Road", "Alder", "Cedar", 3, 5)]
    roads.append(Road("Pier", "Isle", "Rock", 1, 2))
    with pytest.raises(error):
        find_route(RoadMap(roads), start, goal, by_km)


@pytest.mark.parametrize(
    "line",
    ["Mill Road,Alder,Cedar", "M,A,B,-3,5", "M,A,B,0,5", "M,A,B,x,5", "M,A,B,nan,5"],
)
def test_damaged_line(tmp_path, line):
    path = tmp_path / "roads.csv"
    path.write_text(HEAD + line + "\n", encoding="utf-8")
    with pytest.raises(MapDamaged, match="line 2"):
        read_roads(str(path))


def shortest_by_trying(road_map, town, goal, visited):
    """Return the length of the shortest way, by trying them all."""
    if town == goal:
        return 0
    lengths = []
    for road in road_map.roads_from(town):
        if road.end not in visited:
            rest = shortest_by_trying(road_map, road.end, goal, visited | {road.end})
            if rest is not None:
                lengths.append(road.km + rest)
    return min(lengths, default=None)


def test_against_every_way():
    chance = random.Random(71)
    for _ in range(200):
        roads = [Road("Ring", "ABCDEF"[i - 1], "ABCDEF"[i], 9, 9) for i in range(6)]
        for _ in range(5):
            start, end = chance.sample("ABCDEF", 2)
            roads.append(Road("Lane", start, end, chance.randint(1, 20), 1))
        road_map = RoadMap(roads)
        expected = shortest_by_trying(road_map, "A", "D", {"A"})
        assert find_route(road_map, "A", "D", by_km).km == expected


def test_commands():
    road_map = RoadMap(read_roads("six_towns.csv"))
    lines = carry_out(road_map, ["quickest", "Alder", "Dell"])
    assert lines is not None
    assert "Take Highway 1 to Dell, 11 km." in lines
    assert carry_out(road_map, ["fastest", "Alder", "Dell"]) is None


def test_exit_codes():
    assert main(["six_towns.csv", "shortest", "Alder", "Dell"]) == 0
    assert main(["six_towns.csv", "shortest", "Alder", "Paris"]) == 1
    assert main([]) == 1
