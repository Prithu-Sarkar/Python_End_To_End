import pytest


def square_root(x: float) -> float:
    if x < 0:
        raise ValueError("x must not be negative")
    return x ** 0.5


def test_normal():
    assert square_root(16) == 4


def test_negative():
    with pytest.raises(ValueError, match="negative"):
        square_root(-1)
