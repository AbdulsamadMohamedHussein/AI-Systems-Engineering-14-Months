"""
PYTHON DAY 06
MODULES, PACKAGES AND IMPORTS

AI SYSTEMS ENGINEERING - MONTH 01

Topics:
1. Understanding modules
2. Import statements
3. Import aliases
4. Built-in modules
5. Standard library
6. Creating custom modules
7. Python packages
8. __init__.py
9. pip
10. Virtual environments
11. requirements.txt
12. pathlib
13. JSON
14. CSV
15. Datetime
16. Random
17. Math and statistics
18. Collections
19. Import errors
20. AI engineering architecture
"""

# ==========================================
# 01. UNDERSTANDING MODULES
# ==========================================

# A module is a Python file containing reusable code.
# Example: math_tools.py, text_tools.py

print("=" * 55)
print("PYTHON DAY 06: MODULES AND PACKAGES")
print("=" * 55)


# ==========================================
# 02. IMPORTING A COMPLETE MODULE
# ==========================================

import math

print("Square root:", math.sqrt(81))
print("Pi:", math.pi)
print("Power:", math.pow(2, 5))


# ==========================================
# 03. IMPORTING SPECIFIC FUNCTIONS
# ==========================================

from math import sqrt, factorial, ceil, floor

print("Square root:", sqrt(144))
print("Factorial:", factorial(5))
print("Ceiling:", ceil(4.2))
print("Floor:", floor(4.8))


# ==========================================
# 04. IMPORT ALIASES
# ==========================================

import statistics as stats
import datetime as dt
import random as rnd

numbers = [10, 20, 30, 40, 50]

print("Mean:", stats.mean(numbers))
print("Median:", stats.median(numbers))
print("Today:", dt.date.today())
print("Random number:", rnd.randint(1, 100))


# ==========================================
# 05. BUILT-IN MODULES
# ==========================================

import os
import sys
import platform

print("Python version:", sys.version)
print("Operating system:", os.name)
print("Platform:", platform.system())
print("Python executable:", sys.executable)


# ==========================================
# 06. MATH MODULE
# ==========================================

import math

print("Square root:", math.sqrt(25))
print("Logarithm:", math.log(10))
print("Sine:", math.sin(math.pi / 2))
print("Cosine:", math.cos(0))
print("GCD:", math.gcd(24, 36))
print("LCM:", math.lcm(4, 6))


# ==========================================
# 07. RANDOM MODULE
# ==========================================

import random

random.seed(42)

print("Random integer:", random.randint(1, 10))
print("Random choice:", random.choice(["Python", "AI", "ML"]))

sample = random.sample(range(1, 50), 5)
print("Random sample:", sample)


# ==========================================
# 08. STATISTICS MODULE
# ==========================================

scores = [70, 80, 85, 90, 95, 100]

print("Mean:", statistics.mean(scores))
print("Median:", statistics.median(scores))
print("Standard deviation:", statistics.stdev(scores))
print("Variance:", statistics.variance(scores))


# ==========================================
# 09. DATETIME MODULE
# ==========================================

now = datetime.datetime.now()

print("Current date and time:", now)
print("Year:", now.year)
print("Month:", now.month)
print("Day:", now.day)

formatted = now.strftime("%Y-%m-%d")
print("Formatted date:", formatted)


# ==========================================
# 10. PATHLIB MODULE
# ==========================================

from pathlib import Path

current_folder = Path.cwd()

print("Current directory:", current_folder)
print("Directory exists:", current_folder.exists())


# ==========================================
# 11. JSON MODULE
# ==========================================

import json

student = {
    "name": "Abdulsamad",
    "course": "Artificial Intelligence",
    "level": "Beginner",
    "skills": ["Python", "Mathematics", "Machine Learning"]
}

json_data = json.dumps(student, indent=4)

print("JSON DATA:")
print(json_data)

restored_student = json.loads(json_data)

print("Restored name:", restored_student["name"])


# ==========================================
# 12. CSV MODULE
# ==========================================

import csv
import tempfile

csv_file = Path(tempfile.gettempdir()) / "day06_students.csv"

students = [
    ["Name", "Score"],
    ["Ali", 85],
    ["Sarah", 92],
    ["John", 78]
]

with csv_file.open("w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerows(students)

with csv_file.open("r", newline="", encoding="utf-8") as file:
    reader = csv.reader(file)

    for row in reader:
        print("CSV row:", row)


# ==========================================
# 13. COLLECTIONS MODULE
# ==========================================

from collections import Counter, defaultdict, deque

languages = [
    "Python", "Python", "Java",
    "Python", "JavaScript", "Java"
]

counts = Counter(languages)

print("Language counts:", counts)

groups = defaultdict(list)

groups["Programming"].append("Python")
groups["Programming"].append("Java")

print("Groups:", dict(groups))

queue = deque(["Task 1", "Task 2"])
queue.append("Task 3")

print("Queue:", queue)
print("First task:", queue.popleft())


# ==========================================
# 14. ITERTOOLS MODULE
# ==========================================

from itertools import combinations, permutations

items = ["Python", "AI", "Data"]

print("Combinations:", list(combinations(items, 2)))
print("Permutations:", list(permutations(items, 2)))


# ==========================================
# 15. FUNCTOOLS MODULE
# ==========================================

from functools import reduce, lru_cache

values = [1, 2, 3, 4, 5]

product = reduce(lambda a, b: a * b, values)

print("Product:", product)


@lru_cache(maxsize=None)
def fibonacci(number):
    if number < 2:
        return number

    return fibonacci(number - 1) + fibonacci(number - 2)


print("Fibonacci 20:", fibonacci(20))
print("Cache information:", fibonacci.cache_info())


# ==========================================
# 16. CREATING A CUSTOM MODULE
# ==========================================

# See day_06_modules_demo/math_tools.py
# Run the companion project to practise real imports.

try:
    from day_06_modules_demo.math_tools import (
        add,
        multiply,
        calculate_average
    )

    print("Custom module addition:", add(10, 20))
    print("Custom module multiplication:", multiply(5, 4))

    print(
        "Custom average:",
        calculate_average([10, 20, 30])
    )

except ImportError as error:
    print("Custom module unavailable:", error)


# ==========================================
# 17. TEXT PROCESSING MODULE
# ==========================================

try:
    from day_06_modules_demo.text_tools import (
        count_words,
        reverse_text,
        clean_text
    )

    sentence = "Python is powerful for AI engineering"

    print("Word count:", count_words(sentence))
    print("Reversed:", reverse_text(sentence))
    print("Cleaned:", clean_text("  PYTHON   IS GREAT  "))

except ImportError as error:
    print("Text module unavailable:", error)


# ==========================================
# 18. DATA PROCESSING MODULE
# ==========================================

try:
    from day_06_modules_demo.data_tools import (
        normalize,
        find_maximum,
        find_minimum
    )

    dataset = [10, 20, 30, 40, 50]

    print("Normalized:", normalize(dataset))
    print("Maximum:", find_maximum(dataset))
    print("Minimum:", find_minimum(dataset))

except ImportError as error:
    print("Data module unavailable:", error)


# ==========================================
# 19. ERROR HANDLING FOR IMPORTS
# ==========================================

try:
    import imaginary_package

except ImportError:
    print("Optional package is not installed.")


# ==========================================
# 20. ENVIRONMENT INFORMATION
# ==========================================

print("Python version:", platform.python_version())
print("Python implementation:", platform.python_implementation())
print("Current working directory:", Path.cwd())


# ==========================================
# 21. AI ENGINEERING: DATA NORMALIZATION
# ==========================================

def normalize_dataset(data):
    """Scale values between zero and one."""

    if not data:
        raise ValueError("Dataset cannot be empty.")

    minimum = min(data)
    maximum = max(data)

    if minimum == maximum:
        return [0.0 for _ in data]

    return [
        (value - minimum) / (maximum - minimum)
        for value in data
    ]


dataset = [10, 20, 30, 40, 50]

print("AI normalized dataset:")
print(normalize_dataset(dataset))


# ==========================================
# 22. AI ENGINEERING: DATASET SUMMARY
# ==========================================

def dataset_summary(data):
    """Generate basic numerical dataset information."""

    if not data:
        raise ValueError("Dataset cannot be empty.")

    return {
        "count": len(data),
        "minimum": min(data),
        "maximum": max(data),
        "mean": statistics.mean(data),
        "median": statistics.median(data)
    }


print("Dataset summary:", dataset_summary(dataset))


# ==========================================
# 23. AI ENGINEERING: SIMPLE PREDICTION
# ==========================================

def linear_prediction(features, weights, bias):
    """Calculate a simple linear model prediction."""

    if len(features) != len(weights):
        raise ValueError("Features and weights must match.")

    return sum(
        feature * weight
        for feature, weight in zip(features, weights)
    ) + bias


features = [2.0, 3.0, 4.0]
weights = [0.5, 0.8, 0.2]
bias = 1.0

prediction = linear_prediction(features, weights, bias)

print("AI prediction:", prediction)


# ==========================================
# 24. AI ENGINEERING: MEAN SQUARED ERROR
# ==========================================

def calculate_mse(actual, predicted):
    """Calculate mean squared error."""

    if not actual or len(actual) != len(predicted):
        raise ValueError("Invalid prediction dimensions.")

    return sum(
        (a - p) ** 2
        for a, p in zip(actual, predicted)
    ) / len(actual)


actual = [3, 5, 7, 9]
predicted = [2.8, 5.1, 6.9, 9.2]

print("Model MSE:", calculate_mse(actual, predicted))


# ==========================================
# 25. REQUIREMENTS FILE EXAMPLE
# ==========================================

requirements_example = [
    "numpy",
    "pandas",
    "matplotlib",
    "scikit-learn"
]

print("Example AI requirements:")
for package in requirements_example:
    print(package)


# ==========================================
# 26. TESTING FUNCTIONS
# ==========================================

def run_tests():
    assert normalize_dataset([0, 5, 10]) == [0.0, 0.5, 1.0]
    assert calculate_mse([1, 2], [1, 2]) == 0
    assert linear_prediction([2], [3], 1) == 7
    assert dataset_summary([2, 4, 6])["mean"] == 4

    assert add(2, 3) == 5
    assert multiply(3, 4) == 12

    print("ALL DAY 06 TESTS PASSED!")


if __name__ == "__main__":
    print("\nRUNNING DAY 06 TESTS...")
    run_tests()

    print("\nDAY 06 COMPLETED!")
    print("Next lesson: Object-Oriented Programming.")
