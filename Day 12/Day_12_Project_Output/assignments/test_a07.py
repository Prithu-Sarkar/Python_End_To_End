def cart_total(cart):
    return sum(item["price"] * item.get("qty", 1) for item in cart)


def test_missing_qty():          # regression test
    assert cart_total([{"price": 10, "qty": 2}, {"price": 5}]) == 25


def test_empty_cart():
    assert cart_total([]) == 0
