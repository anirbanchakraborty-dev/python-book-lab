from price_started import with_tax


def test_tax_is_added():
    assert with_tax(20, 8) == 21.60
