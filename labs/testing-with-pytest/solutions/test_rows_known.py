from rows_needed import rows_needed


def test_nine_people_need_two_rows():
    assert rows_needed(9, 8) == 2
