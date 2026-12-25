"""Counts the nodes of a linked list, with a loop and with recursion."""

from linked_list import LinkedList


def count(songs):
    """Follow the arrows to the end and count the nodes."""
    number = 0
    node = songs.first
    while node is not None:
        number = number + 1
        node = node.next
    return number


def count_from(node):
    """Return how many nodes there are from this one to the end."""
    if node is None:
        return 0
    return 1 + count_from(node.next)


for titles in [[], ["Rain"], ["Rain", "Lamp", "Home"]]:
    songs = LinkedList(titles)
    print(count(songs), count_from(songs.first), songs)
