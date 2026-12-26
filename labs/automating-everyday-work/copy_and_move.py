"""Copies a file in two ways, moves one and deletes one."""

import shutil
from datetime import datetime
from pathlib import Path

folder = Path("downloads")
song = folder / "song.mp3"


def changed(path):
    return datetime.fromtimestamp(path.stat().st_mtime)


shutil.copy2(song, folder / "with_date.mp3")
shutil.copy(song, folder / "without_date.mp3")
print("the song was changed on", changed(song).date())
print("copy2 keeps the date:", changed(folder / "with_date.mp3") == changed(song))
print("copy keeps the date:", changed(folder / "without_date.mp3") == changed(song))

shutil.move(folder / "with_date.mp3", folder / "old" / "song.mp3")
print("moved:", not (folder / "with_date.mp3").exists())

(folder / "without_date.mp3").unlink()
print("deleted:", not (folder / "without_date.mp3").exists())
