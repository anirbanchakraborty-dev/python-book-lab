invited = {"lina", "omar", "petra"}
inside = set()

while name := input("Name, or Enter to stop: ").strip().lower():
    if name not in invited:
        print("Not on the list.")
    elif name in inside:
        print("Already inside.")
    else:
        inside.add(name)
        print("Welcome.")

print("Still to come:", sorted(invited - inside))
