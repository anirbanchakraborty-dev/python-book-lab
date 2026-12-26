"""Prints the order in which pytest runs fixtures and tests."""

import pytest


@pytest.fixture(scope="session")
def environment():
    print("make the environment")
    yield "environment"
    print("delete the environment")


@pytest.fixture
def command(environment):
    print("find the command in the", environment)
    return "tempcheck"


def test_first(command):
    print("first test starts", command)


def test_second(command):
    print("second test starts", command)
