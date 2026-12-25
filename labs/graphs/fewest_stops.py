"""Finds the way with the fewest stops between two stations."""

from collections import deque

from stations import LINKS, build


def walk_back(came_from, goal):
    """Follow the arrows from the goal to the start, and turn them round."""
    path = []
    station = goal
    while station is not None:
        path.append(station)
        station = came_from[station]
    path.reverse()
    return path


def fewest_stops(graph, start, goal):
    """Return the stations of the way, or an empty list if there is none."""
    came_from = {start: None}
    waiting = deque([start])
    while waiting:
        station = waiting.popleft()
        if station == goal:
            return walk_back(came_from, goal)
        for neighbor in graph[station]:
            if neighbor not in came_from:
                came_from[neighbor] = station
                waiting.append(neighbor)
    return []


if __name__ == "__main__":
    city = build(LINKS)
    for start, goal in [
        ("Harbor", "Airport"),
        ("Market", "Market"),
        ("Harbor", "Island"),
    ]:
        path = fewest_stops(city, start, goal)
        if path:
            print(f"{' > '.join(path)}: {len(path) - 1} stops")
        else:
            print(f"there is no way from {start} to {goal}")
