import pytest


def accuracy_percent(correct: int, total: int) -> float:
    """Return accuracy as a percentage, or 0 when total is zero."""
    if total == 0:
        return 0
    return correct / total * 100


@pytest.mark.parametrize("correct, total, expected", [(45, 50, 90), (0, 10, 0), (10, 10, 100), (0, 0, 0)])
def test_accuracy(correct, total, expected):
    assert accuracy_percent(correct, total) == pytest.approx(expected)
