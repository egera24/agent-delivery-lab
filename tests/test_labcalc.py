from labcalc import add, is_even, subtract


def test_add_positive():
    assert add(2, 3) == 5


def test_add_negative():
    assert add(-2, -3) == -5


def test_subtract_positive():
    assert subtract(5, 3) == 2


def test_subtract_negative():
    assert subtract(3, 5) == -2


def test_is_even():
    assert is_even(4) is True
    assert is_even(5) is False
