"""Installs a wheel in a clean environment of its own."""

import shutil
import subprocess
import sys
from pathlib import Path

WHEEL = Path(__file__).parent / "dist" / "tempcheck-1.0.0-py3-none-any.whl"


def find_command(environment: Path, name: str) -> str:
    """Return the full path of a command of an environment, on any system."""
    folder = environment / ("Scripts" if sys.platform == "win32" else "bin")
    command = shutil.which(name, path=folder)
    if command is None:
        raise FileNotFoundError(f"{folder} holds no command {name}")
    return command


def install(wheel: Path, environment: Path) -> None:
    """Make an environment and install the wheel, without using the internet."""
    subprocess.run([sys.executable, "-m", "venv", environment], check=True)
    python = find_command(environment, "python")
    subprocess.run(
        [python, "-m", "pip", "install", "--quiet", "--no-index", wheel], check=True
    )
