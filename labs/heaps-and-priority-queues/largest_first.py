"""Takes the largest number first, by storing each one with a minus sign."""

import heapq

bids = []
for bid in [120, 95, 140, 110]:
    heapq.heappush(bids, -bid)
print("stored:", bids)
while bids:
    print("highest bid:", -heapq.heappop(bids))
