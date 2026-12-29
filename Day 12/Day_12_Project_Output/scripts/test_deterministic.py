import random
from datetime import date


def sample_rows(rows, k, seed):
    return random.Random(seed).sample(rows, k)     # private, seeded generator


def days_left(deadline, today):
    return (deadline - today).days                 # 'today' is passed in


def test_same_seed_same_sample():
    rows = list(range(100))
    assert sample_rows(rows, 5, seed=42) == sample_rows(rows, 5, seed=42)


def test_days_left():
    assert days_left(date(2027, 1, 10), today=date(2027, 1, 1)) == 9
