import pytest


def test_three_coins():
    assert 0.10 + 0.10 + 0.10 == pytest.approx(0.30)
