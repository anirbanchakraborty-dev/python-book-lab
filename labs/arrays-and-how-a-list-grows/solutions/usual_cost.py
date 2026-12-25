"""Works out the usual cost of append() when the array doubles."""

room = 1
total = 0
print("append  writes  in all  for one item")
for number in range(1, 17):
    writes = 1
    if number - 1 == room:
        writes = writes + room  # every item is copied first
        room = 2 * room
    total = total + writes
    print(f"{number:>6} {writes:>7} {total:>7} {total / number:>13.2f}")

highest = 0
room = 1
total = 0
for number in range(1, 100_001):
    if number - 1 == room:
        total = total + room
        room = 2 * room
    total = total + 1
    highest = max(highest, total / number)
print(f"highest for one item, up to 100,000 items: {highest:.5f}")
