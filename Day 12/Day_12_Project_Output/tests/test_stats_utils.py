import pytest

from src.stats_utils import average


@pytest.mark.parametrize(
    "values, expected",
    [
        ([2, 4, 6], 4),        # normal
        ([5], 5),              # boundary: one item
        ([0, 0], 0),           # zeros
        ([-3, 3], 0),          # negatives
        ([1.5, 2.5], 2.0),     # floats
    ],
)
def test_average(values, expected):
    assert average(values) == pytest.approx(expected)


def test_average_empty():
    with pytest.raises(ValueError, match="empty"):
        average([])


def test_average_invalid_type():
    with pytest.raises(TypeError):
        average(["a", "b"])
