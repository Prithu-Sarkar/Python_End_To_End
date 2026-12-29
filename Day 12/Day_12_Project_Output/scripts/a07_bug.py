def cart_total(cart):
    return sum(item["price"] * item["qty"] for item in cart)


print(cart_total([{"price": 10, "qty": 2}, {"price": 5}]))
