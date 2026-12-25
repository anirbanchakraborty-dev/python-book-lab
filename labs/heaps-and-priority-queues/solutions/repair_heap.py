"""Finds the places where a heap is broken, and repairs it."""

from heap import Heap, draw


def broken_places(items):
    """Return each place whose item is smaller than the one above it."""
    places = []
    for place in range(1, len(items)):
        if items[place] < items[(place - 1) // 2]:
            places.append(place)
    return places


heap = Heap([10, 30, 20, 50, 40, 60, 25])
print("broken places:", broken_places(heap.items))
heap.items[0] = 45  # changed behind the back of the heap
print(draw(heap.items))
print("broken places:", broken_places(heap.items))
heap.sink(0)
print(draw(heap.items))
print("broken places:", broken_places(heap.items))

print()
heap.items = [45, 30, 20, 5, 40, 60, 25]
print(heap.items, "broken places:", broken_places(heap.items))
for place in range(len(heap) // 2 - 1, -1, -1):
    heap.sink(place)
print(heap.items, "broken places:", broken_places(heap.items))
