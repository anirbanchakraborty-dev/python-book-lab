from rows_needed import rows_needed


def test_rows():
    for people in range(100):
        assert rows_needed(people, 8) == people // 8
