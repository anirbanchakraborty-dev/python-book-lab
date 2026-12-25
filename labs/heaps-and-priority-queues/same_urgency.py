"""Puts two patients of the same urgency in a heap, without a number."""

import heapq


class Patient:
    """A person who waits."""

    def __init__(self, name):
        self.name = name


waiting = []
heapq.heappush(waiting, (2, Patient("Anna")))
heapq.heappush(waiting, (1, Patient("Omar")))
print(len(waiting), "patients wait")
heapq.heappush(waiting, (1, Patient("Maya")))
