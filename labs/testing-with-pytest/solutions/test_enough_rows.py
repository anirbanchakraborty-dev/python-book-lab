import pytest

from enough_rows import rows_needed


@pytest.mark.parametrize(
    "people, rows",
    [(0, 0), (1, 1), (7, 1), (8, 1), (9, 2), (16, 2), (17, 3)],
)
def test_rows_of_eight(people, rows):
    assert rows_needed(people, 8) == rows
