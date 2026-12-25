import pytest

from converter import kg_to_pounds, km_to_miles, to_fahrenheit


def test_marathon_in_miles():
    assert km_to_miles(42.195) == pytest.approx(26.2188, abs=0.0001)


def test_one_pound():
    assert kg_to_pounds(0.45359237) == 1


def test_water_freezes_and_boils():
    assert to_fahrenheit(0) == 32
    assert to_fahrenheit(100) == 212
