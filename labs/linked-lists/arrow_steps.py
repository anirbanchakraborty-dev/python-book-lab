"""Prints where every arrow points after each line of an insert and a remove."""

from linked_list import Node


def arrows(when, nodes):
    """Print one arrow for each node, whether or not the list reaches it."""
    shown = []
    for node in nodes:
        target = "end" if node.next is None else node.next.item
        shown.append(f"{node.item}->{target}")
    print(f"{when:28}", "  ".join(shown))


home = Node("Home")
lamp = Node("Lamp", home)
rain = Node("Rain", lamp)
coast = Node("Coast")
nodes = [rain, coast, lamp, home]

print("Coast goes between Rain and Lamp")
arrows("before", nodes)
coast.next = rain.next
arrows("coast.next = rain.next", nodes)
rain.next = coast
arrows("rain.next = coast", nodes)

print()
print("Lamp is taken out")
coast.next = lamp.next
arrows("coast.next = lamp.next", nodes)
print("Lamp still points at Home, but nothing points at Lamp")
