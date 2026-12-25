"""Merges sorted lists with a heap that holds one item of each list."""

import heapq


def merge(lists, shown=False):
    """Return all items in order. Each list must be sorted already."""
    heap = []
    for number, items in enumerate(lists):
        if items:
            heapq.heappush(heap, (items[0], number, 0))
    merged = []
    while heap:
        if shown:
            print("  first items:", sorted(entry[0] for entry in heap))
        item, number, place = heapq.heappop(heap)
        merged.append(item)
        if place + 1 < len(lists[number]):
            heapq.heappush(heap, (lists[number][place + 1], number, place + 1))
    return merged


times = [[58, 64, 71], [55, 80], [], [60, 61, 62]]
print(merge(times, shown=True))
print("same as heapq.merge:", merge(times) == list(heapq.merge(*times)))
print(merge([]), merge([[], [3]]))
