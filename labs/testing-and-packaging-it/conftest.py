"""Gives the tests the installed command. pytest reads this file by itself."""

import tempfile
from pathlib import Path

import pytest

from installing import WHEEL, find_command, install


@pytest.fixture(scope="session")
def environment():
    """Install the wheel once for all tests, and delete it after the last one."""
    with tempfile.TemporaryDirectory() as folder:
        install(WHEEL, Path(folder) / "environment")
        yield Path(folder) / "environment"


@pytest.fixture
def command(environment) -> str:
    """Return the installed command."""
    return find_command(environment, "tempcheck")
