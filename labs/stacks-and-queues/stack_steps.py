"""Shows a pile of plates after each change."""

from stack import Stack

plates = Stack()
for color in ["red", "blue", "green"]:
    plates.push(color)
    print(f"push {color:7}", plates)
print("top is", plates.top(), "and there are", len(plates))
plates.push("white")
print(f"push {'white':7}", plates)
while plates:
    color = plates.pop()
    print(f"pop  {color:7}", plates)
try:
    plates.pop()
except IndexError as error:
    print("Refused:", error)
