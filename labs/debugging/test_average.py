from average_repaired import average


def test_average_of_two_readings():
    assert average([10, 20]) == 15


def test_order_does_not_matter():
    assert average([12, 15, 11, 14]) == average([14, 11, 15, 12]) == 13
