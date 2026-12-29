def is_even(n):
    return n % 2 == 0


def test_even():
    assert is_even(4)


def test_odd():
    assert not is_even(7)


def test_zero():
    assert is_even(0)
