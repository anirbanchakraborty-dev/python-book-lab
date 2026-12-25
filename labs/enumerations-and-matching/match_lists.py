def summary(guests: list[str]) -> str:
    """Return one line about any number of guests."""
    match guests:
        case []:
            return "nobody comes"
        case [one]:
            return f"{one} comes alone"
        case [one, two]:
            return f"{one} and {two} come"
        case [first, *others]:
            return f"{first} and {len(others)} others come"
    return ""


names = ["Anna", "Omar", "Mei", "Leo"]
for count in [0, 1, 2, 4]:
    print(summary(names[:count]))
