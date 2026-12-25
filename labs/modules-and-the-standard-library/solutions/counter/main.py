from pathlib import Path

from report import print_table
from words import count_words, words_of


def main():
    """Count the words of a text and print the five most frequent."""
    text = Path("harbor.txt").read_text(encoding="utf-8")
    print_table(count_words(words_of(text)), rows=5)


if __name__ == "__main__":
    main()
