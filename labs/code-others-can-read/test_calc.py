from datetime import date

from calc import calc

DUE = date(2027, 3, 22)


def test_nothing_is_owed_on_the_last_day():
    assert calc([("The Harbor", DUE)], date(2027, 3, 22)) == 0


def test_each_late_day_costs_twenty_cents():
    assert calc([("The Harbor", DUE)], date(2027, 3, 29)) == 140


def test_one_book_never_costs_more_than_five():
    assert calc([("The Harbor", DUE)], date(2027, 4, 16)) == 500
    assert calc([("The Harbor", DUE)], date(2028, 3, 22)) == 500


def test_fines_are_added_up():
    loans = [("The Harbor", DUE), ("Winter Bread", date(2027, 3, 28))]
    assert calc(loans, date(2027, 3, 29)) == 160
