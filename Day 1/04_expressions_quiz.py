"""Script 4: predict-the-output practice. Prints each expression and its result."""
a = [1, 2, 3]
b = [1, 2, 3]
c = a
s = ""

print("2 + 3 * 4 ** 2      ->", 2 + 3 * 4 ** 2)
print("(2 + 3) * 4 ** 2    ->", (2 + 3) * 4 ** 2)
print("-3 ** 2             ->", -3 ** 2)
print("2 ** 3 ** 2         ->", 2 ** 3 ** 2)
print("7 // 2 + 7 % 2      ->", 7 // 2 + 7 % 2)
print("-7 // 2             ->", -7 // 2)
print("1 == 1.0            ->", 1 == 1.0)
print("0 == False          ->", 0 == False)
print("a == b              ->", a == b)
print("a is b              ->", a is b)
print("a is c              ->", a is c)
print("s or 'default'      ->", s or "default")
print("5 and 0 or 3        ->", 5 and 0 or 3)
print("bool('False')       ->", bool("False"))
print("not 0 == 1 and 'an' in 'banana' ->", not 0 == 1 and "an" in "banana")
