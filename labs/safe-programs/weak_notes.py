"""Exercise: gives a reader any note from the notes folder. What is weak?"""

import tempfile
from pathlib import Path


def read_note(folder, name):
    return (folder / name).read_text(encoding="utf-8")


with tempfile.TemporaryDirectory() as place:
    notes = Path(place) / "notes"
    notes.mkdir()
    (notes / "tea.txt").write_text("Boil the water first.", encoding="utf-8")
    private = Path(place) / "private.txt"
    private.write_text("The door code is 0000.", encoding="utf-8")
    for name in ["tea.txt", "../private.txt", str(private)]:
        shown = "the full path of private.txt" if name == str(private) else name
        print(shown, "->", read_note(notes, name))
