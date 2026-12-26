"""Gives out a note only when it lies inside the notes folder."""

import tempfile
from pathlib import Path


def read_note(folder, name):
    wanted = (folder / name).resolve()
    if not wanted.is_relative_to(folder.resolve()):
        raise ValueError("that is outside the notes folder")
    if not wanted.is_file():
        raise ValueError("there is no such note")
    return wanted.read_text(encoding="utf-8")


with tempfile.TemporaryDirectory() as place:
    notes = Path(place) / "notes"
    notes.mkdir()
    (notes / "tea.txt").write_text("Boil the water first.", encoding="utf-8")
    private = Path(place) / "private.txt"
    private.write_text("The door code is 0000.", encoding="utf-8")
    for name in ["tea.txt", "../private.txt", str(private), "milk.txt"]:
        shown = "the full path of private.txt" if name == str(private) else name
        try:
            print(shown, "->", read_note(notes, name))
        except ValueError as error:
            print(shown, "-> refused:", error)
