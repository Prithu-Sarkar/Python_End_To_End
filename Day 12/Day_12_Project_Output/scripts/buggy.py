def total_price(items):
    total = 0
    for item in items:
        total += item["price"] * item["qty"]
    return total


def main():
    cart = [{"price": 50, "qty": 2}, {"price": "30", "qty": 1}]
    print(total_price(cart))


main()
