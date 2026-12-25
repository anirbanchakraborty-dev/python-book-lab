"""Takes the smallest item from a heap and draws the last one sinking."""

from heap import draw

items = [10, 15, 20, 30, 40, 60, 25, 50]
print(draw(items))
smallest = items[0]
last = items.pop()
items[0] = last
print(f"{smallest} is taken, and {last} fills its place: {items}")
print(draw(items))
place = 0
while 2 * place + 1 < len(items):
    child = 2 * place + 1
    if child + 1 < len(items) and items[child + 1] < items[child]:
        child = child + 1
    if items[place] <= items[child]:
        print(f"{last} is not larger than {items[child]} and stays")
        break
    print(f"the smaller one below is {items[child]}, swap {place} and {child}")
    items[place], items[child] = items[child], items[place]
    place = child
    print(draw(items))
print(items)
