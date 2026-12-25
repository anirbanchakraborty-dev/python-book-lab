"""Takes the largest number first with the functions new in Python 3.14."""

import heapq

bids = [120, 95, 140]
heapq.heapify_max(bids)
heapq.heappush_max(bids, 110)
print("stored:", bids)
while bids:
    print("highest bid:", heapq.heappop_max(bids))
