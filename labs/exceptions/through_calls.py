def read_age(text):
    """Return an age given as text."""
    return int(text)


def describe(text):
    """Return a sentence about an age given as text."""
    age = read_age(text)
    return f"In ten years: {age + 10}"


for text in ["31", "thirty"]:
    try:
        print(describe(text))
    except ValueError as error:
        print("No answer:", error)
