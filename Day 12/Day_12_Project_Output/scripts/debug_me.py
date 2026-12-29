def total_price(items):
    total = 0
    for item in items:
        if not isinstance(item["price"], (int, float)):
            breakpoint()               # pause only on suspicious data
        total += float(item["price"]) * item["qty"]
    return total


print(total_price([{"price": 50, "qty": 2}, {"price": "30", "qty": 1}]))
