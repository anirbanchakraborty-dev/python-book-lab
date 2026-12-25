from datetime import date

from late_fines import late_fines

DUE = date(2027, 3, 22)


def test_nothing_is_owed_on_the_last_day():
    assert late_fines([("The Harbor", DUE)], date(2027, 3, 22)) == 0


def test_each_late_day_costs_twenty_cents():
    assert late_fines([("The Harbor", DUE)], date(2027, 3, 29)) == 140


def test_one_book_never_costs_more_than_five():
    assert late_fines([("The Harbor", DUE)], date(2027, 4, 16)) == 500
    assert late_fines([("The Harbor", DUE)], date(2028, 3, 22)) == 500


def test_fines_are_added_up():
    loans = [("The Harbor", DUE), ("Winter Bread", date(2027, 3, 28))]
    assert late_fines(loans, date(2027, 3, 29)) == 160
