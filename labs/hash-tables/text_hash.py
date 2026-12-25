"""Works out the hash of a text step by step, and the box it leads to."""


def text_hash(text, shown=False):
    """Turn a text into one number, a letter at a time."""
    number = 0
    for letter in text:
        before = number
        number = number * 31 + ord(letter)
        if shown:
            print(f"  {letter}: {before} * 31 + {ord(letter)} = {number}")
    return number


print("Leo")
number = text_hash("Leo", shown=True)
print(f"  {number} divided by 8 leaves {number % 8}, so box {number % 8}")
print()
print(f"{'text':5} {'hash':>9} {'of 8':>5} {'of 16':>5}")
for text in ["Leo", "Loe", "Ida", "Omar", "Anna", "Rosa", "leo"]:
    number = text_hash(text)
    print(f"{text:5} {number:>9} {number % 8:>5} {number % 16:>5}")
