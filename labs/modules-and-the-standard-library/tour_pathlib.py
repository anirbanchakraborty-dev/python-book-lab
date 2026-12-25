from pathlib import Path

folder = Path("letters")
letter = folder / "reply.txt"
print(letter.name, letter.stem, letter.suffix)
print(letter.exists(), folder.is_dir())
print(letter.read_text(encoding="utf-8"), end="")

copy = folder / "saved" / "reply_copy.txt"
copy.parent.mkdir(exist_ok=True)
copy.write_text("Kept for later.\n", encoding="utf-8")
print(sorted(path.name for path in folder.glob("*.txt")))
print(sorted(path.name for path in folder.rglob("*.txt")))
