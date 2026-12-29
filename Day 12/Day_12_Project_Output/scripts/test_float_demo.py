import pytest


def test_float_sum():
    assert 0.1 + 0.2 != 0.3                  # floating point is not exact
    assert 0.1 + 0.2 == pytest.approx(0.3)   # correct way to compare
