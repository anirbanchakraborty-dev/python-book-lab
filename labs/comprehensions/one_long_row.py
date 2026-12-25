rows = [["Ana", "Ben"], ["Chidi"], ["Dora", "Emil"]]

names = []
for row in rows:
    for name in row:
        names.append(name)
print(names)

print([name for row in rows for name in row])
