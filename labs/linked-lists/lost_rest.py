"""Moves an arrow before saving where it pointed, in two ways."""

from linked_list import LinkedList, Node


def first_items(songs, most):
    """Return at most a number of items, for a list that may never end."""
    items = []
    node = songs.first
    while node is not None and len(items) < most:
        items.append(node.item)
        node = node.next
    return items


print("Insert, with the two lines in the wrong order")
songs = LinkedList(["Rain", "Lamp", "Home"])
rain = songs.first
coast = Node("Coast")
rain.next = coast
coast.next = rain.next  # this is Coast itself by now
print(first_items(songs, 6))
print("Coast points at", coast.next.item)

print()
print("Reverse, without saving the rest")
songs = LinkedList(["Rain", "Lamp", "Home"])
before = None
node = songs.first
while node is not None:
    node.next = before
    before = node
    node = node.next  # this goes back, not on
songs.first = before
print(first_items(songs, 6))
