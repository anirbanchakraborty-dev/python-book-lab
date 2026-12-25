def without_short(words: list[str]) -> list[str]:
    """Return the words of four letters or more."""
    for word in words:
        if len(word) < 4:
            words.remove(word)
    return words


if __name__ == "__main__":
    print(without_short(["bread", "tea", "soup"]))
    print(without_short(["an", "old", "wooden", "boat"]))
