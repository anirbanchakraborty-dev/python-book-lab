import sys
from collections import Counter
from pathlib import Path


def main():
    """Print the most frequent words of a file named on the command line."""
    if len(sys.argv) != 3:
        print("Usage: python3 count_words.py FILE HOW_MANY", file=sys.stderr)
        sys.exit(1)
    try:
        text = Path(sys.argv[1]).read_text(encoding="utf-8")
    except FileNotFoundError:
        print(f"There is no file called {sys.argv[1]}.", file=sys.stderr)
        sys.exit(1)
    counts = Counter(piece.strip(".,").lower() for piece in text.split())
    for word, count in counts.most_common(int(sys.argv[2])):
        print(f"{word:<8}{count:>3}")


if __name__ == "__main__":
    main()
