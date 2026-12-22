from .prices import total_price      # relative import: "from my own package"


def discounted_total(prices, percent):
    return total_price(prices) * (1 - percent / 100)
