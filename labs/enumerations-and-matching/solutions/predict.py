def look(value: object) -> str:
    """Return a word for a value."""
    match value:
        case 0:
            return "zero"
        case int():
            return "whole"
        case [0, *rest]:
            return f"starts with zero, {len(rest)} more"
        case [first, second]:
            return f"pair of {first} and {second}"
        case {"name": name}:
            return f"called {name}"
        case _:
            return "something"


for value in [0, 5, (0, 1), [0], ["a", "b"], {"name": "Mei", "age": 9}, "ab", [1]]:
    print(value, "->", look(value))
