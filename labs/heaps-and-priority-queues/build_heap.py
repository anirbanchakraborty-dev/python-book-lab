"""Turns a list into a heap in place, from the middle back to the top."""

from heap import Heap, draw

heap = Heap()
heap.items = [70, 60, 50, 40, 30, 20, 10]
print(draw(heap.items))
for place in range(len(heap) // 2 - 1, -1, -1):
    item = heap.items[place]
    heap.sink(place)
    print(f"{item} sinks from place {place}: {heap.items}")
print(draw(heap.items))

print()
print("comparisons for numbers that start with the largest")
print(f"{'items':>6} {'add each':>9} {'in place':>9}")
for size in [7, 100, 1000]:
    numbers = list(range(size, 0, -1))
    one_by_one = Heap(numbers)
    in_place = Heap()
    in_place.items = numbers
    for place in range(size // 2 - 1, -1, -1):
        in_place.sink(place)
    print(f"{size:>6,} {one_by_one.compared:>9,} {in_place.compared:>9,}")
