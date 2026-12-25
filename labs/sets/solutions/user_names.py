taken = {"admin", "help"}

while name := input("User name, or Enter to stop: ").strip().lower():
    if name in taken:
        print(f"{name} is taken.")
    else:
        taken.add(name)
        print(f"Welcome, {name}.")

print("Names in use:", ", ".join(sorted(taken)))
