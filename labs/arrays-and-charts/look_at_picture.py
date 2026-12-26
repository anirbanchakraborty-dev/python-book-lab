"""Checks a saved PNG picture by its size and its colors, never by its bytes."""

from matplotlib import colors, image


def look_at(path, wanted):
    """Print the picture's size and whether each wanted color can be seen."""
    picture = image.imread(path)
    height, width = picture.shape[:2]
    print(f"{path}: {width} by {height} pixels")
    for name in wanted:
        distance = abs(picture[:, :, :3] - colors.to_rgb(name)).max(axis=2)
        found = (distance < 0.02).sum()
        print(f"   {name}:", "seen" if found > 50 else "not seen")
