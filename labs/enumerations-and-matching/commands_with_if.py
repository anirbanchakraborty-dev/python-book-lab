def answer(line: str) -> str:
    """Return what the game says to one typed line."""
    words = line.split()
    if len(words) == 0:
        return "Please type something."
    elif len(words) == 2 and words[0] == "move":
        if words[1] in ("north", "south", "east", "west"):
            return f"You walk {words[1]}."
        else:
            return f"There is no way {words[1]}."
    elif len(words) == 2 and words[0] == "take":
        return f"You take the {words[1]}."
    elif len(words) == 1 and words[0] == "take":
        return "Take what?"
    else:
        return f"You cannot {line}."


while (line := input("> ")) != "quit":
    print(answer(line))
print("Goodbye.")
