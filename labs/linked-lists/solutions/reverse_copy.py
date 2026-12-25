"""Makes a reversed copy, and leaves the first list as it was."""

from linked_list import LinkedList


def reversed_copy(songs):
    """Put each item in front of a new list."""
    copy = LinkedList()
    node = songs.first
    while node is not None:
        copy.add_first(node.item)
        node = node.next
    return copy


songs = LinkedList(["Rain", "Lamp", "Home"])
print(reversed_copy(songs))
print(songs)
print(reversed_copy(reversed_copy(songs)))
