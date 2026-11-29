from labcalc import add, is_even


def test_add_positive():
    assert add(2, 3) == 5


def test_add_negative():
    assert add(-2, -3) == -5


def test_is_even():
    assert is_even(4) is True
    assert is_even(5) is False
