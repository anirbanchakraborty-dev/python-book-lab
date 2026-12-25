"""Works in a temporary folder that is removed at the end."""

import shutil
import tempfile
from contextlib import contextmanager
from pathlib import Path


@contextmanager
def work_folder():
    folder = Path(tempfile.mkdtemp())
    try:
        yield folder
    finally:
        shutil.rmtree(folder)


with work_folder() as folder:
    for name in ["one.txt", "two.txt"]:
        (folder / name).write_text(name, encoding="utf-8")
    print("inside:", sorted(path.name for path in folder.iterdir()))
print("still there:", folder.exists())

try:
    with work_folder() as folder:
        (folder / "half.txt").write_text("half", encoding="utf-8")
        raise RuntimeError("the work stopped")
except RuntimeError as error:
    print(f"{error}, still there: {folder.exists()}")
