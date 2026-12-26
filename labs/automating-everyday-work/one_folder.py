"""Takes one path apart, then lists one folder without going into others."""

from pathlib import Path

folder = Path("downloads")
photo = folder / "beach.jpg"
print(photo.name, photo.stem, photo.suffix, photo.parent)
print(photo.exists(), photo.is_file(), folder.is_dir())
print((folder / "beech.jpg").exists())

for path in sorted(folder.iterdir()):
    print("folder" if path.is_dir() else "file  ", path.name)
