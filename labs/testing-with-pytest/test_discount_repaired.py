from discount_repaired import reduced


def test_quarter_off_eighty_is_sixty():
    assert reduced(80, 25) == 60


def test_no_discount_leaves_the_price():
    assert reduced(80, 0) == 80
