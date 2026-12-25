import sys

from temperatures import fahrenheit


def main():
    """Convert the temperature given after the program's name."""
    if len(sys.argv) != 2:
        print("Usage: python3 convert.py CELSIUS", file=sys.stderr)
        sys.exit(1)
    try:
        celsius = float(sys.argv[1])
    except ValueError:
        print(f"{sys.argv[1]} is not a number", file=sys.stderr)
        sys.exit(1)
    print(f"{celsius} C is {fahrenheit(celsius)} F")


if __name__ == "__main__":
    main()
