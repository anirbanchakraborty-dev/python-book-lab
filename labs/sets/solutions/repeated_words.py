def repeated_words(text):
    """Return the words used more than once, in order of their first repeat."""
    seen = set()
    repeated = []
    for word in text.lower().split():
        if word in seen and word not in repeated:
            repeated.append(word)
        seen.add(word)
    return repeated


assert repeated_words("one two three") == []
print(repeated_words("the sea and the sky and the sand"))
