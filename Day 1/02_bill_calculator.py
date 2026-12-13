"""Script 2: bill calculator with discount and tax."""
try:
    subtotal = float(input("Subtotal: ").strip())
    discount_pct = float(input("Discount %: ").strip())
    tax_pct = float(input("Tax %: ").strip())
except ValueError:
    print("Please enter numbers only.")
else:
    discount = subtotal * discount_pct / 100
    taxable = subtotal - discount
    tax = taxable * tax_pct / 100
    total = taxable + tax
    print(f"{'Subtotal':<18}{subtotal:>12,.2f}")
    print(f"{'Discount':<18}{-discount:>12,.2f}")
    print(f"{'Tax':<18}{tax:>12,.2f}")
    print("-" * 30)
    print(f"{'TOTAL':<18}{total:>12,.2f}")
