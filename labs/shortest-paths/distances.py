"""Finds the shortest way from one town to every other with a priority queue."""

from heapq import heappop, heappush

from towns import ROADS, build


def distances(towns, start):
    """Return the distance to each town, and the town each is reached from."""
    best = {start: 0}
    came_from = {start: None}
    finished = set()
    queue = [(0, start)]
    while queue:
        distance, town = heappop(queue)
        if town in finished:
            continue
        finished.add(town)
        for neighbor, length in towns[town]:
            longer = distance + length
            if neighbor not in finished and (
                neighbor not in best or longer < best[neighbor]
            ):
                best[neighbor] = longer
                came_from[neighbor] = town
                heappush(queue, (longer, neighbor))
    return best, came_from


def walk_back(came_from, goal):
    """Follow the arrows from the goal to the start, and turn them round."""
    path = []
    town = goal
    while town is not None:
        path.append(town)
        town = came_from[town]
    path.reverse()
    return path


if __name__ == "__main__":
    best, came_from = distances(build(ROADS), "Alder")
    for town in sorted(best):
        print(f"{town}: {best[town]} km, {' > '.join(walk_back(came_from, town))}")
