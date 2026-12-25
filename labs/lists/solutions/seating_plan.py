people = [
    [4, 4, 2],
    [6, 0, 5],
    [3, 4, 4],
]

total = 0
for row in range(len(people)):
    seated = sum(people[row])
    print(f"Row {row + 1}: {seated} people")
    total += seated

print("In the room:", total)
print("At the first tables:", people[0][0] + people[1][0] + people[2][0])
