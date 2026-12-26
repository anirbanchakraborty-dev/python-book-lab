"""Deletes the photographs in a folder, but only after a clear yes."""

from pathlib import Path

photos = sorted(Path("downloads").glob("*.jpg"))
for path in photos:
    print(path.name)

answer = input(f"Type yes to delete these {len(photos)} files: ")
if answer.strip().lower() == "yes":
    for path in photos:
        path.unlink()
    print("Deleted:", len(photos))
else:
    print("Nothing was deleted.")
print("Photographs left:", len(list(Path("downloads").glob("*.jpg"))))
