joined = [
    ("Ana", "chess"),
    ("Ben", "choir"),
    ("Chidi", "chess"),
    ("Ana", "choir"),
    ("Dora", "judo"),
]

members = {}
for name, club in joined:
    if club not in members:
        members[club] = []
    members[club].append(name)

print(members)
for club, names in members.items():
    print(f"{club}: {', '.join(names)}")
