"""An invented map of six towns, with the length of each road in kilometers."""

ROADS = [
    ("Alder", "Birch", 7),
    ("Alder", "Cedar", 3),
    ("Cedar", "Birch", 2),
    ("Birch", "Dell", 4),
    ("Cedar", "Dell", 8),
    ("Cedar", "Elm", 10),
    ("Dell", "Elm", 3),
    ("Dell", "Fern", 5),
    ("Elm", "Fern", 4),
]


def build(roads):
    """Return a dictionary that gives each town its neighbors and the lengths."""
    towns = {}
    for first, second, length in roads:
        for town in (first, second):
            if town not in towns:
                towns[town] = []
        towns[first].append((second, length))
        towns[second].append((first, length))
    return towns


def build_one_way(roads):
    """Return the same for roads that go only from the first to the second."""
    towns = {}
    for first, second, length in roads:
        for town in (first, second):
            if town not in towns:
                towns[town] = []
        towns[first].append((second, length))
    return towns
