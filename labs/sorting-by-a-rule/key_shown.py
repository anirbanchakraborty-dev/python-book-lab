def key_of(word):
    """Return the length of a word, and say that it was asked for."""
    print("key of", word, "is", len(word))
    return len(word)


print(sorted(["pear", "fig", "banana", "plum"], key=key_of))
