"""Stores a graph as a dictionary of lists and changes it."""

from stations import LINKS, add_link, build, remove_link


def show(graph):
    for station, neighbors in graph.items():
        print(f"  {station}: {', '.join(neighbors) or 'no links'}")


graph = {}
for first, second in LINKS[:3]:
    add_link(graph, first, second)
    print(f"after linking {first} and {second}")
    show(graph)

graph = build(LINKS)
print("the whole city")
show(graph)
print("stations:", len(graph))
print("links:", len(LINKS))
print("names in the lists:", sum(len(neighbors) for neighbors in graph.values()))

print("Is Park linked to Museum?", "Museum" in graph["Park"])
remove_link(graph, "Museum", "Park")
print("And after the link is removed?", "Museum" in graph["Park"])
