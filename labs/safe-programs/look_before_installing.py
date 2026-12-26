"""Looks into a package file before it is installed, and checks its hash."""

import hashlib
import tempfile
import zipfile
from pathlib import Path


def make_package(path):
    """Write a small invented package, with one file that has no place in it."""
    files = {
        "teatime/__init__.py": "def brew():\n    return 'ready'\n",
        "teatime_start.pth": "import teatime\n",
        "teatime-1.0.dist-info/METADATA": "Name: teatime\nRequires-Dist: teacups\n",
    }
    with zipfile.ZipFile(path, "w") as package:
        for name, text in files.items():
            package.writestr(zipfile.ZipInfo(name), text)


def report(path):
    """Print the files of a package and what deserves a question."""
    with zipfile.ZipFile(path) as package:
        for name in package.namelist():
            note = ""
            if name.endswith((".pth", ".start")):
                note = "  <- read whenever Python starts"
            print("  ", name + note)
            if name.endswith("METADATA"):
                for line in package.read(name).decode("utf-8").splitlines():
                    if line.startswith("Requires-Dist:"):
                        print("   it also installs", line.split(": ")[1])


def same_file(path, published):
    """Say whether a file has the SHA-256 hash that its author published."""
    return hashlib.sha256(path.read_bytes()).hexdigest() == published


with tempfile.TemporaryDirectory() as folder:
    wheel = Path(folder) / "teatime-1.0-py3-none-any.whl"
    make_package(wheel)
    print(wheel.name)
    report(wheel)
    published = hashlib.sha256(wheel.read_bytes()).hexdigest()
    print("the downloaded file has the published hash:", same_file(wheel, published))
    changed = bytearray(wheel.read_bytes())
    changed[40] ^= 1
    wheel.write_bytes(changed)
    print("after one bit has changed:", same_file(wheel, published))
