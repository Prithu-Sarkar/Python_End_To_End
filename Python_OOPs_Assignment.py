"""
Python OOPs Assignment
Author : Prithu Sarkar

Every question is stated first (as comments), followed by my answer code.
The real output of each answer is saved right below it under "# ----- OUTPUT -----".
"""

# ==============================================================================
# # Python OOPs Assignment
#
# Author / Developer: Prithu Sarkar
# Source: Intellipaat – Python OOPs Assignment (OOPs-Assignment.md)
# Format: each question is stated first, then my answer code (with its output), then a short note.
#
# > Programs that normally ask for keyboard input (Q1 and Q4) run here with simulated input so the output is
# > reproducible. Set USE_SIMULATED_INPUT = False in those cells to type the values yourself.
# ==============================================================================

# ==============================================================================
# ---
# ## Q1. Write a Python program to demonstrate multiple inheritance.
# 1. Employee class has 3 data members EmployeeID, Gender (String), Salary and PerformanceRating (out of 5) of type int. It has a get() function to get these details from the user.
# 2. JoiningDetail class has a data member DateOfJoining of type Date and a function getDoJ to get the date of joining of employees.
# 3. Information class uses the marks from Employee class and the DateOfJoining date from the JoiningDetail class to calculate the top 3 employees based on their ratings and then display, using readData, all the details on these employees in ascending order of their Date Of Joining.
# ==============================================================================

from datetime import date, datetime


class Employee:
    # I am creating the Employee class that holds the employee data
    def __init__(self):
        super().__init__()               # cooperative call so that multiple inheritance works smoothly
        self.EmployeeID = None
        self.Gender = None
        self.Salary = None
        self.PerformanceRating = None

    def get(self):
        # I am reading all the employee details from the user
        self.EmployeeID = int(input("Enter Employee ID: "))
        self.Gender = input("Enter Gender: ").strip()
        self.Salary = int(input("Enter Salary: "))
        rating = int(input("Enter Performance Rating (0-5): "))
        if not 0 <= rating <= 5:
            raise ValueError("Performance rating must be between 0 and 5")
        self.PerformanceRating = rating


class JoiningDetail:
    # I am creating the JoiningDetail class that holds the date of joining
    def __init__(self):
        super().__init__()
        self.DateOfJoining = None

    def getDoJ(self):
        # I am reading the date as YYYY-MM-DD and converting it to a real date object
        text = input("Enter Date of Joining (YYYY-MM-DD): ").strip()
        self.DateOfJoining = datetime.strptime(text, "%Y-%m-%d").date()


class Information(Employee, JoiningDetail):
    # I am inheriting from BOTH parents -> this is multiple inheritance
    def collect(self):
        self.get()        # method from Employee
        self.getDoJ()     # method from JoiningDetail

    @staticmethod
    def readData(employees):
        # Step 1: top 3 by rating (highest first); on equal rating the earlier joiner ranks higher
        top3 = sorted(employees, key=lambda e: (-e.PerformanceRating, e.DateOfJoining))[:3]
        # Step 2: display those 3 in ASCENDING order of Date Of Joining
        top3 = sorted(top3, key=lambda e: e.DateOfJoining)
        print(f"{'EmpID':<7}{'Gender':<9}{'Salary':<9}{'Rating':<8}{'Date Of Joining'}")
        print("-" * 48)
        for e in top3:
            print(f"{e.EmployeeID:<7}{e.Gender:<9}{e.Salary:<9}{e.PerformanceRating:<8}{e.DateOfJoining}")


# ---- Input handling: simulated by default so that the output is reproducible ----
USE_SIMULATED_INPUT = True
simulated_values = [
    "101", "Male",   "55000", "4", "2019-03-15",
    "102", "Female", "72000", "5", "2018-07-01",
    "103", "Male",   "48000", "3", "2021-01-10",
    "104", "Female", "65000", "5", "2020-11-23",
    "105", "Male",   "51000", "4", "2017-05-30",
    "106", "Female", "80000", "2", "2016-09-12",
]

if USE_SIMULATED_INPUT:
    _it = iter(simulated_values)
    def input(prompt=""):                 # I shadow input() so the typed answers are echoed like a real session
        value = next(_it)
        print(f"{prompt}{value}")
        return value

employees = []
for i in range(6):
    print(f"--- Employee {i + 1} ---")
    emp = Information()
    emp.collect()
    employees.append(emp)

if USE_SIMULATED_INPUT:
    del input                             # I restore the built-in input()

print("\nTop 3 employees by rating, shown in ascending order of Date Of Joining:")
Information.readData(employees)
print("\nMRO (method resolution order):", [c.__name__ for c in Information.__mro__])

# ----- OUTPUT -----
# --- Employee 1 ---
# Enter Employee ID: 101
# Enter Gender: Male
# Enter Salary: 55000
# Enter Performance Rating (0-5): 4
# Enter Date of Joining (YYYY-MM-DD): 2019-03-15
# --- Employee 2 ---
# Enter Employee ID: 102
# Enter Gender: Female
# Enter Salary: 72000
# Enter Performance Rating (0-5): 5
# Enter Date of Joining (YYYY-MM-DD): 2018-07-01
# --- Employee 3 ---
# Enter Employee ID: 103
# Enter Gender: Male
# Enter Salary: 48000
# Enter Performance Rating (0-5): 3
# Enter Date of Joining (YYYY-MM-DD): 2021-01-10
# --- Employee 4 ---
# Enter Employee ID: 104
# Enter Gender: Female
# Enter Salary: 65000
# Enter Performance Rating (0-5): 5
# Enter Date of Joining (YYYY-MM-DD): 2020-11-23
# --- Employee 5 ---
# Enter Employee ID: 105
# Enter Gender: Male
# Enter Salary: 51000
# Enter Performance Rating (0-5): 4
# Enter Date of Joining (YYYY-MM-DD): 2017-05-30
# --- Employee 6 ---
# Enter Employee ID: 106
# Enter Gender: Female
# Enter Salary: 80000
# Enter Performance Rating (0-5): 2
# Enter Date of Joining (YYYY-MM-DD): 2016-09-12
#
# Top 3 employees by rating, shown in ascending order of Date Of Joining:
# EmpID  Gender   Salary   Rating  Date Of Joining
# ------------------------------------------------
# 105    Male     51000    4       2017-05-30
# 102    Female   72000    5       2018-07-01
# 104    Female   65000    5       2020-11-23
#
# MRO (method resolution order): ['Information', 'Employee', 'JoiningDetail', 'object']

# ==============================================================================
# Note: ratings are 5 (ID 102), 5 (ID 104), then a 4–4 tie between ID 101 and 105 – the tie is broken by the earlier joining date (105). The three winners are then printed oldest-joiner first: 105 → 102 → 104.
# ==============================================================================

# ==============================================================================
# ---
# ## Q2. Write a Python program to demonstrate polymorphism.
# - Class Vehicle with a parameterized function Fare that takes input value as fare and returns it to calling objects.
# - Create five separate variables Bus, Car, Train, Truck and Ship that call the Fare function.
# - Use a third variable TotalFare to store the sum of fare for each vehicle type.
# - Print the TotalFare.
# ==============================================================================

class Vehicle:
    # I am creating the base class with the parameterized Fare() function
    def Fare(self, fare):
        return fare


# Polymorphism: every child overrides Fare() with its own behaviour, but all are called the same way
class BusVehicle(Vehicle):
    def Fare(self, fare):
        print(f"Bus fare   received: {fare}")
        return super().Fare(fare)

class CarVehicle(Vehicle):
    def Fare(self, fare):
        print(f"Car fare   received: {fare}")
        return super().Fare(fare)

class TrainVehicle(Vehicle):
    def Fare(self, fare):
        print(f"Train fare received: {fare}")
        return super().Fare(fare)

class TruckVehicle(Vehicle):
    def Fare(self, fare):
        print(f"Truck fare received: {fare}")
        return super().Fare(fare)

class ShipVehicle(Vehicle):
    def Fare(self, fare):
        print(f"Ship fare  received: {fare}")
        return super().Fare(fare)


# I am creating the five variables, each one calls its own Fare()
Bus   = BusVehicle().Fare(50)
Car   = CarVehicle().Fare(120)
Train = TrainVehicle().Fare(300)
Truck = TruckVehicle().Fare(800)
Ship  = ShipVehicle().Fare(1500)

# I am storing the sum of all fares in TotalFare
TotalFare = Bus + Car + Train + Truck + Ship
print("\nBus, Car, Train, Truck, Ship =", Bus, Car, Train, Truck, Ship)
print("TotalFare =", TotalFare)
assert TotalFare == 50 + 120 + 300 + 800 + 1500

# ----- OUTPUT -----
# Bus fare   received: 50
# Car fare   received: 120
# Train fare received: 300
# Truck fare received: 800
# Ship fare  received: 1500
#
# Bus, Car, Train, Truck, Ship = 50 120 300 800 1500
# TotalFare = 2770

# ==============================================================================
# Note: 50 + 120 + 300 + 800 + 1500 = 2770.
# ==============================================================================

# ==============================================================================
# ---
# ## Q3. Cricket series – highest score by an individual cricketer
# Test Match 1: Dhoni : 56, Balaji : 94  |  Test Match 2: Balaji : 80, Dravid : 105
#
# Calculate the highest number of runs scored by an individual cricketer in both of the matches. Create a Python function Max_Score(M) that reads a dictionary M that recognizes the player with the highest score. This function will return (Top player, Total Score).
#
# Input : Max_Score({'test1':{'Dhoni':56, 'Balaji':85}, 'test2':{'Dhoni':87, 'Balaji':200}})
# Output : ('Balaji', 200)
# ==============================================================================

def Max_Score(M):
    # I am finding the highest individual score across all the matches in the dictionary
    top_player, top_score = None, -1
    for match, scores in M.items():
        for player, runs in scores.items():
            if runs > top_score:
                top_player, top_score = player, runs
    return (top_player, top_score)


def Max_Total_Score(M):
    # Extra: I also provide the player with the highest SUM over all matches (the question's text is ambiguous)
    totals = {}
    for scores in M.values():
        for player, runs in scores.items():
            totals[player] = totals.get(player, 0) + runs
    best = max(totals, key=totals.get)
    return (best, totals[best])


# 1) The sample from the question -> expected ('Balaji', 200)
sample = {'test1': {'Dhoni': 56, 'Balaji': 85}, 'test2': {'Dhoni': 87, 'Balaji': 200}}
print("Sample input  :", sample)
print("Max_Score     :", Max_Score(sample))
assert Max_Score(sample) == ('Balaji', 200)

# 2) The actual series data described in the question
series = {'test1': {'Dhoni': 56, 'Balaji': 94}, 'test2': {'Balaji': 80, 'Dravid': 105}}
print("\nSeries data   :", series)
print("Max_Score (highest single score) :", Max_Score(series))
print("Max_Total_Score (sum of matches) :", Max_Total_Score(series))

# ----- OUTPUT -----
# Sample input  : {'test1': {'Dhoni': 56, 'Balaji': 85}, 'test2': {'Dhoni': 87, 'Balaji': 200}}
# Max_Score     : ('Balaji', 200)
#
# Series data   : {'test1': {'Dhoni': 56, 'Balaji': 94}, 'test2': {'Balaji': 80, 'Dravid': 105}}
# Max_Score (highest single score) : ('Dravid', 105)
# Max_Total_Score (sum of matches) : ('Balaji', 174)

# ==============================================================================
# Note: the question's sample output ('Balaji', 200) is the highest *single* score (his two-match sum would be 285), so Max_Score follows that and reproduces the sample exactly. I also added Max_Total_Score for the "total" reading. For the real series data: highest single score = Dravid, 105; highest total = Balaji, 174.
# ==============================================================================

# ==============================================================================
# ---
# ## Q4. Simple card game
# 8 cards are randomly chosen from a deck. The first card is shown face up. The player predicts whether the next card is higher or lower than the current one. Correct guess = +20 points, incorrect = −15 points. If the next card has the same value, the player is incorrect.
# ==============================================================================

import random


class CardGame:
    # I am building the card game as a class
    SUITS = ["Hearts", "Diamonds", "Clubs", "Spades"]
    RANKS = {"2": 2, "3": 3, "4": 4, "5": 5, "6": 6, "7": 7, "8": 8, "9": 9,
             "10": 10, "J": 11, "Q": 12, "K": 13, "A": 14}
    WIN_POINTS, LOSE_POINTS = 20, -15

    def __init__(self, seed=None):
        deck = [(rank, suit) for suit in self.SUITS for rank in self.RANKS]     # 52 cards
        self.cards = random.Random(seed).sample(deck, 8)                        # 8 random, no repeats
        self.score = 0

    @staticmethod
    def points(current_value, next_value, guess):
        # Equal values are always wrong; otherwise compare with the guess
        if next_value == current_value:
            return CardGame.LOSE_POINTS
        correct = (next_value > current_value) if guess == "higher" else (next_value < current_value)
        return CardGame.WIN_POINTS if correct else CardGame.LOSE_POINTS

    def play(self, get_guess):
        value = lambda card: self.RANKS[card[0]]
        current = self.cards[0]
        print(f"First card (face up): {current[0]} of {current[1]}")
        for nxt in self.cards[1:]:
            guess = get_guess(current)
            change = self.points(value(current), value(nxt), guess)
            self.score += change
            result = "CORRECT" if change > 0 else "WRONG"
            print(f"  You said {guess:<6} | next card: {nxt[0]} of {nxt[1]:<8} -> {result} ({change:+d}) | score = {self.score}")
            current = nxt
        print(f"Game over! Final score: {self.score}")


# ---- Rule tests (including the tie rule) ----
assert CardGame.points(3, 9, "higher") == 20
assert CardGame.points(3, 9, "lower") == -15
assert CardGame.points(9, 3, "lower") == 20
assert CardGame.points(5, 5, "higher") == -15      # same value -> incorrect
assert CardGame.points(5, 5, "lower") == -15       # same value -> incorrect
print("Scoring rule tests passed (correct +20, wrong -15, tie = wrong)\n")

# ---- Play a full game: simulated guesses by default, real input when switched off ----
USE_SIMULATED_INPUT = True
game = CardGame(seed=7)

if USE_SIMULATED_INPUT:
    scripted = iter(["higher", "lower", "higher", "lower", "higher", "lower", "higher"])
    guess_source = lambda card: next(scripted)
else:
    def guess_source(card):
        while True:
            g = input(f"Is the next card higher or lower than {card[0]}? ").strip().lower()
            if g in ("higher", "lower"):
                return g
            print("Please type 'higher' or 'lower'.")

game.play(guess_source)

# ----- OUTPUT -----
# Scoring rule tests passed (correct +20, wrong -15, tie = wrong)
#
# First card (face up): 9 of Diamonds
#   You said higher | next card: J of Hearts   -> CORRECT (+20) | score = 20
#   You said lower  | next card: A of Diamonds -> WRONG (-15) | score = 5
#   You said higher | next card: 4 of Spades   -> WRONG (-15) | score = -10
#   You said lower  | next card: 5 of Hearts   -> WRONG (-15) | score = -25
#   You said higher | next card: 6 of Hearts   -> CORRECT (+20) | score = -5
#   You said lower  | next card: 10 of Clubs    -> WRONG (-15) | score = -20
#   You said higher | next card: 8 of Hearts   -> WRONG (-15) | score = -35
# Game over! Final score: -35

# ==============================================================================
# Note: there are 8 cards, so the player makes 7 predictions. The tie rule and scoring are verified with assertions before the game runs.
# ==============================================================================

# ==============================================================================
# ---
# ## Q5. Dictionary Car_0
# Create an empty dictionary called Car_0. Then fill it with keys: color, speed, X_position and Y_position.
# car_0 = {'x_position': 10, 'y_position': 72, 'speed': 'medium'}
# a) slow → X_pos += 2  b) medium → X_pos += 9  c) fast → X_pos += 22. Print the modified dictionary.
# ==============================================================================

# I am creating the empty dictionary first and then filling it with the four keys
Car_0 = {}
Car_0["color"] = "red"
Car_0["speed"] = "medium"
Car_0["x_position"] = 10
Car_0["y_position"] = 72
print("Filled Car_0 :", Car_0)

def move_car(car):
    # I am incrementing x_position according to the speed
    increments = {"slow": 2, "medium": 9, "fast": 22}
    car["x_position"] += increments[car["speed"]]
    return car

# I am testing all three speeds, each time starting from x_position = 10
for speed in ("slow", "medium", "fast"):
    test_car = {"x_position": 10, "y_position": 72, "speed": speed}
    print(f"speed = {speed:<6} -> modified:", move_car(test_car))

# Finally the exact dictionary given in the question (speed = medium)
car_0 = {"x_position": 10, "y_position": 72, "speed": "medium"}
print("\nQuestion's car_0 modified :", move_car(car_0))
assert car_0["x_position"] == 19

# ----- OUTPUT -----
# Filled Car_0 : {'color': 'red', 'speed': 'medium', 'x_position': 10, 'y_position': 72}
# speed = slow   -> modified: {'x_position': 12, 'y_position': 72, 'speed': 'slow'}
# speed = medium -> modified: {'x_position': 19, 'y_position': 72, 'speed': 'medium'}
# speed = fast   -> modified: {'x_position': 32, 'y_position': 72, 'speed': 'fast'}
#
# Question's car_0 modified : {'x_position': 19, 'y_position': 72, 'speed': 'medium'}

# ==============================================================================
# Note: slow → 12, medium → 19, fast → 32 (starting from 10).
# ==============================================================================

# ==============================================================================
# ---
# ## Q6. Show a basic implementation of abstraction in Python using abstract classes.
# - Create an abstract class in Python.
# - Implement abstraction with the other classes and base class as abstract class.
# ==============================================================================

from abc import ABC, abstractmethod
import math


class Shape(ABC):
    # I am creating the abstract base class: it only declares WHAT must be done
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass

    def describe(self):                  # a normal (concrete) method shared by all children
        print(f"{self.name}: area = {self.area():.2f}, perimeter = {self.perimeter():.2f}")


class Circle(Shape):
    # I implement the abstract methods for a circle
    def __init__(self, radius):
        super().__init__("Circle")
        self.radius = radius
    def area(self):
        return math.pi * self.radius ** 2
    def perimeter(self):
        return 2 * math.pi * self.radius


class Rectangle(Shape):
    def __init__(self, length, width):
        super().__init__("Rectangle")
        self.length, self.width = length, width
    def area(self):
        return self.length * self.width
    def perimeter(self):
        return 2 * (self.length + self.width)


class Square(Shape):
    def __init__(self, side):
        super().__init__("Square")
        self.side = side
    def area(self):
        return self.side ** 2
    def perimeter(self):
        return 4 * self.side


# I am proving that an abstract class cannot be instantiated
try:
    Shape("Generic")
except TypeError as err:
    print("Cannot instantiate abstract class ->", err)

# I am proving that an incomplete child (missing perimeter) is also abstract
class BadShape(Shape):
    def area(self):
        return 0

try:
    BadShape("Bad")
except TypeError as err:
    print("Incomplete child rejected       ->", err)

print()
for shape in (Circle(5), Rectangle(4, 6), Square(3)):
    shape.describe()

# ----- OUTPUT -----
# Cannot instantiate abstract class -> Can't instantiate abstract class Shape without an implementation for abstract methods 'area', 'perimeter'
# Incomplete child rejected       -> Can't instantiate abstract class BadShape without an implementation for abstract method 'perimeter'
#
# Circle: area = 78.54, perimeter = 31.42
# Rectangle: area = 24.00, perimeter = 20.00
# Square: area = 9.00, perimeter = 12.00

# ==============================================================================
# Note: Shape cannot be instantiated; each child must implement area() and perimeter().
# ==============================================================================

# ==============================================================================
# ---
# ## Q7. Create a program in Python to demonstrate polymorphism.
# Make use of private and protected members using Python name-mangling techniques.
# ==============================================================================

class Account:
    # Base class: public, protected (_) and private (__) members
    def __init__(self, owner, balance, bank):
        self.owner = owner              # public
        self._bank = bank               # protected  (single underscore = convention, accessible in subclasses)
        self.__balance = balance        # private    (double underscore -> name-mangled to _Account__balance)

    def get_balance(self):              # controlled access to the private member
        return self.__balance

    def deposit(self, amount):
        self.__balance += amount

    def monthly_interest(self):
        raise NotImplementedError("child classes must implement this")

    def describe(self):
        return f"{self.owner} @ {self._bank}: balance = {self.__balance}"


class SavingsAccount(Account):
    # Polymorphism: same method names, different behaviour
    def monthly_interest(self):
        return self.get_balance() * 0.04 / 12
    def describe(self):
        return "Savings  | " + f"{self.owner} @ {self._bank} (protected, used in child) | balance = {self.get_balance()}"


class CurrentAccount(Account):
    def monthly_interest(self):
        return 0.0                      # current accounts earn no interest
    def describe(self):
        return "Current  | " + f"{self.owner} @ {self._bank} | balance = {self.get_balance()}"


# ---- Polymorphism: one loop, different behaviours ----
accounts = [SavingsAccount("Asha", 12000, "SBI"), CurrentAccount("Ravi", 50000, "HDFC")]
for acc in accounts:
    print(acc.describe(), "| monthly interest =", round(acc.monthly_interest(), 2))

# ---- Name-mangling demonstration ----
acc = accounts[0]
print("\nObject attributes:", acc.__dict__)
try:
    print(acc.__balance)                # direct access to the private name fails
except AttributeError as err:
    print("acc.__balance           -> AttributeError:", err)

print("acc._Account__balance   ->", acc._Account__balance, "(mangled name works)")
print("acc._bank (protected)   ->", acc._bank, "(accessible, by convention only)")

class Snoop(Account):
    def peek(self):
        return self.__balance           # inside Snoop this becomes _Snoop__balance -> not found

try:
    Snoop("Test", 1, "XYZ").peek()
except AttributeError as err:
    print("child using __balance   -> AttributeError:", err)

# ----- OUTPUT -----
# Savings  | Asha @ SBI (protected, used in child) | balance = 12000 | monthly interest = 40.0
# Current  | Ravi @ HDFC | balance = 50000 | monthly interest = 0.0
#
# Object attributes: {'owner': 'Asha', '_bank': 'SBI', '_Account__balance': 12000}
# acc.__balance           -> AttributeError: 'SavingsAccount' object has no attribute '__balance'
# acc._Account__balance   -> 12000 (mangled name works)
# acc._bank (protected)   -> SBI (accessible, by convention only)
# child using __balance   -> AttributeError: 'Snoop' object has no attribute '_Snoop__balance'

# ==============================================================================
# Note: __balance is rewritten to _Account__balance, so even child classes cannot reach it by its short name; _bank is only protected by convention.
# ==============================================================================

# ==============================================================================
# ---
# ## Q8. Squares of a list of 50 natural numbers using map and filter
# Given a list of 50 natural numbers from 1-50, create a function that takes every element and returns the square of each element. Use the Python map and filter methods.
# ==============================================================================

# I am creating the list of 50 natural numbers
numbers = list(range(1, 51))
print("Count of numbers:", len(numbers))

def square_all(nums):
    # filter keeps only valid natural numbers (positive integers); map squares each one
    natural = filter(lambda x: isinstance(x, int) and x > 0, nums)
    return list(map(lambda x: x ** 2, natural))

squares = square_all(numbers)
print("Squares :", squares)

# Cross-check against a list comprehension
assert squares == [i * i for i in range(1, 51)] and len(squares) == 50
print("Cross-check passed: 50 squares, first =", squares[0], ", last =", squares[-1])

# ----- OUTPUT -----
# Count of numbers: 50
# Squares : [1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 121, 144, 169, 196, 225, 256, 289, 324, 361, 400, 441, 484, 529, 576, 625, 676, 729, 784, 841, 900, 961, 1024, 1089, 1156, 1225, 1296, 1369, 1444, 1521, 1600, 1681, 1764, 1849, 1936, 2025, 2116, 2209, 2304, 2401, 2500]
# Cross-check passed: 50 squares, first = 1 , last = 2500

# ==============================================================================
# Note: filter guarantees only natural numbers are processed and map produces the squares (1 … 2500).
# ==============================================================================

# ==============================================================================
# ---
# ## Q9. Create a class Triangle. Its __init__() method should take self, angle1, angle2, angle3 as arguments.
# ## Q10. Create a class variable named number_of_sides and set it equal to 3.
# ## Q11. Create a method named check_angles.
# The sum of a triangle's three angles should return True if the sum is equal to 180, and False otherwise. The method should print whether the angles belong to a triangle or not.
#
# - 11.1 Write methods to verify if the triangle is an acute triangle or obtuse triangle.
# - 11.2 Create an instance of the triangle class and call all the defined methods.
# - 11.3 Create three child classes of the triangle class – isosceles_triangle, right_triangle and equilateral_triangle.
# - 11.4 Define methods which check for their properties.
# ==============================================================================

class Triangle:
    number_of_sides = 3                                   # Q10: class variable shared by all triangles

    def __init__(self, angle1, angle2, angle3):           # Q9: constructor
        self.angle1 = angle1
        self.angle2 = angle2
        self.angle3 = angle3

    def angles(self):
        return (self.angle1, self.angle2, self.angle3)

    def check_angles(self, verbose=True):                 # Q11 (verbose=False lets child checks validate silently)
        valid = sum(self.angles()) == 180
        if not verbose:
            return valid
        if valid:
            print(f"{self.angles()} -> sum is 180: these angles BELONG to a triangle")
        else:
            print(f"{self.angles()} -> sum is {sum(self.angles())}, not 180: NOT a triangle")
        return valid

    def is_acute(self):                                   # Q11.1: all three angles below 90
        result = self.check_angles() and all(a < 90 for a in self.angles())
        print("  Acute triangle? ", result)
        return result

    def is_obtuse(self):                                  # Q11.1: exactly one angle above 90
        result = self.check_angles() and any(a > 90 for a in self.angles())
        print("  Obtuse triangle?", result)
        return result


# ---- Q11.2: create instances and call every method ----
print("number_of_sides (class variable):", Triangle.number_of_sides, "\n")

print("Instance 1: 50, 60, 70")
t1 = Triangle(50, 60, 70)
t1.is_acute(); t1.is_obtuse()

print("\nInstance 2: 30, 40, 110")
t2 = Triangle(30, 40, 110)
t2.is_acute(); t2.is_obtuse()

print("\nInstance 3 (invalid): 90, 60, 50")
t3 = Triangle(90, 60, 50)
t3.is_acute(); t3.is_obtuse()


# ---- Q11.3 / Q11.4: child classes with property checks ----
class isosceles_triangle(Triangle):
    def is_isosceles(self):
        # two (or more) equal angles means two equal sides
        a, b, c = self.angles()
        result = self.check_angles(verbose=False) and (a == b or b == c or a == c)
        print("  Isosceles triangle?", result)
        return result


class right_triangle(Triangle):
    def is_right(self):
        result = self.check_angles(verbose=False) and 90 in self.angles()
        print("  Right triangle?    ", result)
        return result


class equilateral_triangle(Triangle):
    def is_equilateral(self):
        result = self.check_angles(verbose=False) and self.angles() == (60, 60, 60)
        print("  Equilateral triangle?", result)
        return result


print("\n--- Child classes ---")
print("isosceles_triangle(70, 70, 40)");   isosceles_triangle(70, 70, 40).is_isosceles()
print("isosceles_triangle(50, 60, 70)");   isosceles_triangle(50, 60, 70).is_isosceles()
print("right_triangle(90, 30, 60)");       right_triangle(90, 30, 60).is_right()
print("right_triangle(80, 50, 50)");       right_triangle(80, 50, 50).is_right()
print("equilateral_triangle(60, 60, 60)"); equilateral_triangle(60, 60, 60).is_equilateral()
print("equilateral_triangle(70, 60, 50)"); equilateral_triangle(70, 60, 50).is_equilateral()

# ---- Assertions as a cross-check ----
assert t1.is_acute() and not t1.is_obtuse() and t2.is_obtuse() and not t2.is_acute() and not t3.check_angles()
print("\nAll assertions passed")

# ----- OUTPUT -----
# number_of_sides (class variable): 3
#
# Instance 1: 50, 60, 70
# (50, 60, 70) -> sum is 180: these angles BELONG to a triangle
#   Acute triangle?  True
# (50, 60, 70) -> sum is 180: these angles BELONG to a triangle
#   Obtuse triangle? False
#
# Instance 2: 30, 40, 110
# (30, 40, 110) -> sum is 180: these angles BELONG to a triangle
#   Acute triangle?  False
# (30, 40, 110) -> sum is 180: these angles BELONG to a triangle
#   Obtuse triangle? True
#
# Instance 3 (invalid): 90, 60, 50
# (90, 60, 50) -> sum is 200, not 180: NOT a triangle
#   Acute triangle?  False
# (90, 60, 50) -> sum is 200, not 180: NOT a triangle
#   Obtuse triangle? False
#
# --- Child classes ---
# isosceles_triangle(70, 70, 40)
#   Isosceles triangle? True
# isosceles_triangle(50, 60, 70)
#   Isosceles triangle? False
# right_triangle(90, 30, 60)
#   Right triangle?     True
# right_triangle(80, 50, 50)
#   Right triangle?     False
# equilateral_triangle(60, 60, 60)
#   Equilateral triangle? True
# equilateral_triangle(70, 60, 50)
#   Equilateral triangle? False
# (50, 60, 70) -> sum is 180: these angles BELONG to a triangle
#   Acute triangle?  True
# (50, 60, 70) -> sum is 180: these angles BELONG to a triangle
#   Obtuse triangle? False
# (30, 40, 110) -> sum is 180: these angles BELONG to a triangle
#   Obtuse triangle? True
# (30, 40, 110) -> sum is 180: these angles BELONG to a triangle
#   Acute triangle?  False
# (90, 60, 50) -> sum is 200, not 180: NOT a triangle
#
# All assertions passed

# ==============================================================================
# Note: check_angles is reused by every other method, so an invalid angle set (sum ≠ 180) is never classified as acute/obtuse/etc.
# ==============================================================================

# ==============================================================================
# ---
# ## Q12. Create a class isosceles_right_triangle which inherits from isosceles_triangle and right_triangle.
# - 12.1 Define methods which check for their properties.
# ==============================================================================

class isosceles_right_triangle(isosceles_triangle, right_triangle):
    # I am inheriting from both children -> the classic diamond (Triangle is the common ancestor)
    def is_isosceles_right(self):
        # an isosceles right triangle has one 90-degree angle and the other two equal (45, 45)
        result = self.check_angles() and self.is_isosceles() and self.is_right()   # one validity message, then the two property checks
        print("  Isosceles RIGHT triangle?", result)
        return result


print("MRO:", [c.__name__ for c in isosceles_right_triangle.__mro__])

print("\nisosceles_right_triangle(90, 45, 45)")
irt = isosceles_right_triangle(90, 45, 45)
irt.is_isosceles_right()

print("\nisosceles_right_triangle(90, 60, 30)  (right but NOT isosceles)")
isosceles_right_triangle(90, 60, 30).is_isosceles_right()

print("\nisosceles_right_triangle(80, 50, 50)  (isosceles but NOT right)")
isosceles_right_triangle(80, 50, 50).is_isosceles_right()

print("\nnumber_of_sides inherited:", isosceles_right_triangle.number_of_sides)
assert irt.is_isosceles_right() and isosceles_right_triangle.number_of_sides == 3
print("Assertions passed")

# ----- OUTPUT -----
# MRO: ['isosceles_right_triangle', 'isosceles_triangle', 'right_triangle', 'Triangle', 'object']
#
# isosceles_right_triangle(90, 45, 45)
# (90, 45, 45) -> sum is 180: these angles BELONG to a triangle
#   Isosceles triangle? True
#   Right triangle?     True
#   Isosceles RIGHT triangle? True
#
# isosceles_right_triangle(90, 60, 30)  (right but NOT isosceles)
# (90, 60, 30) -> sum is 180: these angles BELONG to a triangle
#   Isosceles triangle? False
#   Isosceles RIGHT triangle? False
#
# isosceles_right_triangle(80, 50, 50)  (isosceles but NOT right)
# (80, 50, 50) -> sum is 180: these angles BELONG to a triangle
#   Isosceles triangle? True
#   Right triangle?     False
#   Isosceles RIGHT triangle? False
#
# number_of_sides inherited: 3
# (90, 45, 45) -> sum is 180: these angles BELONG to a triangle
#   Isosceles triangle? True
#   Right triangle?     True
#   Isosceles RIGHT triangle? True
# Assertions passed

# ==============================================================================
# ---
# ## Summary
#
# | Q | Topic | Status |
# |---|---|---|
# | 1 | Multiple inheritance (Employee / JoiningDetail / Information) | done, top-3 + DOJ sort |
# | 2 | Polymorphism – Vehicle fares, TotalFare = 2770 | done |
# | 3 | Max_Score – sample returns ('Balaji', 200) | done |
# | 4 | Card game (8 cards, +20 / −15, tie = wrong) | done |
# | 5 | Car_0 dictionary with speed-based movement | done |
# | 6 | Abstraction with ABC | done |
# | 7 | Polymorphism + private/protected + name mangling | done |
# | 8 | Squares with map + filter | done |
# | 9–11 | Triangle, number_of_sides, check_angles, acute/obtuse, children | done |
# | 12 | isosceles_right_triangle | done |
#
# *Prepared by Prithu Sarkar*
# ==============================================================================
