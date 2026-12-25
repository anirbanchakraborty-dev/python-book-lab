"""Reverses a list and prints both parts of it after each arrow is turned."""

from linked_list import LinkedList


def chain(node):
    """Return the items from a node to the end as text."""
    text = ""
    while node is not None:
        text = text + node.item + " -> "
        node = node.next
    return text + "end"


songs = LinkedList(["Rain", "Coast", "Lamp", "Home"])
before = None
node = songs.first
print(f"{'turned':38} still to do")
print(f"{chain(before):38} {chain(node)}")
while node is not None:
    after = node.next  # saved, because the next line moves this arrow
    node.next = before
    before = node
    node = after
    print(f"{chain(before):38} {chain(node)}")
songs.first = before
print(songs)
