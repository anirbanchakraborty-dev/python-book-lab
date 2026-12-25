MARKS = ".,?!:;\"'()"
COMMON = {
    "a", "an", "and", "as", "at", "but", "by", "did", "for", "had", "he",
    "his", "is", "it", "no", "of", "on", "the", "to", "was", "when", "with",
}  # fmt: skip


def words_in(name):
    """Return the words of a text file in order, in small letters."""
    words = []
    with open(name, encoding="utf-8") as file:
        for line in file:
            for piece in line.split():
                word = piece.strip(MARKS).lower()
                if word != "":
                    words.append(word)
    return words


def count_words(words):
    """Return a dictionary from each word to its count, without common words."""
    counts = {}
    for word in words:
        if word not in COMMON:
            counts[word] = counts.get(word, 0) + 1
    return counts


words = words_in("ferry.txt")
counts = count_words(words)
print(f"{len(words)} words, {len(counts)} different ones counted")
order = sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))
for word, count in order[:10]:
    print(f"{word:<8}{count:>3}")
