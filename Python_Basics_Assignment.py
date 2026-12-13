"""
Python Basics Assignment
Author : Prithu Sarkar

Every question is stated first (as comments), followed by my answer code.
The real output of each answer is saved right below it under "# ----- OUTPUT -----".
"""

# ==============================================================================
# # Python Basics Assignment
#
# Author / Developer: Prithu Sarkar
# Source: Intellipaat – Python Basics Assignment (Python-Basics-Assignment.md)
# Format: each question is stated first, then my answer code (with its output), then the final answer.
#
# > Note on the source file: Q6, Q9, Q11 and Q18 depend on a code snippet / figure that did not come through in the .md
# > file (only the options are present). For those I demonstrate every option in code, give a clearly labelled provisional
# > answer where one can reasonably be inferred, and mark the rest as *needs the original snippet*.
# ==============================================================================

# ==============================================================================
# ---
# ## Q1. Using Python script as a calculator
# Create the variables n, r, p and assign them values 10, 5, 100 respectively.
# Then evaluate the following expression in the Python console.
#
# $$A = p\left(1 + \frac{r}{100}\right)^{n}$$
#
# - a. 100
# - b. 162.89
# - c. 189
# - d. None of the above
# ==============================================================================

# I am creating the variables n, r and p with the values given in the question
n = 10
r = 5
p = 100

# I am evaluating A = p * (1 + r/100) ** n
A = p * (1 + r / 100) ** n

print("A (full precision)        =", A)
print("A (rounded to 2 decimals) =", round(A, 2))

# I am checking every option against my computed value
options = {"a": 100, "b": 162.89, "c": 189}
for key, value in options.items():
    print(f"Option {key}: {value:>7} -> matches? {round(A, 2) == value}")

# ----- OUTPUT -----
# A (full precision)        = 162.8894626777442
# A (rounded to 2 decimals) = 162.89
# Option a:     100 -> matches? False
# Option b:  162.89 -> matches? True
# Option c:     189 -> matches? False

# ==============================================================================
# Answer: b. 162.89
# ==============================================================================

# ==============================================================================
# ---
# ## Q2. In a given string format operation, how will you print the given string?
# python
# A = 10
# B = 20
# Str = "There are {} students in the class, with {} who play at least one sport."
#
# - a. print(string.format(a,b))
# - b. print(string+a+b)
# - c. print(string.format(b,a))
# - d. None of the above
# ==============================================================================

# I am creating the variables (I use lower-case a, b and 'string' so that they match the option wording)
a = 10
b = 20
string = "There are {} students in the class, with {} who play at least one sport."

# Option a: .format fills the {} placeholders in order -> 10 first, 20 second
print("Option a ->", string.format(a, b))

# Option c: the values are swapped, so the sentence is logically wrong (20 students, 10 play sport)
print("Option c ->", string.format(b, a))

# Option b: I am trying to concatenate str + int, which Python does not allow
try:
    print(string + a + b)
except TypeError as err:
    print("Option b -> TypeError:", err)

# ----- OUTPUT -----
# Option a -> There are 10 students in the class, with 20 who play at least one sport.
# Option c -> There are 20 students in the class, with 10 who play at least one sport.
# Option b -> TypeError: can only concatenate str (not "int") to str

# ==============================================================================
# Answer: a. print(string.format(a,b)) – values are inserted in the order of the {} placeholders (10, then 20). Option c swaps them; option b raises TypeError.
# ==============================================================================

# ==============================================================================
# ---
# ## Q3. Printing a double-quoted string inside a regular string (escape character)
# Sample output = It goes without saying, "Time is Money", and none can deny it.
#
# - a. print("It goes without saying, \"Time is Money\", and none can deny it.")
# - b. print("It goes without saying, \Time is Money\, and none can deny it.")
# - c. print("It goes without saying" + "Time is Money" + "and none can deny it.")
# - d. None of the above.
# ==============================================================================

# Option a: I am escaping each inner double quote with a backslash, so Python prints it as a normal character
print("Option a ->", "It goes without saying, \"Time is Money\", and none can deny it.")

# Option c: plain concatenation; it never adds the quote characters (nor the spaces/commas)
print("Option c ->", "It goes without saying" + "Time is Money" + "and none can deny it.")

# Option b: '\T' is not a valid escape and no quote characters are produced, so it cannot give the sample output
print("Option b -> uses '\\T' (invalid escape) and prints no quotation marks at all")

# ----- OUTPUT -----
# Option a -> It goes without saying, "Time is Money", and none can deny it.
# Option c -> It goes without sayingTime is Moneyand none can deny it.
# Option b -> uses '\T' (invalid escape) and prints no quotation marks at all

# ==============================================================================
# Answer: a – \" is the escape sequence that prints a literal double quote inside a double-quoted string. (The .md shows typographic quotes “ ”; in real code the escape is written with the normal \".)
# ==============================================================================

# ==============================================================================
# ---
# ## Q4. What will be the output of the following code?
# python
# x = lambda a,b: a//b
# x(10,3)
#
# - a. 3.3333333333
# - b. 3
# - c. 30
# - d. 1000
# ==============================================================================

# I am defining the lambda exactly as given; '//' is floor (integer) division
x = lambda a, b: a // b

print("x(10, 3) =", x(10, 3))
print("For comparison, 10 / 3 (true division) =", 10 / 3)

# ----- OUTPUT -----
# x(10, 3) = 3
# For comparison, 10 / 3 (true division) = 3.3333333333333335

# ==============================================================================
# Answer: b. 3 – // floors the result, so 10 // 3 = 3 (not 3.333…).
# ==============================================================================

# ==============================================================================
# ---
# ## Q5. What will be the output of the following code?
# python
# A = 10
# B = 12
# print("Smaller") if A == B else print("Greater") if A < B else print("True")
#
# - a. True
# - b. Smaller
# - c. Greater
# - d. None of the above
# ==============================================================================

# I am using the same variables as the question
A = 10
B = 12

# The chained conditional expression is read as:
#   print("Smaller") if A == B else ( print("Greater") if A < B else print("True") )
# A == B is False  ->  go to the inner expression;  A < B (10 < 12) is True  ->  print("Greater")
print("Smaller") if A == B else print("Greater") if A < B else print("True")

# ----- OUTPUT -----
# Greater

# ==============================================================================
# Answer: c. Greater – A == B is False, then A < B is True, so print("Greater") runs.
# ==============================================================================

# ==============================================================================
# ---
# ## Q6. What will be the output of the following code?
# *(The code snippet is missing in the .md file – only the options survived.)*
#
# - a. [2 7 3 5 4 6]
# - b. TypeError
# - c. NameError: name 'numpy' is not defined
# - d. None of the above
# ==============================================================================

# The original snippet is not in the file, so I demonstrate how each option can arise with NumPy.
import numpy as np                      # I am importing NumPy under the alias 'np'

# Scenario for option a: the array is built correctly through the alias and printed
arr = np.array([2, 7, 3, 5, 4, 6])
print("Option a style output :", arr)

# Scenario for option c: the alias 'np' was imported, but the code calls the full name 'numpy'
try:
    arr2 = numpy.array([2, 7, 3, 5, 4, 6])
except NameError as err:
    print("Option c style output : NameError:", err)

# ----- OUTPUT -----
# Option a style output : [2 7 3 5 4 6]
# Option c style output : NameError: name 'numpy' is not defined

# ==============================================================================
# Provisional answer: c. NameError: name 'numpy' is not defined  *(best inference, not verifiable)* – the option list pairs a printed array with a NameError, which is the classic trap when the library is imported as np but used as numpy. Please send the original code to confirm.
# ==============================================================================

# ==============================================================================
# ---
# ## Q7. Slice the substring "Learn"
# Create a string called string with the value as "MachineLearning". Which code(s) is/are appropriate to slice the substring "Learn"?
#
# - a. string[slice(13,8,1)]
# - b. string[slice(1,8,1)]
# - c. string[8:14]
# - d. string[slice(8,13,1)]
# ==============================================================================

# The options use start index 8 for 'L'. That only fits "Machine Learning" WITH a space
# (the space was lost when the assignment was converted to .md), so I test both versions.
for string in ["Machine Learning", "MachineLearning"]:
    print(f"string = {string!r}")
    print("  a. string[slice(13,8,1)] ->", repr(string[slice(13, 8, 1)]))   # start > stop with step +1 -> empty
    print("  b. string[slice(1,8,1)]  ->", repr(string[slice(1, 8, 1)]))
    print("  c. string[8:14]          ->", repr(string[8:14]))
    print("  d. string[slice(8,13,1)] ->", repr(string[slice(8, 13, 1)]))
    print()

# ----- OUTPUT -----
# string = 'Machine Learning'
#   a. string[slice(13,8,1)] -> ''
#   b. string[slice(1,8,1)]  -> 'achine '
#   c. string[8:14]          -> 'Learni'
#   d. string[slice(8,13,1)] -> 'Learn'
#
# string = 'MachineLearning'
#   a. string[slice(13,8,1)] -> ''
#   b. string[slice(1,8,1)]  -> 'achineL'
#   c. string[8:14]          -> 'earnin'
#   d. string[slice(8,13,1)] -> 'earni'

# ==============================================================================
# Answer: d. string[slice(8,13,1)] – with the string "Machine Learning" (space at index 7, L at index 8) it returns 'Learn'.
# Note: for the literal space-less "MachineLearning", L sits at index 7 and none of the four options would work, so the question clearly intends the spaced string.
# ==============================================================================

# ==============================================================================
# ---
# ## Q8. Sequence from 10 to 25, increment by 4 – index of the value 18?
# - a. 3
# - b. 2
# - c. 0
# - d. 1
# ==============================================================================

# I am creating the sequence 10 -> 25 with a step of 4 (range stops BEFORE 26, so 25 is included in the limit)
sequence = list(range(10, 26, 4))
print("Sequence :", sequence)

# I am finding the index of 18
print("Index of 18 :", sequence.index(18))

# ----- OUTPUT -----
# Sequence : [10, 14, 18, 22]
# Index of 18 : 2

# ==============================================================================
# Answer: b. 2 – the sequence is [10, 14, 18, 22], so 18 is at index 2.
# ==============================================================================

# ==============================================================================
# ---
# ## Q9. Which of the following is true with respect to the below codes?
# *(The code with num1 and num2 is missing in the .md file.)*
#
# - a. num1 = num2
# - b. num1 ≠ num2
# - c. num1 < num2
# - d. num1 > num2
# ==============================================================================

# The snippet that defines num1 and num2 is not in the file, so I built a small helper that decides
# which option is true for ANY pair of values. The pair below is only a DEMO to show the helper works.
def which_option_is_true(num1, num2):
    # I check each option exactly as written in the question
    print(f"num1 = {num1!r}, num2 = {num2!r}")
    print("  a. num1 == num2 :", num1 == num2)
    print("  b. num1 != num2 :", num1 != num2)
    print("  c. num1 <  num2 :", num1 < num2)
    print("  d. num1 >  num2 :", num1 > num2)

which_option_is_true(10, 10.0)   # demo only (NOT the assignment's values)

# ----- OUTPUT -----
# num1 = 10, num2 = 10.0
#   a. num1 == num2 : True
#   b. num1 != num2 : False
#   c. num1 <  num2 : False
#   d. num1 >  num2 : False

# ==============================================================================
# Answer: needs the original snippet. Paste the num1 / num2 code (or screenshot) and which_option_is_true(num1, num2) above tells the correct option instantly.
# ==============================================================================

# ==============================================================================
# ---
# ## Q10. A Python NameError exception is raised when:
# - a. Trying to access a variable which has not been defined
# - b. Trying to access a key in a dictionary that does not exist
# - c. Accessing a column with misspelled column name
# - d. Accessing the function from a module that has not been imported
# ==============================================================================

# Option a: using a variable that was never defined
try:
    print(undefined_variable)
except NameError as err:
    print("a ->", type(err).__name__, ":", err)

# Option b: a missing dictionary key raises KeyError (NOT NameError)
try:
    {"x": 1}["y"]
except Exception as err:
    print("b ->", type(err).__name__, ":", err)

# Option c: a misspelled column name (e.g. in pandas) also raises KeyError, not NameError
try:
    {"salary": [1, 2]}["salry"]          # dict stands in for a DataFrame column lookup
except Exception as err:
    print("c ->", type(err).__name__, ":", err)

# Option d: calling a function of a module that was never imported
try:
    statistics.mean([1, 2, 3])           # I deliberately did NOT import 'statistics'
except NameError as err:
    print("d ->", type(err).__name__, ":", err)

# ----- OUTPUT -----
# a -> NameError : name 'undefined_variable' is not defined
# b -> KeyError : 'y'
# c -> KeyError : 'salry'
# d -> NameError : name 'statistics' is not defined

# ==============================================================================
# Answer: a and d – both raise NameError. Options b and c raise KeyError.
# ==============================================================================

# ==============================================================================
# ---
# ## Q11. What type of exception will be raised for the code given below?
# *(The code is missing in the .md file.)*
#
# - a. NameError
# - b. KeyError
# - c. ValueError
# - d. AttributeError
# ==============================================================================

# The snippet is not in the file, so I show the one-line trigger for EACH option to identify the exception quickly.
triggers = {
    "a. NameError":      lambda: undefined_name,
    "b. KeyError":       lambda: {"a": 1}["b"],
    "c. ValueError":     lambda: int("abc"),
    "d. AttributeError": lambda: "text".no_such_method(),
}
for label, func in triggers.items():
    try:
        func()
    except Exception as err:
        print(f"{label:<18} -> raised {type(err).__name__}: {err}")

# ----- OUTPUT -----
# a. NameError       -> raised NameError: name 'undefined_name' is not defined
# b. KeyError        -> raised KeyError: 'b'
# c. ValueError      -> raised ValueError: invalid literal for int() with base 10: 'abc'
# d. AttributeError  -> raised AttributeError: 'str' object has no attribute 'no_such_method'

# ==============================================================================
# Answer: needs the original snippet. Match the error your code produces with the table printed above.
# ==============================================================================

# ==============================================================================
# ---
# ## Q12. A FileNotFoundError exception is raised by operating system errors when:
# - a. Trying to create a file or directory which already exists
# - b. A file or directory is requested but does not exist in the working directory
# - c. Trying to run an operation without the adequate access rights
# - d. A directory operation, os.listdir(), is requested on something which is not a directory
# ==============================================================================

# I am requesting a file that does not exist in the working directory
try:
    open("this_file_does_not_exist.txt")
except FileNotFoundError as err:
    print("b ->", type(err).__name__, ":", err)

# The other options map to different exceptions (shown for reference)
mapping = {"a": "FileExistsError", "c": "PermissionError", "d": "NotADirectoryError"}
for option, exc_name in mapping.items():
    print(f"{option} -> {exc_name} (not FileNotFoundError)")

# ----- OUTPUT -----
# b -> FileNotFoundError : [Errno 2] No such file or directory: 'this_file_does_not_exist.txt'
# a -> FileExistsError (not FileNotFoundError)
# c -> PermissionError (not FileNotFoundError)
# d -> NotADirectoryError (not FileNotFoundError)

# ==============================================================================
# Answer: b – a file/directory is requested but does not exist.
# ==============================================================================

# ==============================================================================
# ---
# ## Q13. Consider a variable Z. The value of Z is "ID-5632". Data type of Z is:
# - a. Complex
# - b. Character
# - c. Integer
# - d. Boolean
# ==============================================================================

# I am creating Z and checking its type
Z = "ID-5632"
print("type(Z)            :", type(Z))
print("Is it an int?      :", isinstance(Z, int))
print("Is it a bool?      :", isinstance(Z, bool))
print("Is it a complex?   :", isinstance(Z, complex))
print("Is it a str (text)?:", isinstance(Z, str))

# ----- OUTPUT -----
# type(Z)            : <class 'str'>
# Is it an int?      : False
# Is it a bool?      : False
# Is it a complex?   : False
# Is it a str (text)?: True

# ==============================================================================
# Answer: b. Character – Python has no separate char type; text (characters) is stored as str, which is the only option that fits.
# ==============================================================================

# ==============================================================================
# ---
# ## Q14. Which of the following variable(s) are character data type?
# - a. K = "4"
# - b. J = "Welcome"
# - c. L = "?"
# - d. All of the above
# ==============================================================================

# I am creating the three variables from the question and checking their types
K = "4"
J = "Welcome"
L = "?"
for name, value in {"K": K, "J": J, "L": L}.items():
    print(f"{name} = {value!r:<10} -> {type(value).__name__}")

# ----- OUTPUT -----
# K = '4'        -> str
# J = 'Welcome'  -> str
# L = '?'        -> str

# ==============================================================================
# Answer: d. All of the above – anything inside quotes is text (str), even digits or symbols.
# ==============================================================================

# ==============================================================================
# ---
# ## Q15. Choose the symbol/s that does not have the ability to convert any values to string?
# - a. ( )
# - b. " "
# - c. {}
# - d. #
# ==============================================================================

value = 123      # I am using a number that I want to turn into text

print("a. ( )  -> str(value)        :", repr(str(value)), type(str(value)).__name__)   # str() call uses parentheses
print("b. \" \"  -> \"123\" literal    :", repr("123"), type("123").__name__)            # quotes create text
print("c. {}    -> f\"{value}\"        :", repr(f"{value}"), type(f"{value}").__name__)  # braces insert value as text

# d. '#' only starts a comment: Python ignores everything after it, so nothing gets converted.
print("d. #     -> comment only, no conversion happens")

# ----- OUTPUT -----
# a. ( )  -> str(value)        : '123' str
# b. " "  -> "123" literal    : '123' str
# c. {}    -> f"{value}"        : '123' str
# d. #     -> comment only, no conversion happens

# ==============================================================================
# Answer: d. # – it just starts a comment; the others take part in turning values into strings (str(), quotes, {} placeholders).
# ==============================================================================

# ==============================================================================
# ---
# ## Q16. Create a dictionary Country mapping countries to capitals, then find 2 commands to replace "Marseilles" with "Paris"
#
# | Country | India | China | Japan | Qatar | France |
# |---|---|---|---|---|---|
# | State | Delhi | Beijing | Tokyo | Doha | Marseilles |
# ==============================================================================

# I am creating the dictionary exactly as given
Country = {"India": "Delhi", "China": "Beijing", "Japan": "Tokyo", "Qatar": "Doha", "France": "Marseilles"}
print("Original      :", Country)

# Command 1: I am re-assigning the value of the key directly
Country["France"] = "Paris"
print("After command 1:", Country)

# I am resetting the value so that I can show the second command on the original data
Country["France"] = "Marseilles"

# Command 2: I am using the update() method
Country.update({"France": "Paris"})
print("After command 2:", Country)

# ----- OUTPUT -----
# Original      : {'India': 'Delhi', 'China': 'Beijing', 'Japan': 'Tokyo', 'Qatar': 'Doha', 'France': 'Marseilles'}
# After command 1: {'India': 'Delhi', 'China': 'Beijing', 'Japan': 'Tokyo', 'Qatar': 'Doha', 'France': 'Paris'}
# After command 2: {'India': 'Delhi', 'China': 'Beijing', 'Japan': 'Tokyo', 'Qatar': 'Doha', 'France': 'Paris'}

# ==============================================================================
# Answer – two commands:
# 1. Country["France"] = "Paris"
# 2. Country.update({"France": "Paris"})
# ==============================================================================

# ==============================================================================
# ---
# ## Q17. Create the tuples and identify which code does not work on a tuple
# python
# tuple_1 = (1,5,6,7,8)
# tuple_2 = (8,9,4)
#
# - a. sum(tuple_1)
# - b. len(tuple_2)
# - c. tuple_2 + tuple_1
# - d. tuple_1[3] = 45
# ==============================================================================

# I am creating the two tuples from the question
tuple_1 = (1, 5, 6, 7, 8)
tuple_2 = (8, 9, 4)

print("a. sum(tuple_1)      ->", sum(tuple_1))
print("b. len(tuple_2)      ->", len(tuple_2))
print("c. tuple_2 + tuple_1 ->", tuple_2 + tuple_1)

# d. tuples are immutable, so item assignment must fail
try:
    tuple_1[3] = 45
except TypeError as err:
    print("d. tuple_1[3] = 45   -> TypeError:", err)

# ----- OUTPUT -----
# a. sum(tuple_1)      -> 27
# b. len(tuple_2)      -> 3
# c. tuple_2 + tuple_1 -> (8, 9, 4, 1, 5, 6, 7, 8)
# d. tuple_1[3] = 45   -> TypeError: 'tuple' object does not support item assignment

# ==============================================================================
# Answer: d. tuple_1[3] = 45 – tuples are immutable, so item assignment raises TypeError.
# ==============================================================================

# ==============================================================================
# ---
# ## Q18. How many elements in the following data structure?
# *(The data structure and the options are missing in the .md file – probably an image in the original PDF.)*
# ==============================================================================

# The data structure is not in the file. I wrote a small helper that counts BOTH the top-level
# elements and every element inside nested containers, so either interpretation can be answered at once.
def count_elements(structure):
    top_level = len(structure)
    def deep(obj):
        if isinstance(obj, dict):                      # a dict contributes one element per value
            return sum(deep(v) for v in obj.values())
        if isinstance(obj, (list, tuple, set)):
            return sum(deep(i) for i in obj)
        return 1
    return top_level, deep(structure)

demo = [1, [2, 3], (4, 5, 6)]                      # DEMO ONLY - not the assignment's data
print("Demo structure :", demo)
print("(top-level, total leaf elements) =", count_elements(demo))

# ----- OUTPUT -----
# Demo structure : [1, [2, 3], (4, 5, 6)]
# (top-level, total leaf elements) = (3, 6)

# ==============================================================================
# Answer: needs the original data structure. Pass it to count_elements(...) to get the top-level count and the total count.
# ==============================================================================

# ==============================================================================
# ---
# ## Q19. Write a function which finds all Pythagorean triplets of triangles whose sides are no greater than a natural number N.
# ==============================================================================

from math import isqrt          # I am importing isqrt for an exact integer square root

def pythagorean_triplets(N):
    # I return every (a, b, c) with a < b < c <= N and a^2 + b^2 = c^2
    if not isinstance(N, int) or N < 1:
        raise ValueError("N must be a natural number (1, 2, 3, ...)")
    triplets = []
    for a in range(1, N + 1):
        for b in range(a + 1, N + 1):
            c_squared = a * a + b * b
            c = isqrt(c_squared)                 # exact integer root, no floating-point error
            if c > N:
                break                            # c only grows with b, so I can stop this inner loop early
            if c * c == c_squared:
                triplets.append((a, b, c))
    return triplets

# I am testing the function with several values of N
for N in (4, 5, 20, 30):
    result = pythagorean_triplets(N)
    print(f"N = {N:>2} -> {len(result)} triplet(s): {result}")

# Cross-check: every triplet really satisfies a^2 + b^2 = c^2 and stays within N
assert all(a*a + b*b == c*c and c <= 30 for a, b, c in pythagorean_triplets(30))
print("Sanity check passed: all triplets valid")

# ----- OUTPUT -----
# N =  4 -> 0 triplet(s): []
# N =  5 -> 1 triplet(s): [(3, 4, 5)]
# N = 20 -> 6 triplet(s): [(3, 4, 5), (5, 12, 13), (6, 8, 10), (8, 15, 17), (9, 12, 15), (12, 16, 20)]
# N = 30 -> 11 triplet(s): [(3, 4, 5), (5, 12, 13), (6, 8, 10), (7, 24, 25), (8, 15, 17), (9, 12, 15), (10, 24, 26), (12, 16, 20), (15, 20, 25), (18, 24, 30), (20, 21, 29)]
# Sanity check passed: all triplets valid

# ==============================================================================
# Answer: pythagorean_triplets(N) above returns all (a, b, c) with a < b < c ≤ N; e.g. for N = 20 it gives (3,4,5), (5,12,13), (6,8,10), (8,15,17), (9,12,15), (12,16,20).
# ==============================================================================

# ==============================================================================
# ---
# ## Final Answer Key
#
# | Q | Answer | Q | Answer |
# |---|---|---|---|
# | 1 | b (162.89) | 11 | needs original code |
# | 2 | a | 12 | b |
# | 3 | a | 13 | b |
# | 4 | b (3) | 14 | d |
# | 5 | c (Greater) | 15 | d |
# | 6 | c (provisional) | 16 | Country["France"]="Paris" / .update() |
# | 7 | d | 17 | d |
# | 8 | b (index 2) | 18 | needs original structure |
# | 9 | needs original code | 19 | function implemented |
# | 10 | a and d | | |
#
# *Prepared by Prithu Sarkar*
# ==============================================================================
