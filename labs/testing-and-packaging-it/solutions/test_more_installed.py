"""Tests the errors of the installed command, and the second way to start it."""

import subprocess
from pathlib import Path

import pytest

from installing import find_command

EXAMPLES = Path(__file__).parent.parent / "examples"


def run(*words):
    """Start a command and return what it printed and its exit code."""
    return subprocess.run(words, capture_output=True, encoding="utf-8")


@pytest.mark.parametrize(
    ("words", "message"),
    [
        ([], "the following arguments are required: log"),
        (["log.csv", "--low", "warm"], "argument --low: invalid degrees value: 'warm'"),
        (["log.csv", "--every", "0"], "argument --every: give a whole number"),
        (["no such log.csv"], "no such log.csv: the file cannot be read"),
    ],
)
def test_error_has_a_message_and_exit_code_2(command, words, message):
    done = run(command, *words)
    assert message in done.stderr
    assert done.stdout == ""
    assert done.returncode == 2


def test_module_and_command_print_the_same(command, environment):
    log = EXAMPLES / "gap.csv"
    module = run(find_command(environment, "python"), "-m", "tempcheck", log)
    assert module.stdout.startswith("Day ")
    assert module.stdout == run(command, log).stdout
    assert module.returncode == 1
