from change_due import change
from highest import highest
from share_bill import bill_lines
from short_words import without_short


def test_highest_below_zero():
    assert highest([-8, -3, -5]) == -3


def test_change_that_ends_on_a_coin():
    assert change(70) == [50, 20]


def test_two_short_words_together():
    words = ["an", "old", "wooden", "boat"]
    assert without_short(words) == ["wooden", "boat"]
    assert words == ["an", "old", "wooden", "boat"]


def test_tip_is_added_once():
    assert bill_lines(80, 4) == ["In all: 88.00", "Each of 4: 22.00"]
