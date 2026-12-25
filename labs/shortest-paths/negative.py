"""Gives the method a link with a negative length, which it cannot handle."""

from distances import distances, walk_back
from towns import build_one_way

# Points paid on a board game's map. The path from Cave to Bridge pays 4 back.
PATHS = [
    ("Start", "Bridge", 2),
    ("Start", "Cave", 5),
    ("Cave", "Bridge", -4),
    ("Bridge", "Tower", 3),
]


def every_way(places, place, goal, so_far):
    """Return each way to the goal with its cost, by trying them all."""
    if place == goal:
        return [(0, so_far)]
    ways = []
    for neighbor, cost in places[place]:
        if neighbor not in so_far:
            for rest, path in every_way(places, neighbor, goal, [*so_far, neighbor]):
                ways.append((cost + rest, path))
    return ways


places = build_one_way(PATHS)
best, came_from = distances(places, "Start")
print(f"the method says: {best['Tower']}, {' > '.join(walk_back(came_from, 'Tower'))}")
print("every way tried:")
for cost, path in sorted(every_way(places, "Start", "Tower", ["Start"])):
    print(f"  {cost}, {' > '.join(path)}")
