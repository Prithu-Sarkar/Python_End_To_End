import random

import pytest


def split_data(rows: list[int], ratio: float, seed: int = 42):
    if not 0 < ratio < 1:
        raise ValueError("ratio must be between 0 and 1")
    shuffled = rows.copy()
    random.Random(seed).shuffle(shuffled)
    cut = int(len(shuffled) * ratio)
    return shuffled[:cut], shuffled[cut:]


def test_sizes_and_no_loss():
    rows = list(range(10))
    train, test = split_data(rows, 0.8)
    assert (len(train), len(test)) == (8, 2)
    assert sorted(train + test) == rows
    assert rows == list(range(10))


def test_repeatable():
    assert split_data([1, 2, 3, 4], 0.5) == split_data([1, 2, 3, 4], 0.5)


@pytest.mark.parametrize("ratio", [0, 1, -0.5])
def test_bad_ratio(ratio):
    with pytest.raises(ValueError):
        split_data([1, 2], ratio)
