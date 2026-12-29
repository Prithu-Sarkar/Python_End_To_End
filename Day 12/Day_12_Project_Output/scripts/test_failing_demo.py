def add_tax(price):
    return price * 0.18          # bug: should be price * 1.18


def test_add_tax():
    assert add_tax(100) == 118
