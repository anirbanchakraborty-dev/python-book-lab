"""Lists every way from the school to the harbor that visits no place twice."""

roads = {
    "School": ["Market", "Park"],
    "Market": ["School", "Park", "Station"],
    "Park": ["School", "Market", "Harbor"],
    "Station": ["Market", "Harbor"],
    "Harbor": ["Park", "Station"],
}


def routes(path):
    if path[-1] == "Harbor":
        return [path]
    found = []
    for place in roads[path[-1]]:
        if place not in path:
            found.extend(routes([*path, place]))
    return found


for path in sorted(routes(["School"]), key=len):
    print(len(path) - 1, "roads:", ", ".join(path))
