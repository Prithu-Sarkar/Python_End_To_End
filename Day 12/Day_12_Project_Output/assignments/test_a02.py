def first(items: list[int]) -> int | None:
    if not items:
        return None
    return items[0]


def test_normal():
    assert first([5, 6]) == 5


def test_one_item():
    assert first([9]) == 9


def test_empty():
    assert first([]) is None
