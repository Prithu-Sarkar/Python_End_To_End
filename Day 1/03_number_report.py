"""Script 3: positive/negative/zero and even/odd."""
text = input("Enter a whole number: ").strip()
try:
    n = int(text)
except ValueError:
    print(f"{text!r} is not a whole number.")
else:
    if n > 0:
        sign = "positive"
    elif n < 0:
        sign = "negative"
    else:
        sign = "zero"
    parity = "even" if n % 2 == 0 else "odd"
    print(f"{n} is {sign} and {parity}.")
