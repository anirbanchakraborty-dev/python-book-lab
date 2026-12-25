"""The links between the stations of an invented city."""

LINKS = [
    ("Harbor", "Museum"),
    ("Harbor", "Market"),
    ("Museum", "Park"),
    ("Market", "Park"),
    ("Museum", "Theater"),
    ("Park", "Hospital"),
    ("Theater", "Airport"),
    ("Hospital", "Airport"),
    ("Island", "Lighthouse"),
]


def add_station(graph, station):
    """Add a station without links, unless it is there already."""
    if station not in graph:
        graph[station] = []


def add_link(graph, first, second):
    """Link two stations, which can then be traveled both ways."""
    add_station(graph, first)
    add_station(graph, second)
    graph[first].append(second)
    graph[second].append(first)


def remove_link(graph, first, second):
    """Take away the link between two stations."""
    graph[first].remove(second)
    graph[second].remove(first)


def build(links):
    """Return the graph of a list of links."""
    graph = {}
    for first, second in links:
        add_link(graph, first, second)
    return graph
