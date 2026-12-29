import pytest


def grade(accuracy: float) -> str:
    if accuracy >= 0.9:
        return "good"
    if accuracy >= 0.7:
        return "ok"
    return "poor"


@pytest.mark.parametrize(
    "accuracy, expected",
    [(1.0, "good"), (0.9, "good"), (0.89, "ok"), (0.7, "ok"), (0.69, "poor"), (0.0, "poor")],
)
def test_grade(accuracy, expected):
    assert grade(accuracy) == expected
