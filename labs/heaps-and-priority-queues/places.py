"""Shows how the places of a list form a tree without any arrows."""

from heap import draw

items = [10, 30, 20, 50, 40, 60, 25]
print(items)
print(draw(items))
print()
for place, item in enumerate(items):
    above = "nothing" if place == 0 else f"place {(place - 1) // 2}"
    below = [child for child in (2 * place + 1, 2 * place + 2) if child < len(items)]
    print(f"place {place} holds {item}, above it {above}, below it {below}")
