"""Looks inside a wheel, which is a ZIP file with fixed names."""

import zipfile

from installing import WHEEL

print(WHEEL.name)
with zipfile.ZipFile(WHEEL) as wheel:
    for name in wheel.namelist():
        print(" ", name)
    print("The commands it brings:")
    print(wheel.read("tempcheck-1.0.0.dist-info/entry_points.txt").decode("utf-8").strip())
