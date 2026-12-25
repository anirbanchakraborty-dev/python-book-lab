queue = [("Ana", "child"), ("Ben", "adult"), ("Cy", "child"), ("Di", "adult")]

print(sorted(queue, key=lambda person: person[1]))
print(sorted(queue, key=lambda person: person[1], reverse=True))
