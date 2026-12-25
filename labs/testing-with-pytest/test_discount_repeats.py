from discount import reduced


def test_discount():
    price = 80
    percent = 25
    assert reduced(price, percent) == price - percent
