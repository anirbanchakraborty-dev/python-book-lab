photos = ["photo 10", "photo 2", "photo 33", "photo 1"]


def number_of(photo):
    """Return the number at the end of a photo's name."""
    word, number = photo.split()
    return int(number)


print(sorted(photos))
print(sorted(photos, key=number_of))
