import pytest

from src.math_utils import safe_divide


def test_safe_divide_normal():
    assert safe_divide(10, 2) == 5


@pytest.mark.parametrize("a,b,expected", [(9, 3, 3), (5, 2, 2.5), (-8, 2, -4)])
def test_safe_divide_cases(a, b, expected):
    assert safe_divide(a, b) == expected


def test_zero_division():
    with pytest.raises(ZeroDivisionError):
        safe_divide(1, 0)
