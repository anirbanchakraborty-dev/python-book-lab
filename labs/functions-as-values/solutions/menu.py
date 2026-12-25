"""Holds a menu in a dictionary, with a function for each choice."""

shopping = []


def add():
    """add an item"""
    shopping.append(input("Item: ").strip())


def show():
    """show the list"""
    print(", ".join(shopping) or "The list is empty.")


def clear():
    """empty the list"""
    shopping.clear()


menu = {"a": add, "s": show, "c": clear}

for letter, action in menu.items():
    print(f"{letter}  {action.__doc__}")
while (choice := input("Choice, or q to stop: ").strip().lower()) != "q":
    if choice in menu:
        menu[choice]()
    else:
        print(f"There is no {choice!r}. Choose from {', '.join(menu)}.")
