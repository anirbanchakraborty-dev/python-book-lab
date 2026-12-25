"""Joins two linked lists by moving a single arrow."""

from linked_list import LinkedList


def join(first, second):
    """Hang the nodes of the second list behind the first list."""
    if first.first is None:
        first.first = second.first
    else:
        node = first.first
        while node.next is not None:
            node = node.next
        node.next = second.first
    second.first = None  # the nodes now belong to one list only


morning = LinkedList(["Rain", "Lamp"])
evening = LinkedList(["Home", "Kite"])
join(morning, evening)
print(morning)
print("evening:", evening)

empty = LinkedList()
join(empty, morning)
print(empty)
