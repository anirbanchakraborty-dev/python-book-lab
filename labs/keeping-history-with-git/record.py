r"""Runs the commands of a session file and prints them as a terminal shows them.

This program is a tool of the lab and not a listing of the book. It works in the
folder it is started from, with its own Git settings and fixed dates, so that every
computer makes the same commits and no setting of the computer is read or changed.

A line of a session starts with one of these signs.

  $ command      print the command, run it and print its output
  = command      run the command and print nothing
  # note         print the note, which says what happens in the editor
  @copy A B      copy a file or the files of a folder, from the lab's own folder
  @write FILE    write the lines that follow, up to a line with a full stop alone
  @change FILE   the next two lines are a line of the file and what replaces it,
                 where \n starts a new line and @@drop deletes the line
  @day DATE      commits from here on carry this date
  @use SESSION   do another session first, and print nothing
"""

import os
import shlex
import shutil
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

LAB = Path.cwd()
EMPTY = LAB / "no-settings"


class Recorder:
    """The folder, the clock and whether anything is printed."""

    def __init__(self) -> None:
        self.folder = LAB
        self.now = datetime(2027, 3, 1, 10, 0, tzinfo=timezone.utc)
        self.silent = False

    def show(self, text: str) -> None:
        """Print a text, unless this session only prepares another."""
        if not self.silent:
            print(text, end="", flush=True)

    def settings(self) -> dict[str, str]:
        """Return an environment in which Git reads no settings but the project's."""
        kept = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        for name in ("PYTHONDONTWRITEBYTECODE", "PYTHONPYCACHEPREFIX"):
            kept.pop(name, None)
        when = self.now.strftime("%Y-%m-%dT%H:%M:%S+00:00")
        return kept | {
            "GIT_CONFIG_GLOBAL": str(EMPTY),
            "GIT_CONFIG_NOSYSTEM": "1",
            "GIT_CEILING_DIRECTORIES": str(LAB.parent),
            "GIT_DEFAULT_HASH": "sha1",
            "GIT_TERMINAL_PROMPT": "0",
            "GIT_AUTHOR_DATE": when,
            "GIT_COMMITTER_DATE": when,
            "LC_ALL": "C",
        }

    def run(self, command: str, silent: bool = False) -> None:
        """Run one command and print it with its output."""
        words = shlex.split(command)
        if not silent:
            self.show(f"$ {command}\n")
        if words[0] == "cd":
            self.folder = (self.folder / words[1]).resolve()
            return
        if words[0] == "cat":
            self.show((self.folder / words[1]).read_text(encoding="utf-8"))
            return
        if words[0] == "python3":
            words[0] = sys.executable
        elif words[0] != "git":
            raise SystemExit(f"record.py does not know the command {words[0]}")
        done = subprocess.run(
            words,
            cwd=self.folder,
            env=self.settings(),
            stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            encoding="utf-8",
        )
        self.now += timedelta(minutes=5)
        if not silent:
            self.show(done.stdout)
        elif done.returncode:
            raise SystemExit(f"{command}\n{done.stdout}")

    def write(self, name: str, text: str) -> None:
        """Write a file of the project with the same line ends on every system."""
        path = self.folder / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")

    def copy(self, source: str, target: str) -> None:
        """Copy one file, or every file of a folder, from the lab."""
        start = LAB / source
        for path in sorted(start.iterdir()) if start.is_dir() else [start]:
            if path.is_file():
                self.write(f"{target}/{path.name}", path.read_text(encoding="utf-8"))

    def change(self, name: str, old: str, new: str) -> None:
        """Replace the one line of a file that reads as given."""
        lines = (self.folder / name).read_text(encoding="utf-8").splitlines()
        if lines.count(old) != 1:
            raise SystemExit(f"{name} does not hold this line once: {old}")
        place = lines.index(old)
        lines[place : place + 1] = [] if new == "@@drop" else new.split("\\n")
        self.write(name, "\n".join(lines) + "\n")

    def play(self, session: Path) -> None:
        """Follow a session file from its first line to its last."""
        lines = iter(session.read_text(encoding="utf-8").splitlines())
        for line in lines:
            sign, _, rest = line.partition(" ")
            if sign == "$":
                self.run(rest)
            elif sign == "=":
                self.run(rest, silent=True)
            elif sign == "#":
                self.show(f"# {rest}\n")
            elif sign == "@copy":
                self.copy(*rest.split())
            elif sign == "@write":
                text = ""
                while (part := next(lines)) != ".":
                    text += part + "\n"
                self.write(rest, text)
            elif sign == "@change":
                self.change(rest, next(lines), next(lines))
            elif sign == "@day":
                self.now = datetime.fromisoformat(f"{rest}T10:00:00+00:00")
            elif sign == "@use":
                before, self.silent = self.silent, True
                self.play(LAB / rest)
                self.silent = before
            elif line:
                raise SystemExit(f"{session.name}: what is this line? {line}")


if __name__ == "__main__":
    if not shutil.which("git"):
        raise SystemExit("record.py needs Git, and there is none on this computer.")
    # Windows ends a line with two characters. Git stores one, so a commit has the same name.
    EMPTY.write_text("[core]\n\tautocrlf = input\n\tsafecrlf = false\n", encoding="utf-8")
    Recorder().play(LAB / sys.argv[1])
