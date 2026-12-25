import pytest

from price_started import with_tax


def test_price_below_zero_is_refused():
    with pytest.raises(ValueError):
        with_tax(-5, 8)
