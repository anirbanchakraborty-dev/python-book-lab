museum = ["Ana", "Ben", "Chidi", "Dora", "Emil"]
farm = ["Dora", "Farah", "Ben", "Goran"]

both = []
for name in museum:
    if name in farm:
        both.append(name)

print("Signed up for both:", both)
