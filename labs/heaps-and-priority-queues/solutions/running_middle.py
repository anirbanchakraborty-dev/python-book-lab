"""Keeps the middle of all numbers read so far, with two heaps."""

import heapq
import statistics


class RunningMiddle:
    """The smaller half in one heap, with minus signs, the larger in another."""

    def __init__(self):
        self.small = []
        self.large = []

    def add(self, number):
        """Pass a number through both heaps, so that the halves stay right."""
        heapq.heappush(self.small, -number)
        heapq.heappush(self.large, -heapq.heappop(self.small))
        if len(self.large) > len(self.small):
            heapq.heappush(self.small, -heapq.heappop(self.large))

    def middle(self):
        """Return the middle number, or the mean of the two in the middle."""
        if len(self.small) > len(self.large):
            return -self.small[0]
        return (self.large[0] - self.small[0]) / 2


middle = RunningMiddle()
seen = []
for number in [8, 3, 10, 4, 7]:
    middle.add(number)
    seen.append(number)
    small = sorted(-item for item in middle.small)
    assert middle.middle() == statistics.median(seen)
    print(number, small, sorted(middle.large), "middle", middle.middle())
