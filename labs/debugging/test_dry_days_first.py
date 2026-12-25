from dry_days import longest_dry_spell


def test_spell_that_reaches_the_last_day_counts():
    assert longest_dry_spell([0]) == 1
