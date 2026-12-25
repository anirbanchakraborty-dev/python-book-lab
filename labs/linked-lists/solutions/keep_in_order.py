"""Adds each number at its place, so that the list is always in order."""

from linked_list import LinkedList


def add_in_order(numbers, number):
    """Walk to the last smaller number, and insert behind it."""
    if numbers.first is None or number <= numbers.first.item:
        numbers.add_first(number)
        return
    node = numbers.first
    while node.next is not None and node.next.item < number:
        node = node.next
    numbers.insert_after(node, number)


finish_times = LinkedList()
for time in [64, 58, 71, 60, 58]:
    add_in_order(finish_times, time)
    print(finish_times)
