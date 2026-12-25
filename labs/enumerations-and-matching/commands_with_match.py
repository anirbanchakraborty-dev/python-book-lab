def answer(line: str) -> str:
    """Return what the game says to one typed line."""
    match line.split():
        case []:
            return "Please type something."
        case ["move", "north" | "south" | "east" | "west" as direction]:
            return f"You walk {direction}."
        case ["move", direction]:
            return f"There is no way {direction}."
        case ["take", thing]:
            return f"You take the {thing}."
        case ["take"]:
            return "Take what?"
        case _:
            return f"You cannot {line}."


while (line := input("> ")) != "quit":
    print(answer(line))
print("Goodbye.")
