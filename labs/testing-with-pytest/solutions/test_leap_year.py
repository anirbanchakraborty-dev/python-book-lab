import pytest

from leap_year import is_leap_year


@pytest.mark.parametrize(
    "year, answer",
    [(2027, False), (2028, True), (2100, False), (2000, True)],
)
def test_leap_year(year, answer):
    assert is_leap_year(year) is answer
