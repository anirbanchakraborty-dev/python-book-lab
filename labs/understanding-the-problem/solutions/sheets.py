"""Counts the sheets needed to print photos, eight to a sheet."""

for photos in [0, 1, 8, 9, 100, 1000000]:
    sheets = photos // 8
    if photos % 8 > 0:
        sheets = sheets + 1
    print(photos, "photos need", sheets, "sheets")
