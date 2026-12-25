"""Finds a loop with two walkers, one of which takes two steps at a time."""

from linked_list import LinkedList


def has_loop(songs, shown=False):
    """Return whether the fast walker ever meets the slow one."""
    slow = songs.first
    fast = songs.first
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
        if shown:
            print("  slow at", slow.item, "fast at", fast.item if fast else "end")
        if slow is fast:
            return True
    return False


songs = LinkedList("ABCDE")
print("loop:", has_loop(songs, shown=True))
songs.find("E").next = songs.find("C")
print("E now points at C")
print("loop:", has_loop(songs, shown=True))

print()
print("no items:", has_loop(LinkedList()), "one item:", has_loop(LinkedList("A")))
one = LinkedList("A")
one.first.next = one.first
print("one item that points at itself:", has_loop(one))
