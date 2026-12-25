import pytest

from price import with_tax


def test_tax_is_added():
    assert with_tax(20, 8) == 21.60


def test_no_tax_leaves_the_price():
    assert with_tax(20, 0) == 20


def test_price_below_zero_is_refused():
    with pytest.raises(ValueError, match="cannot be -5"):
        with_tax(-5, 8)
