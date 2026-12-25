ALPHABET = set("abcdefghijklmnopqrstuvwxyz")


def missing_letters(text):
    """Return the letters of the alphabet that a text does not use."""
    return sorted(ALPHABET - set(text.lower()))


print(missing_letters("The quick brown fox jumps over the lazy dog"))
print(missing_letters("The quick brown fox jumped over the lazy dog"))
