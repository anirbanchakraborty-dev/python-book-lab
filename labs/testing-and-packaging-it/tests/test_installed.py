"""Starts the installed command, far from the folder of the project."""

import subprocess
from pathlib import Path

import pytest

EXAMPLES = Path(__file__).parent.parent / "examples"


@pytest.mark.parametrize(
    ("name", "code"), [("good", 0), ("gap", 1), ("outside", 1), ("bad_line", 1)]
)
def test_installed_command_prints_the_report(command, tmp_path, name, code):
    done = subprocess.run(
        [command, EXAMPLES / f"{name}.csv"],
        cwd=tmp_path,
        capture_output=True,
        encoding="utf-8",
    )
    assert done.stderr == ""
    assert done.stdout == (EXAMPLES / f"{name}.txt").read_text(encoding="utf-8")
    assert done.returncode == code


def test_empty_log_is_never_a_good_one(command, tmp_path):
    done = subprocess.run(
        [command, EXAMPLES / "empty.csv"],
        cwd=tmp_path,
        capture_output=True,
        encoding="utf-8",
    )
    assert done.stdout == ""
    assert "the file is empty" in done.stderr
    assert done.returncode == 2
