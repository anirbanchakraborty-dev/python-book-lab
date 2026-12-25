def check(text):
    """Return a word for a text, and print as each part runs."""
    try:
        number = int(text)
        print("A", end=" ")
        return "fine" if number > 0 else "small"
    except ValueError:
        print("B", end=" ")
        return "bad"
    finally:
        print("C", end=" ")


print(check("5"))
print(check("five"))
print(check("0"))
