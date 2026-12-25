from discount import reduced


def test_quarter_off_eighty_is_sixty():
    assert reduced(80, 25) == 60
