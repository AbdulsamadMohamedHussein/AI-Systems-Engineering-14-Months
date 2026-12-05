
"""
====================================================================
AI SYSTEMS ENGINEERING
MONTH 01 - PYTHON PROGRAMMING
DAY 09 - MODULES, PACKAGES AND PROJECT ARCHITECTURE
====================================================================

AUTHOR: Abdulsamad Mohamed Hussein

TOPICS:
01. Introduction to Modules
02. What Is a Module?
03. Importing Modules
04. Importing Specific Functions
05. Aliases
06. Built-in Modules
07. The Math Module
08. The Random Module
09. The Datetime Module
10. The Statistics Module
11. The OS Module
12. The Pathlib Module
13. The Sys Module
14. The Collections Module
15. The JSON Module
16. The CSV Module
17. Creating Custom Modules
18. Importing Classes
19. Understanding __name__
20. Understanding __main__
21. Python Packages
22. Package Architecture
23. Virtual Environments
24. Pip and Package Management
25. Requirements Files
26. Professional Project Structure
27. Reusable Utility Modules
28. AI Engineering Package
29. Mini Machine Learning Architecture
30. Final Engineering Challenge

====================================================================
"""

import math
import random
import datetime
import statistics
import os
import sys
import json
import csv
import pathlib
import collections
import platform
import uuid
from typing import List, Dict, Optional


# ====================================================================
# SECTION 01: INTRODUCTION TO MODULES
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 01: INTRODUCTION TO MODULES")
print("=" * 70)

print("""
A Python module is a file containing Python code.

A module can contain:
- Variables
- Functions
- Classes
- Statements

Modules help organize code into reusable files.

Example:
math is a built-in Python module.
random is a built-in Python module.
json is a built-in Python module.
""")


# ====================================================================
# SECTION 02: IMPORTING MODULES
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 02: IMPORTING MODULES")
print("=" * 70)

print("Square root:", math.sqrt(64))
print("Power:", math.pow(2, 5))
print("Pi:", math.pi)
print("Ceiling:", math.ceil(4.3))
print("Floor:", math.floor(4.9))


# ====================================================================
# SECTION 03: IMPORTING SPECIFIC FUNCTIONS
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 03: SPECIFIC IMPORTS")
print("=" * 70)

from math import sqrt, factorial, gcd

print("Square root:", sqrt(81))
print("Factorial:", factorial(5))
print("Greatest common divisor:", gcd(24, 36))


# ====================================================================
# SECTION 04: IMPORT ALIASES
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 04: IMPORT ALIASES")
print("=" * 70)

import statistics as stats
import datetime as dt

numbers = [10, 20, 30, 40, 50]

print("Mean:", stats.mean(numbers))
print("Median:", stats.median(numbers))
print("Date:", dt.date.today())


# ====================================================================
# SECTION 05: THE MATH MODULE
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 05: MATH MODULE")
print("=" * 70)

number = 25

print("Square root:", math.sqrt(number))
print("Power:", math.pow(number, 2))
print("Absolute value:", math.fabs(-25))
print("Radians:", math.radians(180))
print("Sine:", math.sin(math.radians(90)))
print("Cosine:", math.cos(math.radians(0)))
print("Logarithm:", math.log(100))
print("Log base 10:", math.log10(1000))
print("Pi:", math.pi)
print("Euler's number:", math.e)


# ====================================================================
# SECTION 06: THE RANDOM MODULE
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 06: RANDOM MODULE")
print("=" * 70)

print("Random integer:", random.randint(1, 100))
print("Random float:", random.random())

colors = ["Red", "Blue", "Green", "Yellow"]

print("Random choice:", random.choice(colors))

random.shuffle(colors)

print("Shuffled colors:", colors)

print("Sample:", random.sample(range(1, 50), 5))


# ====================================================================
# SECTION 07: REPRODUCIBLE RANDOMNESS
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 07: RANDOM SEEDS")
print("=" * 70)

random.seed(42)

first_result = random.random()

random.seed(42)

second_result = random.random()

print("First:", first_result)
print("Second:", second_result)
print("Same result:", first_result == second_result)

print("""
Random seeds help reproduce experiments.

This is important in machine learning when controlling
random initialization, sampling and data splitting.
""")


# ====================================================================
# SECTION 08: THE DATETIME MODULE
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 08: DATETIME MODULE")
print("=" * 70)

current_date = datetime.date.today()
current_time = datetime.datetime.now()

print("Date:", current_date)
print("Date and time:", current_time)

print("Year:", current_date.year)
print("Month:", current_date.month)
print("Day:", current_date.day)

formatted_date = current_date.strftime("%d-%m-%Y")

print("Formatted date:", formatted_date)


# ====================================================================
# SECTION 09: DATE CALCULATIONS
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 09: DATE CALCULATIONS")
print("=" * 70)

today = datetime.date.today()

future_date = today + datetime.timedelta(days=30)

past_date = today - datetime.timedelta(days=7)

print("Today:", today)
print("30 days later:", future_date)
print("7 days earlier:", past_date)


# ====================================================================
# SECTION 10: STATISTICS MODULE
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 10: STATISTICS MODULE")
print("=" * 70)

scores = [75, 80, 85, 90, 95, 80, 85, 90]

print("Mean:", statistics.mean(scores))
print("Median:", statistics.median(scores))
print("Mode:", statistics.mode(scores))
print("Minimum:", min(scores))
print("Maximum:", max(scores))
print("Population variance:", statistics.pvariance(scores))
print("Population standard deviation:", statistics.pstdev(scores))


# ====================================================================
# SECTION 11: OS MODULE
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 11: OS MODULE")
print("=" * 70)

print("Operating system:", os.name)
print("Current directory:", os.getcwd())
print("Home directory:", os.path.expanduser("~"))

print("Python environment:", os.environ.get("PYTHONPATH"))

print("Directory exists:", os.path.exists("."))

print("Is current path a directory:", os.path.isdir("."))


# ====================================================================
# SECTION 12: PATHLIB MODULE
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 12: PATHLIB MODULE")
print("=" * 70)

current_path = pathlib.Path.cwd()

print("Current path:", current_path)

example_path = pathlib.Path("MONTH-01-PYTHON")

print("Path name:", example_path.name)
print("Path exists:", example_path.exists())

python_file = pathlib.Path("lesson_9.py")

print("File name:", python_file.name)
print("File extension:", python_file.suffix)


# ====================================================================
# SECTION 13: SYSTEM INFORMATION
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 13: SYS MODULE")
print("=" * 70)

print("Python version:", sys.version)
print("Python executable:", sys.executable)
print("Platform:", sys.platform)
print("Maximum integer:", sys.maxsize)

print("Python module search paths:")

for path in sys.path[:5]:
    print("-", path)


# ====================================================================
# SECTION 14: PLATFORM INFORMATION
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 14: PLATFORM MODULE")
print("=" * 70)

print("System:", platform.system())
print("Release:", platform.release())
print("Machine:", platform.machine())
print("Processor:", platform.processor())
print("Python version:", platform.python_version())


# ====================================================================
# SECTION 15: COLLECTIONS MODULE
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 15: COLLECTIONS MODULE")
print("=" * 70)

subjects = [
    "Python",
    "Machine Learning",
    "Python",
    "Deep Learning",
    "Python",
    "Computer Vision"
]

subject_counter = collections.Counter(subjects)

print("Subject frequencies:")

for subject, count in subject_counter.items():
    print(subject, ":", count)


# ====================================================================
# SECTION 16: DEFAULTDICT
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 16: DEFAULTDICT")
print("=" * 70)

from collections import defaultdict

student_scores = defaultdict(list)

student_scores["Ali"].append(85)
student_scores["Ali"].append(90)
student_scores["Sara"].append(95)

print(dict(student_scores))


# ====================================================================
# SECTION 17: NAMEDTUPLE
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 17: NAMEDTUPLE")
print("=" * 70)

from collections import namedtuple

StudentRecord = namedtuple(
    "StudentRecord",
    ["name", "age", "course"]
)

student = StudentRecord(
    "Abdulsamad",
    22,
    "Artificial Intelligence"
)

print("Name:", student.name)
print("Age:", student.age)
print("Course:", student.course)


# ====================================================================
# SECTION 18: JSON MODULE
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 18: JSON MODULE")
print("=" * 70)

student_data = {
    "name": "Abdulsamad",
    "course": "Artificial Intelligence",
    "skills": [
        "Python",
        "Machine Learning",
        "Deep Learning"
    ],
    "active": True
}

json_text = json.dumps(student_data, indent=4)

print(json_text)

restored_data = json.loads(json_text)

print("Restored name:", restored_data["name"])


# ====================================================================
# SECTION 19: JSON FILE OPERATIONS
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 19: JSON FILE OPERATIONS")
print("=" * 70)

json_path = pathlib.Path("day9_student_data.json")

with json_path.open("w", encoding="utf-8") as file:
    json.dump(student_data, file, indent=4)

with json_path.open("r", encoding="utf-8") as file:
    loaded_student = json.load(file)

print("Loaded student:", loaded_student["name"])

# The example file is kept so you can inspect the result.


# ====================================================================
# SECTION 20: CSV MODULE
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 20: CSV MODULE")
print("=" * 70)

csv_path = pathlib.Path("day9_scores.csv")

score_records = [
    ["Name", "Python", "Mathematics"],
    ["Ali", 85, 90],
    ["Sara", 95, 92],
    ["John", 78, 81]
]

with csv_path.open(
    "w",
    newline="",
    encoding="utf-8"
) as file:

    writer = csv.writer(file)

    writer.writerows(score_records)

with csv_path.open(
    "r",
    newline="",
    encoding="utf-8"
) as file:

    reader = csv.reader(file)

    for row in reader:
        print(row)


# ====================================================================
# SECTION 21: CREATING CUSTOM MODULES
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 21: CUSTOM MODULES")
print("=" * 70)

print("""
Imagine a file named mathematics.py.

It contains:

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

A second file can import it using:

import mathematics

print(mathematics.add(10, 5))

We will create and import real modules in the
final engineering challenge.
""")


# ====================================================================
# SECTION 22: IMPORTING CLASSES
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 22: IMPORTING CLASSES")
print("=" * 70)

print("""
Imagine a file named student.py.

class Student:

    def __init__(self, name):
        self.name = name

    def introduce(self):
        print(self.name)

Another file can use:

from student import Student

student = Student("Abdulsamad")
student.introduce()
""")


# ====================================================================
# SECTION 23: UNDERSTANDING __NAME__
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 23: UNDERSTANDING __NAME__")
print("=" * 70)

print("Current module name:", __name__)

if __name__ == "__main__":
    print("This file is running directly.")

print("""
When a Python file is executed directly,
its __name__ value is normally "__main__".

When imported as a module, its __name__ is
normally the module's import name.
""")


# ====================================================================
# SECTION 24: PACKAGE ARCHITECTURE
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 24: PYTHON PACKAGES")
print("=" * 70)

print("""
A package organizes related Python modules.

Example:

ai_engineering/
    __init__.py
    mathematics.py
    data_processing.py
    model.py
    evaluation.py

Packages help organize larger applications.

A regular package commonly contains __init__.py.
Python also supports namespace packages.
""")


# ====================================================================
# SECTION 25: UUID MODULE
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 25: UUID MODULE")
print("=" * 70)

student_id = uuid.uuid4()

print("Generated identifier:", student_id)


# ====================================================================
# SECTION 26: REUSABLE MATHEMATICAL UTILITIES
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 26: REUSABLE UTILITIES")
print("=" * 70)


class MathUtilities:

    @staticmethod
    def mean(values):
        if not values:
            raise ValueError("Values cannot be empty.")

        return sum(values) / len(values)

    @staticmethod
    def normalize(value, minimum, maximum):
        if maximum == minimum:
            raise ValueError("Range cannot be zero.")

        return (value - minimum) / (maximum - minimum)

    @staticmethod
    def square_values(values):
        return [value ** 2 for value in values]


data = [10, 20, 30, 40]

print("Mean:", MathUtilities.mean(data))
print("Normalized:", MathUtilities.normalize(25, 0, 100))
print("Squares:", MathUtilities.square_values(data))


# ====================================================================
# SECTION 27: REUSABLE DATA UTILITIES
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 27: DATA UTILITIES")
print("=" * 70)


class DataUtilities:

    @staticmethod
    def calculate_average(data):
        if len(data) == 0:
            return None

        return sum(data) / len(data)

    @staticmethod
    def find_maximum(data):
        if not data:
            return None

        return max(data)

    @staticmethod
    def find_minimum(data):
        if not data:
            return None

        return min(data)

    @staticmethod
    def remove_duplicates(data):
        return list(dict.fromkeys(data))


dataset = [10, 20, 30, 20, 40, 10, 50]

print("Average:", DataUtilities.calculate_average(dataset))
print("Maximum:", DataUtilities.find_maximum(dataset))
print("Minimum:", DataUtilities.find_minimum(dataset))
print("Unique:", DataUtilities.remove_duplicates(dataset))


# ====================================================================
# SECTION 28: AI MODEL CONFIGURATION
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 28: AI MODEL CONFIGURATION")
print("=" * 70)


class ModelConfiguration:

    def __init__(
        self,
        model_name,
        learning_rate,
        epochs,
        batch_size
    ):

        if learning_rate <= 0:
            raise ValueError("Learning rate must be positive.")

        if epochs <= 0:
            raise ValueError("Epochs must be positive.")

        if batch_size <= 0:
            raise ValueError("Batch size must be positive.")

        self.model_name = model_name
        self.learning_rate = learning_rate
        self.epochs = epochs
        self.batch_size = batch_size

    def display(self):
        print("Model:", self.model_name)
        print("Learning rate:", self.learning_rate)
        print("Epochs:", self.epochs)
        print("Batch size:", self.batch_size)


configuration = ModelConfiguration(
    "Neural Network",
    0.001,
    50,
    32
)

configuration.display()


# ====================================================================
# SECTION 29: AI DATASET MODULE DESIGN
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 29: DATASET MODULE DESIGN")
print("=" * 70)


class DatasetInformation:

    def __init__(self, name, records, features):
        self.name = name
        self.records = records
        self.features = features

    def display(self):
        print("Dataset:", self.name)
        print("Records:", self.records)
        print("Features:", self.features)

    def feature_to_record_ratio(self):
        if self.records == 0:
            return 0

        return self.features / self.records


dataset_info = DatasetInformation(
    "Student Performance",
    1000,
    12
)

dataset_info.display()

print(
    "Feature-to-record ratio:",
    dataset_info.feature_to_record_ratio()
)


# ====================================================================
# SECTION 30: MODEL REGISTRY
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 30: MODEL REGISTRY")
print("=" * 70)


class AIModel:

    def __init__(self, name, architecture, accuracy):
        self.name = name
        self.architecture = architecture
        self.accuracy = accuracy

    def display(self):
        print(
            self.name,
            self.architecture,
            self.accuracy
        )


class ModelRegistry:

    def __init__(self):
        self.models = {}

    def register(self, model):
        self.models[model.name] = model

    def get(self, name):
        return self.models.get(name)

    def display_all(self):
        for model in self.models.values():
            model.display()


registry = ModelRegistry()

registry.register(
    AIModel("HousePredictor", "Regression", 0.88)
)

registry.register(
    AIModel("ImageClassifier", "CNN", 0.94)
)

registry.register(
    AIModel("TextClassifier", "Transformer", 0.96)
)

registry.display_all()


# ====================================================================
# SECTION 31: PYTHON ENVIRONMENT INFORMATION
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 31: ENVIRONMENT INFORMATION")
print("=" * 70)

print("Python version:", platform.python_version())
print("Python executable:", sys.executable)
print("Operating system:", platform.system())

print("""
A virtual environment isolates project dependencies.

Typical commands:

python -m venv .venv

Windows PowerShell activation:

.venv\\Scripts\\Activate.ps1

Install a package:

python -m pip install numpy

Save dependencies:

python -m pip freeze > requirements.txt

Install dependencies:

python -m pip install -r requirements.txt
""")


# ====================================================================
# SECTION 32: PROFESSIONAL PROJECT STRUCTURE
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 32: PROFESSIONAL PROJECT STRUCTURE")
print("=" * 70)

print("""
ai_project/
|
|-- main.py
|-- requirements.txt
|-- README.md
|
|-- config/
|   |-- __init__.py
|   |-- settings.py
|
|-- data/
|   |-- __init__.py
|   |-- dataset.py
|
|-- models/
|   |-- __init__.py
|   |-- neural_network.py
|
|-- utils/
|   |-- __init__.py
|   |-- mathematics.py
|
|-- tests/
    |-- test_models.py

This structure separates responsibilities.
""")


# ====================================================================
# SECTION 33: FINAL ENGINEERING CHALLENGE
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 33: FINAL ENGINEERING CHALLENGE")
print("=" * 70)


class EngineeringProject:

    def __init__(self, name, description):
        self.name = name
        self.description = description
        self.tasks = []

    def add_task(self, task):
        if task not in self.tasks:
            self.tasks.append(task)

    def display(self):
        print("\nPROJECT:", self.name)
        print("DESCRIPTION:", self.description)

        for number, task in enumerate(self.tasks, 1):
            print(f"{number}. {task}")


project = EngineeringProject(
    "AI Systems Engineering",
    "Building intelligent software systems."
)

project.add_task("Learn Python")
project.add_task("Study Mathematics")
project.add_task("Build Machine Learning Models")
project.add_task("Learn Deep Learning")
project.add_task("Study Computer Vision")
project.add_task("Build AI Applications")

project.display()


# ====================================================================
# SECTION 34: DAY 09 REVISION
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 34: REVISION")
print("=" * 70)

topics = [
    "Modules",
    "Imports",
    "Import Aliases",
    "Built-in Libraries",
    "Math",
    "Random",
    "Datetime",
    "Statistics",
    "OS",
    "Pathlib",
    "Sys",
    "Collections",
    "JSON",
    "CSV",
    "Custom Modules",
    "Classes in Modules",
    "__name__",
    "__main__",
    "Packages",
    "Virtual Environments",
    "Pip",
    "Requirements Files",
    "Project Architecture",
    "Reusable Utilities",
    "AI Model Configuration",
    "Model Registry"
]

for number, topic in enumerate(topics, 1):
    print(f"{number:02d}. {topic}")


# ====================================================================
# DAY 09 COMPLETION
# ====================================================================

print("\n" + "=" * 70)
print("DAY 09 - MODULES AND PACKAGES COMPLETED")
print("=" * 70)

print("""
CONGRATULATIONS!

You have completed the Day 09 practical demonstrations.

Remember:

1. Modules organize code.
2. Packages organize modules.
3. Imports allow code reuse.
4. Virtual environments isolate dependencies.
5. Pip manages external packages.
6. Project architecture improves maintainability.

NEXT STEP:
Build your own multi-file Python package.

LEARN -> UNDERSTAND -> CODE -> EXPERIMENT -> BUILD.

AI SYSTEMS ENGINEERING
MONTH 01 - PYTHON PROGRAMMING
DAY 09 COMPLETED!
""")

print("=" * 70)
