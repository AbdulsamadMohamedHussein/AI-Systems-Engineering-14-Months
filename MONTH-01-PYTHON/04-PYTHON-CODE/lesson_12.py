
"""
============================================================
PYTHON DAY 12: MODULES AND PACKAGES
AI SYSTEMS ENGINEERING - 14 MONTHS
============================================================

Topics:
1. Understanding modules
2. Import statements
3. Built-in Python modules
4. Import aliases
5. Creating custom modules
6. Building Python packages
7. The __name__ variable
8. The __main__ condition
9. Module documentation
10. Practical engineering projects

Author: Abdulsamad Mohamed Hussein
============================================================
"""

# ==========================================================
# SECTION 1: INTRODUCTION
# ==========================================================

print("=" * 65)
print("PYTHON DAY 12: MODULES AND PACKAGES")
print("=" * 65)

print("""
A module is a Python file containing reusable code.

A package is a directory containing related Python modules.

Modules help us:
- Organize code.
- Reuse functions.
- Reduce repetition.
- Build large applications.
- Maintain professional projects.
""")


# ==========================================================
# SECTION 2: IMPORTING BUILT-IN MODULES
# ==========================================================

print("\nSECTION 2: IMPORTING MODULES")

import math

print("Square root of 64:", math.sqrt(64))
print("Power of 2:", math.pow(2, 5))
print("Pi:", math.pi)
print("Factorial of 5:", math.factorial(5))
print("Ceiling of 4.3:", math.ceil(4.3))
print("Floor of 4.9:", math.floor(4.9))


# ==========================================================
# SECTION 3: IMPORTING SPECIFIC FUNCTIONS
# ==========================================================

print("\nSECTION 3: IMPORTING SPECIFIC FUNCTIONS")

from math import sqrt, factorial, pi

print("Square root:", sqrt(144))
print("Factorial:", factorial(6))
print("Pi:", pi)


# ==========================================================
# SECTION 4: IMPORT ALIASES
# ==========================================================

print("\nSECTION 4: IMPORT ALIASES")

import math as mathematics

print("Square root:", mathematics.sqrt(225))
print("Pi:", mathematics.pi)

import random as rnd

print("Random number:", rnd.randint(1, 100))
print("Random choice:", rnd.choice(["Python", "AI", "ML", "DL"]))


# ==========================================================
# SECTION 5: RANDOM MODULE
# ==========================================================

print("\nSECTION 5: RANDOM MODULE")

import random

numbers = [10, 20, 30, 40, 50]

print("Random integer:", random.randint(1, 20))
print("Random float:", random.random())
print("Random list item:", random.choice(numbers))

shuffled_numbers = numbers.copy()
random.shuffle(shuffled_numbers)

print("Shuffled numbers:", shuffled_numbers)


# ==========================================================
# SECTION 6: DATETIME MODULE
# ==========================================================

print("\nSECTION 6: DATETIME MODULE")

import datetime

current_time = datetime.datetime.now()

print("Current date and time:", current_time)
print("Current year:", current_time.year)
print("Current month:", current_time.month)
print("Current day:", current_time.day)

today = datetime.date.today()

print("Today's date:", today)

birthday = datetime.date(2028, 7, 15)

days_remaining = birthday - today

print("Days until target date:", days_remaining.days)


# ==========================================================
# SECTION 7: OS MODULE
# ==========================================================

print("\nSECTION 7: OS MODULE")

import os

print("Operating system:", os.name)
print("Current directory:", os.getcwd())
print("Python process ID:", os.getpid())

print("Environment variable example:",
      os.environ.get("USERNAME", "Unknown user"))


# ==========================================================
# SECTION 8: SYS MODULE
# ==========================================================

print("\nSECTION 8: SYS MODULE")

import sys

print("Python version:", sys.version)
print("Python executable:", sys.executable)
print("Platform:", sys.platform)
print("Module search paths:")

for path in sys.path[:5]:
    print("-", path)


# ==========================================================
# SECTION 9: JSON MODULE
# ==========================================================

print("\nSECTION 9: JSON MODULE")

import json

student = {
    "name": "Abdulsamad",
    "course": "Artificial Intelligence",
    "day": 12,
    "skills": ["Python", "Machine Learning"],
    "active": True
}

json_data = json.dumps(student, indent=4)

print("JSON representation:")
print(json_data)

decoded_student = json.loads(json_data)

print("Decoded name:", decoded_student["name"])
print("Decoded skills:", decoded_student["skills"])


# ==========================================================
# SECTION 10: STATISTICS MODULE
# ==========================================================

print("\nSECTION 10: STATISTICS MODULE")

import statistics

scores = [70, 85, 90, 75, 95, 80, 85]

print("Mean:", statistics.mean(scores))
print("Median:", statistics.median(scores))
print("Mode:", statistics.mode(scores))
print("Standard deviation:", statistics.stdev(scores))
print("Variance:", statistics.variance(scores))


# ==========================================================
# SECTION 11: CREATING A CUSTOM MODULE
# ==========================================================

print("\nSECTION 11: CREATING A CUSTOM MODULE")

from pathlib import Path
import importlib
import sys

BASE_DIR = Path(__file__).resolve().parent
DEMO_DIR = BASE_DIR / "day_12_modules_demo"

DEMO_DIR.mkdir(exist_ok=True)

calculator_code = '''
"""
Custom calculator module.
"""

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b

def power(a, b):
    return a ** b

def average(numbers):
    if not numbers:
        raise ValueError("Numbers cannot be empty.")
    return sum(numbers) / len(numbers)
'''

calculator_file = DEMO_DIR / "calculator.py"
calculator_file.write_text(calculator_code, encoding="utf-8")

print("Custom calculator module created!")


# ==========================================================
# SECTION 12: IMPORTING OUR CUSTOM MODULE
# ==========================================================

print("\nSECTION 12: IMPORTING CUSTOM MODULE")

if str(DEMO_DIR) not in sys.path:
    sys.path.insert(0, str(DEMO_DIR))

import calculator

print("Addition:", calculator.add(20, 10))
print("Subtraction:", calculator.subtract(20, 10))
print("Multiplication:", calculator.multiply(20, 10))
print("Division:", calculator.divide(20, 10))
print("Power:", calculator.power(2, 5))
print("Average:", calculator.average([10, 20, 30, 40]))


# ==========================================================
# SECTION 13: IMPORTING CUSTOM FUNCTIONS
# ==========================================================

print("\nSECTION 13: CUSTOM FUNCTION IMPORTS")

from calculator import add, multiply, average

print("Custom addition:", add(100, 200))
print("Custom multiplication:", multiply(12, 12))
print("Custom average:", average([50, 60, 70]))


# ==========================================================
# SECTION 14: CREATING ANOTHER MODULE
# ==========================================================

print("\nSECTION 14: ANOTHER CUSTOM MODULE")

text_tools_code = '''
"""
Text processing module.
"""

def count_words(text):
    return len(text.split())

def count_characters(text):
    return len(text)

def reverse_text(text):
    return text[::-1]

def uppercase_text(text):
    return text.upper()

def lowercase_text(text):
    return text.lower()

def clean_text(text):
    return " ".join(text.split())
'''

text_tools_file = DEMO_DIR / "text_tools.py"
text_tools_file.write_text(text_tools_code, encoding="utf-8")

print("Text tools module created!")

import text_tools

sample_text = "Python makes Artificial Intelligence possible."

print("Original:", sample_text)
print("Words:", text_tools.count_words(sample_text))
print("Characters:", text_tools.count_characters(sample_text))
print("Reversed:", text_tools.reverse_text(sample_text))
print("Uppercase:", text_tools.uppercase_text(sample_text))
print("Lowercase:", text_tools.lowercase_text(sample_text))


# ==========================================================
# SECTION 15: UNDERSTANDING __NAME__
# ==========================================================

print("\nSECTION 15: THE __NAME__ VARIABLE")

print("Current module name:", __name__)

if __name__ == "__main__":
    print("This file is running directly.")
else:
    print("This file was imported as a module.")


# ==========================================================
# SECTION 16: CREATING A PACKAGE
# ==========================================================

print("\nSECTION 16: CREATING A PYTHON PACKAGE")

PACKAGE_DIR = DEMO_DIR / "geometry"

PACKAGE_DIR.mkdir(exist_ok=True)

init_code = '''
"""
Geometry package.
"""

from .shapes import circle_area, rectangle_area
'''

shapes_code = '''
"""
Geometry calculations.
"""

import math

def circle_area(radius):
    if radius < 0:
        raise ValueError("Radius cannot be negative.")
    return math.pi * radius ** 2

def rectangle_area(length, width):
    if length < 0 or width < 0:
        raise ValueError("Dimensions cannot be negative.")
    return length * width

def triangle_area(base, height):
    if base < 0 or height < 0:
        raise ValueError("Dimensions cannot be negative.")
    return 0.5 * base * height
'''

(PACKAGE_DIR / "__init__.py").write_text(
    init_code, encoding="utf-8"
)

(PACKAGE_DIR / "shapes.py").write_text(
    shapes_code, encoding="utf-8"
)

print("Geometry package created!")


# ==========================================================
# SECTION 17: IMPORTING A PACKAGE
# ==========================================================

print("\nSECTION 17: IMPORTING A PACKAGE")

import geometry

print("Circle area:", geometry.circle_area(7))
print("Rectangle area:", geometry.rectangle_area(10, 5))

from geometry.shapes import triangle_area

print("Triangle area:", triangle_area(10, 8))


# ==========================================================
# SECTION 18: MODULE RELOADING
# ==========================================================

print("\nSECTION 18: MODULE RELOADING")

importlib.reload(calculator)

print("Calculator module reloaded successfully.")
print("Test after reload:", calculator.add(15, 25))


# ==========================================================
# SECTION 19: ERROR HANDLING WITH MODULES
# ==========================================================

print("\nSECTION 19: MODULE ERROR HANDLING")

try:
    result = calculator.divide(100, 0)
    print(result)

except ValueError as error:
    print("Calculation error:", error)

try:
    area = geometry.circle_area(-5)
    print(area)

except ValueError as error:
    print("Geometry error:", error)


# ==========================================================
# SECTION 20: PRACTICAL PROJECT - STUDENT GRADE SYSTEM
# ==========================================================

print("\nSECTION 20: STUDENT GRADE SYSTEM")

def calculate_average(scores):
    if not scores:
        raise ValueError("At least one score is required.")
    return sum(scores) / len(scores)


def calculate_grade(average):
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"


student_records = {
    "Abdulsamad": [90, 85, 95],
    "Student_B": [75, 80, 70],
    "Student_C": [60, 65, 55]
}

for name, scores in student_records.items():
    average_score = calculate_average(scores)
    grade = calculate_grade(average_score)

    print(
        f"{name}: Average={average_score:.2f}, "
        f"Grade={grade}"
    )


# ==========================================================
# SECTION 21: PRACTICAL PROJECT - DATA ANALYSIS
# ==========================================================

print("\nSECTION 21: DATA ANALYSIS")

data = [12, 15, 18, 20, 22, 25, 30, 35, 40]

print("Dataset:", data)
print("Minimum:", min(data))
print("Maximum:", max(data))
print("Total:", sum(data))
print("Mean:", statistics.mean(data))
print("Median:", statistics.median(data))


# ==========================================================
# SECTION 22: FILE AND PATH MANAGEMENT
# ==========================================================

print("\nSECTION 22: PATH MANAGEMENT")

sample_folder = DEMO_DIR / "data"
sample_folder.mkdir(exist_ok=True)

sample_file = sample_folder / "example.txt"

sample_file.write_text(
    "Learning Python modules and packages.",
    encoding="utf-8"
)

print("File exists:", sample_file.exists())
print("File name:", sample_file.name)
print("File suffix:", sample_file.suffix)
print("File content:", sample_file.read_text(encoding="utf-8"))


# ==========================================================
# SECTION 23: MODULE DOCUMENTATION
# ==========================================================

print("\nSECTION 23: MODULE DOCUMENTATION")

print("Calculator documentation:")
print(calculator.__doc__)

print("Calculator file:")
print(calculator.__file__)

print("Available calculator functions:")

for name in dir(calculator):
    if not name.startswith("_"):
        print("-", name)


# ==========================================================
# SECTION 24: BUILT-IN FUNCTIONS AND MODULES
# ==========================================================

print("\nSECTION 24: USEFUL MODULE OPERATIONS")

import collections

words = ["AI", "Python", "AI", "ML", "Python", "AI"]

frequency = collections.Counter(words)

print("Word frequency:", frequency)
print("Most common:", frequency.most_common(2))

from collections import defaultdict

scores_by_subject = defaultdict(list)

scores_by_subject["Mathematics"].append(90)
scores_by_subject["Mathematics"].append(85)
scores_by_subject["Programming"].append(95)

print("Grouped scores:", dict(scores_by_subject))


# ==========================================================
# SECTION 25: MODULE BEST PRACTICES
# ==========================================================

print("\nSECTION 25: PROFESSIONAL MODULE PRACTICES")

best_practices = [
    "Give modules meaningful names.",
    "Avoid unnecessary duplicate code.",
    "Use clear function names.",
    "Keep modules focused on one responsibility.",
    "Avoid circular imports.",
    "Use __init__.py for regular packages.",
    "Document important functions.",
    "Handle errors properly.",
    "Keep project structures organized.",
    "Use virtual environments for dependencies."
]

for number, practice in enumerate(best_practices, start=1):
    print(f"{number}. {practice}")


# ==========================================================
# SECTION 26: DAY 12 SUMMARY
# ==========================================================

print("\n" + "=" * 65)
print("DAY 12 SUMMARY")
print("=" * 65)

summary = {
    "Modules": "Reusable Python files",
    "Packages": "Organized collections of modules",
    "import": "Loads a module",
    "from": "Imports selected objects",
    "as": "Creates an alias",
    "__name__": "Identifies the module name",
    "__main__": "Identifies direct script execution",
    "__init__.py": "Package initialization file",
    "sys.path": "Module search locations"
}

for concept, explanation in summary.items():
    print(f"{concept}: {explanation}")


# ==========================================================
# SECTION 27: DAY 12 COMPLETION
# ==========================================================

print("\n" + "=" * 65)
print("PYTHON DAY 12 COMPLETED SUCCESSFULLY!")
print("=" * 65)

print("""
You have practiced:

1. Importing built-in modules.
2. Creating custom modules.
3. Importing custom functions.
4. Creating Python packages.
5. Understanding __name__ and __main__.
6. Working with JSON, statistics and dates.
7. Building practical applications.

NEXT LESSON:
DAY 13 - FILE HANDLING AND EXCEPTION MANAGEMENT

Keep learning. Keep building.
""")
