"""Uses heapq, which works on a plain list."""

import heapq

numbers = [50, 30, 20, 10, 40, 60, 25]
heapq.heapify(numbers)
print("heapify: ", numbers)
heapq.heappush(numbers, 15)
print("push 15: ", numbers)
print("pop:     ", heapq.heappop(numbers), numbers)
print("smallest:", numbers[0])
print("three smallest:", heapq.nsmallest(3, numbers))
print("three largest: ", heapq.nlargest(3, numbers))

taken = []
while numbers:
    taken.append(heapq.heappop(numbers))
print("taken one by one:", taken)
