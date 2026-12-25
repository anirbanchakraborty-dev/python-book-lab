def answer(line: str, bag: list[str]) -> str:
    """Carry out one typed line and return what the game says."""
    match line.split():
        case ["look"]:
            return "You carry: " + (", ".join(bag) or "nothing")
        case ["take", *things] if things:
            bag.extend(things)
            return f"Taken: {', '.join(things)}"
        case ["drop", thing] if thing in bag:
            bag.remove(thing)
            return f"Dropped: {thing}"
        case ["drop", thing]:
            return f"You have no {thing}."
        case ["take" | "drop" as verb]:
            return f"{verb.capitalize()} what?"
        case _:
            return "That does nothing here."


bag: list[str] = []
while (line := input("> ")) != "quit":
    print(answer(line, bag))
print("Goodbye.")
