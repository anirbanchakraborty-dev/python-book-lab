steps = [6200, 8100, 4300, 9700, 7000]

reached = []
for count in steps:
    reached.append(count >= 5000)

print(reached)
print("On at least one day:", any(reached))
print("On every day:", all(reached))
print("Days:", sum(reached))
