def last_letter(word):
    """Return the last letter of a word."""
    return word[-1]


print(sorted(["pear", "fig", "banana"], key=last_letter()))
