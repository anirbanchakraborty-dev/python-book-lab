"""Applies a list of clean-up functions to a text, one after another."""


def one_space(text):
    """Leave one space wherever there were several."""
    return " ".join(text.split())


def no_end_mark(text):
    """Take the exclamation marks and full stops off the end."""
    return text.rstrip("!.")


def clean(text, steps):
    """Give the text to each step in turn, and show what comes back."""
    print(f"{'start':12} {text!r}")
    for step in steps:
        text = step(text)
        print(f"{step.__name__:12} {text!r}")
    return text


steps = [one_space, no_end_mark, str.lower]
clean("  Two   Tickets to  OSLO!! ", steps)
print()
print("The end mark first, while a space still hides it")
clean("  Two   Tickets to  OSLO!! ", [no_end_mark, one_space, str.lower])
