import pytest


@pytest.fixture
def records():
    return [{"city": "Pune", "sales": 100}, {"city": "Delhi", "sales": 250}]


def total_sales(rows):
    return sum(row["sales"] for row in rows)


def test_count(records):
    assert len(records) == 2


def test_total(records):
    assert total_sales(records) == 350
