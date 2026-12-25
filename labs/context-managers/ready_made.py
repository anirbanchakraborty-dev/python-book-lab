"""Uses managers that come with Python."""

import io
import tempfile
from contextlib import redirect_stdout, suppress
from pathlib import Path

with suppress(FileNotFoundError):
    Path("old_notes.txt").unlink()
    print("this line is not reached")
print("suppress: no file to remove, and no error")

caught = io.StringIO()
with redirect_stdout(caught):
    print("this goes into the text")
print("redirect_stdout:", repr(caught.getvalue()))

with tempfile.TemporaryDirectory() as name:
    folder = Path(name)
    (folder / "note.txt").write_text("draft", encoding="utf-8")
    print("TemporaryDirectory:", folder.exists(), len(list(folder.iterdir())))
print("after the block:", folder.exists())
