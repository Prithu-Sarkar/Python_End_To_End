"""Script 1: unit converter (C/F and km/miles) with numeric validation."""
import math

KM_PER_MILE = 1.609344


def to_float(text):
    try:
        value = float(text.strip())
    except ValueError:
        return None
    return value if math.isfinite(value) else None


print("1) Celsius -> Fahrenheit")
print("2) Fahrenheit -> Celsius")
print("3) Kilometres -> Miles")
print("4) Miles -> Kilometres")
choice = input("Choose 1-4: ").strip()
value = to_float(input("Value: "))

if choice not in ("1", "2", "3", "4"):
    print("Invalid choice.")
elif value is None:
    print("That is not a valid number.")
elif choice == "1":
    print(f"{value:.2f} C = {value * 9 / 5 + 32:.2f} F")
elif choice == "2":
    print(f"{value:.2f} F = {(value - 32) * 5 / 9:.2f} C")
elif choice == "3":
    print(f"{value:.2f} km = {value / KM_PER_MILE:.2f} miles")
else:
    print(f"{value:.2f} miles = {value * KM_PER_MILE:.2f} km")
