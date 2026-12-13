"""Script 5: formatted profile from name, age and marks."""
name = input("Name: ").strip().title()
age_text = input("Age: ").strip()
marks_text = input("Marks (out of 100): ").strip()

try:
    age = int(age_text)
    marks = float(marks_text)
except ValueError:
    print("Age must be a whole number and marks must be a number.")
else:
    status = "Pass" if marks >= 40 else "Fail"
    print("=" * 28)
    print(f"{'STUDENT PROFILE':^28}")
    print("=" * 28)
    print(f"{'Name':<8}: {name or 'Unknown'}")
    print(f"{'Age':<8}: {age}")
    print(f"{'Marks':<8}: {marks:.2f}/100")
    print(f"{'Status':<8}: {status}")
