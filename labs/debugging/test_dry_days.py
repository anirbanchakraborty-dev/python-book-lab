import pytest

from dry_days_repaired import longest_dry_spell


def test_spell_that_reaches_the_last_day_counts():
    assert longest_dry_spell([0]) == 1


@pytest.mark.parametrize(
    "rain, days",
    [([], 0), ([1.6], 0), ([0, 1.6], 1), ([1.6, 0, 0], 2), ([0, 0, 1.6, 0], 2)],
)
def test_other_spells(rain, days):
    assert longest_dry_spell(rain) == days
