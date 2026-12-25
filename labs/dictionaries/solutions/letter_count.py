def count_letters(text):
    """Return how many times each letter is in a text."""
    counts = {}
    for letter in text.lower():
        if letter != " ":
            counts[letter] = counts.get(letter, 0) + 1
    return counts


counts = count_letters("Three green trees")
for letter in sorted(counts):
    print(letter, counts[letter])
