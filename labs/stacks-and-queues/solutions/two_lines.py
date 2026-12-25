"""Serves two lines in turn, and never waits for a line that is empty."""

from collections import deque


def serve(left, right):
    """Return the names in the order in which they are served."""
    turn, other = deque(left), deque(right)
    served = []
    while turn or other:
        if turn:
            served.append(turn.popleft())
        turn, other = other, turn
    return served


print(serve(["Anna", "Omar", "Leo", "Maya"], ["Rosa", "Ivan"]))
print(serve([], ["Rosa", "Ivan"]))
print(serve([], []))
