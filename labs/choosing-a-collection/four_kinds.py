answers = ["yes", "no", "yes", "maybe"]

print("list:      ", answers)
print("tuple:     ", tuple(answers))
print("set:       ", sorted(set(answers)))

counts = {}
for answer in answers:
    counts[answer] = counts.get(answer, 0) + 1
print("dictionary:", counts)
