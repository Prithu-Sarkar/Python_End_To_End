def is_adult(age):
    return age > 18        # bug: 18 should count as adult


def test_is_adult():
    assert is_adult(30) is True
    assert is_adult(5) is False
