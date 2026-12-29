def withdraw_bad(amount):
    assert amount > 0, "amount must be positive"
    return f"withdrew {amount}"


def withdraw_good(amount):
    if amount <= 0:
        raise ValueError("amount must be positive")
    return f"withdrew {amount}"


for function in [withdraw_bad, withdraw_good]:
    try:
        print(function.__name__, "->", function(-50))
    except (AssertionError, ValueError) as error:
        print(function.__name__, "->", type(error).__name__, error)
