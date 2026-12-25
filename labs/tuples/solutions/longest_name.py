def longest(words):
    """Return the longest word and its position, the first if several are."""
    best = 0
    for position, word in enumerate(words):
        if len(word) > len(words[best]):
            best = position
    return words[best], best


rivers = ["Nile", "Danube", "Rhine", "Yangtze", "Orinoco"]
name, position = longest(rivers)
print(f"{name} at position {position}, with {len(name)} letters")
