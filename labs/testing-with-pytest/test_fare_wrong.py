import pytest

from fare_wrong import fare


@pytest.mark.parametrize(
    "age, price",
    [(0, 0), (5, 0), (6, 4), (17, 4), (18, 9), (64, 9), (65, 6)],
)
def test_fare(age, price):
    assert fare(age) == price
