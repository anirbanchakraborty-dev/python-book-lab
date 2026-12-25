"""Two ways to join three words into one text."""

words = ["tea", "milk", "bread"]


def plus():
    return words[0] + ", " + words[1] + ", " + words[2]


def join():
    return ", ".join(words)
