"""Adds 15 to a heap and draws every step of its way up."""

from heap import draw

items = [10, 30, 20, 50, 40, 60, 25]
print(draw(items))
items.append(15)
place = len(items) - 1
print(f"15 is put at place {place}: {items}")
print(draw(items))
while place > 0:
    above = (place - 1) // 2
    if items[place] >= items[above]:
        print(f"15 is not smaller than {items[above]} and stays")
        break
    print(f"15 is smaller than {items[above]}, swap {place} and {above}")
    items[place], items[above] = items[above], items[place]
    place = above
    print(draw(items))
print(items)
