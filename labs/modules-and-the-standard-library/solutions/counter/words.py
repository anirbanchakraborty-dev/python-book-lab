"""Take a text apart into words and count them."""

MARKS = ".,?!:;\"'()"


def words_of(text):
    """Return the words of a text in small letters, without marks."""
    words = [piece.strip(MARKS).lower() for piece in text.split()]
    return [word for word in words if word != ""]


def count_words(words):
    """Return a dictionary from each word to its count."""
    counts = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    return counts


if __name__ == "__main__":
    assert words_of("Sea, sea -- 'the' end.") == ["sea", "sea", "--", "the", "end"]
    assert count_words(["sea", "the", "sea"]) == {"sea": 2, "the": 1}
    print("words.py: every check passed")
