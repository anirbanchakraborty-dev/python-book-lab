"""Print counted words as a table."""


def print_table(counts, rows):
    """Print the most frequent words, and equal counts in alphabetical order."""
    order = sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))
    for word, count in order[:rows]:
        print(f"{word:<8}{count:>3}")
