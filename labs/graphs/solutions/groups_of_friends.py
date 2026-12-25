"""Finds the separate groups in a list of friendships."""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from stations import add_station, build  # noqa: E402

FRIENDS = [
    ("Anna", "Omar"),
    ("Mei", "Leo"),
    ("Omar", "Sofia"),
    ("Sofia", "Anna"),
    ("Leo", "Ravi"),
]


def groups(graph):
    """Return a list of groups, each a list of names."""
    seen = set()
    found = []
    for person in graph:
        if person in seen:
            continue
        group = []
        seen.add(person)
        stack = [person]
        while stack:
            name = stack.pop()
            group.append(name)
            for friend in graph[name]:
                if friend not in seen:
                    seen.add(friend)
                    stack.append(friend)
        found.append(group)
    return found


graph = build(FRIENDS)
add_station(graph, "Nora")
for group in groups(graph):
    print(len(group), "in a group:", ", ".join(sorted(group)))
