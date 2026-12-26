"""Tests that the installed command tells the version in pyproject.toml."""

import subprocess
import tempfile
import tomllib
from pathlib import Path

from installing import find_command, install

PROJECT = Path(__file__).parent / "with_version"


def test_version_is_the_one_in_pyproject():
    with open(PROJECT / "pyproject.toml", "rb") as file:
        version = tomllib.load(file)["project"]["version"]
    with tempfile.TemporaryDirectory() as folder:
        environment = Path(folder) / "environment"
        install(PROJECT / f"tempcheck-{version}-py3-none-any.whl", environment)
        done = subprocess.run(
            [find_command(environment, "tempcheck"), "--version"],
            capture_output=True,
            encoding="utf-8",
        )
    assert done.stdout == f"tempcheck {version}\n"
    assert done.returncode == 0
