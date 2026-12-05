
# DAY 09 — PYTHON MODULES, PACKAGES AND PROJECT ARCHITECTURE

## AI SYSTEMS ENGINEERING
### MONTH 01 — PYTHON PROGRAMMING

**Student:** Abdulsamad Mohamed Hussein  
**Lesson:** Day 09  
**Topic:** Python Modules, Packages and Project Architecture  
**Level:** Beginner to Intermediate  
**Learning Area:** Software Engineering and AI Development

---

# TABLE OF CONTENTS

1. Introduction to Modules
2. What Is a Python Module?
3. Why Modules Are Important
4. Importing Modules
5. Different Import Techniques
6. Import Aliases
7. Python Standard Library
8. Mathematics Module
9. Random Module
10. Datetime Module
11. Statistics Module
12. OS Module
13. Pathlib Module
14. Sys Module
15. Collections Module
16. JSON Module
17. CSV Module
18. Creating Custom Modules
19. Importing Functions
20. Importing Classes
21. Understanding __name__
22. Understanding __main__
23. Python Packages
24. Package Initialization
25. Relative Imports
26. Absolute Imports
27. Module Search Paths
28. Virtual Environments
29. Pip and Package Management
30. Requirements Files
31. Project Architecture
32. Reusable Utility Modules
33. AI Engineering Applications
34. Machine Learning Project Architecture
35. Deep Learning Project Architecture
36. Common Import Errors
37. Best Practices
38. Beginner Exercises
39. Intermediate Exercises
40. Advanced Exercises
41. Revision Questions
42. Practical Assessment
43. Day 09 Completion Checklist
44. Connection to the 14-Month Roadmap

---

# PART 01 — INTRODUCTION TO PYTHON MODULES

## 1.1 What Is a Module?

A Python module is a Python file containing code that can be imported and reused by another Python file.

A module can contain:

- Variables
- Functions
- Classes
- Constants
- Other importable definitions

For example, a file called:

`mathematics.py`

could contain:

```python
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b
```

Another Python file can import and reuse these functions.

## 1.2 Why Do We Need Modules?

Imagine writing a machine learning application containing:

- Data preprocessing
- Data cleaning
- Feature engineering
- Model training
- Model evaluation
- Prediction
- Reporting

Putting everything into one enormous Python file can make the application difficult to maintain.

Modules allow us to divide the application into smaller, logical files.

## 1.3 Advantages of Modules

1. Code reuse.
2. Better organization.
3. Easier debugging.
4. Easier testing.
5. Improved readability.
6. Reduced code duplication.
7. Easier collaboration.
8. Better software maintenance.
9. Separation of responsibilities.
10. Easier application expansion.

## 1.4 Real-World Example

Consider a hospital management application.

Instead of placing every operation in one file, we could create:

```text
hospital/
    patients.py
    doctors.py
    appointments.py
    billing.py
    reports.py
```

Each module handles a different responsibility.

The same idea applies to AI engineering applications.

---

# PART 02 — IMPORTING MODULES

## 2.1 What Does Import Mean?

Importing allows a Python program to access functionality defined in another module.

Python uses the `import` statement.

Example:

```python
import math

print(math.sqrt(64))
```

The `math` module provides mathematical functions and constants.

## 2.2 Importing Multiple Modules

```python
import math
import random
import datetime
import statistics
```

This makes the imported modules available to your program.

## 2.3 Importing Specific Functions

Instead of importing an entire module namespace, you can import selected names.

```python
from math import sqrt, factorial

print(sqrt(81))
print(factorial(5))
```

## 2.4 Importing Everything

Python supports:

```python
from math import *
```

However, this is generally discouraged in professional code because it can make it difficult to identify where names came from and may cause naming conflicts.

Prefer explicit imports.

---

# PART 03 — IMPORT ALIASES

## 3.1 What Is an Alias?

An alias gives an imported module or name a shorter alternative name.

Example:

```python
import statistics as stats

numbers = [10, 20, 30]

print(stats.mean(numbers))
```

The module is referenced using `stats`.

## 3.2 Common Aliases in Python

| Library | Common Alias |
|---|---|
| NumPy | np |
| Pandas | pd |
| Matplotlib Pyplot | plt |
| Seaborn | sns |
| TensorFlow | tf |
| PyTorch | torch |

Examples:

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
```

These conventions are widely used in data science.

---

# PART 04 — PYTHON STANDARD LIBRARY

## 4.1 What Is the Standard Library?

The Python Standard Library is a collection of modules distributed with Python.

It provides functionality for many common programming tasks.

Examples include:

- Mathematical operations.
- Date and time management.
- File and directory operations.
- Data serialization.
- Random number generation.
- Operating system interaction.
- Data structures.
- Testing.

You do not need to install every standard-library module separately.

## 4.2 Important Standard Library Modules

| Module | Purpose |
|---|---|
| math | Mathematical operations |
| random | Pseudorandom values |
| datetime | Dates and times |
| statistics | Basic statistics |
| os | Operating system interaction |
| pathlib | Filesystem paths |
| sys | Python interpreter information |
| json | JSON processing |
| csv | CSV processing |
| collections | Specialized data structures |
| uuid | Unique identifiers |
| logging | Application logging |

Learning the standard library helps reduce unnecessary external dependencies.

---

# PART 05 — THE MATH MODULE

## 5.1 Introduction

The `math` module provides mathematical functions and constants.

Example:

```python
import math

print(math.sqrt(100))
print(math.pi)
print(math.pow(2, 3))
```

## 5.2 Important Functions

| Function | Meaning |
|---|---|
| sqrt(x) | Square root |
| pow(x, y) | Power |
| ceil(x) | Round upward |
| floor(x) | Round downward |
| factorial(x) | Factorial |
| radians(x) | Convert degrees to radians |
| degrees(x) | Convert radians to degrees |
| sin(x) | Sine |
| cos(x) | Cosine |
| log(x) | Natural logarithm |
| log10(x) | Base-10 logarithm |

## 5.3 Mathematical Example

```python
import math

radius = 7

area = math.pi * radius ** 2

print("Circle area:", area)
```

## 5.4 Connection to AI

Mathematics is fundamental to machine learning.

Examples:

- Linear algebra.
- Probability.
- Statistics.
- Calculus.
- Optimization.
- Trigonometry.

Python's math module is useful for basic calculations, while NumPy will later provide efficient numerical array operations.

---

# PART 06 — THE RANDOM MODULE

## 6.1 Introduction

The `random` module generates pseudorandom values.

Example:

```python
import random

print(random.randint(1, 100))
```

## 6.2 Important Functions

| Function | Purpose |
|---|---|
| random() | Random floating-point value |
| randint(a,b) | Random integer in an inclusive range |
| choice() | Select one item |
| choices() | Select items with replacement |
| sample() | Select unique positions without replacement |
| shuffle() | Shuffle a mutable sequence |
| seed() | Initialize the pseudorandom generator |

## 6.3 Reproducibility

```python
import random

random.seed(42)

print(random.random())
```

Using the same seed and compatible conditions can reproduce the same pseudorandom sequence.

## 6.4 Why Is This Important in Machine Learning?

Randomness appears in:

- Data shuffling.
- Random sampling.
- Weight initialization.
- Training experiments.
- Dataset splitting.

Reproducibility makes experiments easier to compare.

Important: Python's `random` module is not suitable for cryptographic security.

---

# PART 07 — THE DATETIME MODULE

## 7.1 Introduction

The datetime module manages dates and times.

Example:

```python
import datetime

today = datetime.date.today()

print(today)
```

## 7.2 Important Classes

- date
- time
- datetime
- timedelta
- timezone

## 7.3 Current Date and Time

```python
from datetime import datetime

current = datetime.now()

print(current)
```

## 7.4 Date Formatting

```python
from datetime import datetime

current = datetime.now()

formatted = current.strftime("%Y-%m-%d")

print(formatted)
```

## 7.5 Date Calculations

```python
from datetime import date, timedelta

today = date.today()

next_week = today + timedelta(days=7)

print(next_week)
```

## 7.6 Applications

Datetime is useful for:

- Training timestamps.
- Dataset collection dates.
- Experiment tracking.
- Model deployment records.
- Application logs.
- Scheduling tasks.

For distributed systems, understand time zones and prefer timezone-aware datetime objects.

---

# PART 08 — THE STATISTICS MODULE

## 8.1 Introduction

The statistics module provides basic statistical calculations.

Example:

```python
import statistics

data = [10, 20, 30, 40, 50]

print(statistics.mean(data))
print(statistics.median(data))
```

## 8.2 Important Concepts

### Mean

The arithmetic average.

\[
\text{Mean} = \frac{\sum x_i}{n}
\]

### Median

The middle value after sorting the observations.

### Mode

The most frequently occurring value.

### Variance

A measure of how values are spread around the mean.

### Standard Deviation

The square root of variance.

## 8.3 Why Statistics Matter in AI

Machine learning depends heavily on statistical reasoning.

Examples:

- Understanding data distributions.
- Identifying outliers.
- Evaluating prediction errors.
- Analyzing features.
- Understanding uncertainty.

Later, we will use NumPy, Pandas and Scikit-learn for larger datasets and more advanced workflows.

---

# PART 09 — THE OS MODULE

## 9.1 Introduction

The `os` module provides tools for interacting with the operating system.

Example:

```python
import os

print(os.getcwd())
```

## 9.2 Common Operations

```python
import os

print(os.name)
print(os.getcwd())
print(os.listdir("."))
print(os.path.exists("."))
print(os.path.isdir("."))
```

## 9.3 Environment Variables

Environment variables store configuration outside the source code.

Example:

```python
import os

python_path = os.environ.get("PYTHONPATH")

print(python_path)
```

## 9.4 Applications in AI Engineering

The OS module can help manage:

- Dataset directories.
- Model output directories.
- Experiment folders.
- Environment configuration.
- Application paths.

Never hardcode secrets or passwords into public repositories.

---

# PART 10 — THE PATHLIB MODULE

## 10.1 Introduction

`pathlib` provides an object-oriented way to work with filesystem paths.

Example:

```python
from pathlib import Path

current = Path.cwd()

print(current)
```

## 10.2 Important Methods

| Method | Purpose |
|---|---|
| cwd() | Current working directory |
| exists() | Check existence |
| is_file() | Check whether a file exists |
| is_dir() | Check whether a directory exists |
| mkdir() | Create a directory |
| suffix | File extension |
| name | Final path component |
| parent | Parent directory |

## 10.3 Creating Directories

```python
from pathlib import Path

folder = Path("datasets")

folder.mkdir(exist_ok=True)
```

## 10.4 Building File Paths

```python
from pathlib import Path

project = Path("AI-Project")

dataset = project / "data" / "training.csv"

print(dataset)
```

The `/` operator combines path components.

## 10.5 Why Pathlib Is Important

AI projects commonly use multiple directories:

```text
project/
    data/
    models/
    outputs/
    logs/
    notebooks/
```

Pathlib helps manage these paths in a clean, cross-platform manner.

---

# PART 11 — THE SYS MODULE

## 11.1 Introduction

The sys module provides access to interpreter-related functionality.

Example:

```python
import sys

print(sys.version)
print(sys.executable)
print(sys.platform)
```

## 11.2 Important Attributes

- sys.version
- sys.executable
- sys.platform
- sys.path
- sys.argv
- sys.maxsize

## 11.3 Module Search Path

Python uses a search path to locate importable modules.

You can inspect it using:

```python
import sys

for path in sys.path:
    print(path)
```

Understanding module search paths helps troubleshoot import errors.

---

# PART 12 — THE COLLECTIONS MODULE

## 12.1 Introduction

The collections module provides specialized data structures.

Examples include:

- Counter.
- defaultdict.
- deque.
- namedtuple.

## 12.2 Counter

Counter counts occurrences.

```python
from collections import Counter

words = [
    "Python",
    "AI",
    "Python",
    "Machine Learning"
]

result = Counter(words)

print(result)
```

Applications:

- Frequency analysis.
- Word counting.
- Category counting.
- Dataset analysis.

## 12.3 Defaultdict

A defaultdict provides a default value for missing keys.

```python
from collections import defaultdict

students = defaultdict(list)

students["Ali"].append(90)
students["Ali"].append(85)

print(dict(students))
```

## 12.4 Deque

A deque supports efficient operations at both ends.

```python
from collections import deque

queue = deque()

queue.append("Task 1")
queue.append("Task 2")

print(queue.popleft())
```

---

# PART 13 — THE JSON MODULE

## 13.1 What Is JSON?

JSON stands for JavaScript Object Notation.

It is a text format commonly used for exchanging structured data.

Example:

```json
{
    "name": "Abdulsamad",
    "course": "Artificial Intelligence",
    "active": true
}
```

## 13.2 Why JSON Is Important

JSON is used in:

- Web APIs.
- Application configuration.
- Model metadata.
- Experiment records.
- Data exchange.
- Application storage.

## 13.3 Python Dictionaries and JSON

Python dictionaries can be converted to JSON strings.

```python
import json

data = {
    "name": "Abdulsamad",
    "age": 22,
    "active": True
}

text = json.dumps(data, indent=4)

print(text)
```

## 13.4 JSON Conversion Functions

| Function | Purpose |
|---|---|
| dumps() | Python object to JSON string |
| loads() | JSON string to Python object |
| dump() | Write JSON to a file |
| load() | Read JSON from a file |

## 13.5 AI Configuration Example

```python
import json

config = {
    "learning_rate": 0.001,
    "epochs": 50,
    "batch_size": 32,
    "model": "NeuralNetwork"
}

with open("config.json", "w") as file:
    json.dump(config, file, indent=4)
```

This separates configuration from the training code.

---

# PART 14 — THE CSV MODULE

## 14.1 What Is CSV?

CSV stands for Comma-Separated Values.

It is a simple format for storing tabular information.

Example:

```text
name,age,score
Ali,22,90
Sara,21,95
John,23,85
```

## 14.2 Reading CSV Files

```python
import csv

with open("students.csv", "r", newline="") as file:

    reader = csv.reader(file)

    for row in reader:
        print(row)
```

## 14.3 Writing CSV Files

```python
import csv

records = [
    ["Name", "Score"],
    ["Ali", 90],
    ["Sara", 95]
]

with open("scores.csv", "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerows(records)
```

## 14.4 Applications

CSV is commonly used for:

- Student records.
- Sales records.
- Machine learning datasets.
- Data exports.
- Experiment results.

Later, Pandas will provide more advanced data manipulation.

---

# PART 15 — CREATING CUSTOM MODULES

## 15.1 Why Create Our Own Modules?

Built-in modules are useful, but professional projects also need reusable code written by the developer.

For example, we can create:

```text
my_project/
    main.py
    mathematics.py
```

## 15.2 mathematics.py

```python
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b
```

## 15.3 main.py

```python
import mathematics

print(mathematics.add(10, 5))
print(mathematics.subtract(10, 5))
print(mathematics.multiply(10, 5))
```

## 15.4 What Happens?

Python locates the module, executes its top-level statements and makes its definitions available through the imported module.

Importing a module normally caches it in `sys.modules`.

This means repeated imports generally reuse the loaded module within the same interpreter process.

---

# PART 16 — IMPORTING FUNCTIONS AND CLASSES

## 16.1 Importing a Function

```python
from mathematics import add

print(add(5, 10))
```

## 16.2 Importing Multiple Functions

```python
from mathematics import add, subtract, multiply
```

## 16.3 Importing a Class

Create a file called:

`student.py`

```python
class Student:

    def __init__(self, name):
        self.name = name

    def introduce(self):
        print(self.name)
```

Another file:

```python
from student import Student

student = Student("Abdulsamad")

student.introduce()
```

This is one of the foundations of professional Python development.

---

# PART 17 — UNDERSTANDING __name__ AND __main__

## 17.1 What Is __name__?

`__name__` is a special module attribute.

When a Python file runs directly, its name is usually:

```python
__main__
```

When imported, it normally receives its module name.

## 17.2 The Main Guard

```python
def main():
    print("Application started.")


if __name__ == "__main__":
    main()
```

## 17.3 Why Use the Main Guard?

It separates reusable definitions from code intended to run when the file is executed directly.

This is important when a module contains:

- Test demonstrations.
- Application entry points.
- Example executions.
- Development scripts.

## 17.4 Example

Imagine:

```text
calculator.py
main.py
```

The calculator module can define reusable functions.

The main file can call them.

Importing the calculator module should not automatically run unrelated demonstration code.

---

# PART 18 — PYTHON PACKAGES

## 18.1 What Is a Package?

A package organizes related modules into a directory structure.

Example:

```text
ai_engineering/
    __init__.py
    mathematics.py
    data_processing.py
    model.py
```

Here, `ai_engineering` is a regular Python package.

## 18.2 Why Packages Matter

As projects grow, individual modules become difficult to manage.

Packages create logical groups.

Examples:

- Data processing package.
- Machine learning package.
- Model evaluation package.
- Utility package.
- Configuration package.

## 18.3 The __init__.py File

A regular package commonly includes:

```text
__init__.py
```

It can be empty or contain package initialization code and selected exports.

Python also supports namespace packages that do not require an `__init__.py` file.

## 18.4 Example Package

```text
ai_project/
    main.py

    mathematics/
        __init__.py
        operations.py

    students/
        __init__.py
        student.py
```

## 18.5 Importing from a Package

```python
from mathematics.operations import add
```

Or:

```python
from students.student import Student
```

---

# PART 19 — ABSOLUTE AND RELATIVE IMPORTS

## 19.1 Absolute Imports

An absolute import describes the module using its package path.

Example:

```python
from ai_project.models.neural_network import NeuralNetwork
```

## 19.2 Relative Imports

Relative imports use dots to refer to nearby package modules.

Example:

```python
from .operations import add
```

The single dot represents the current package.

Two dots represent the parent package.

## 19.3 Which Should We Use?

Absolute imports are often clearer in larger applications.

Relative imports can be useful inside closely related package modules.

A module with relative imports should normally be executed through its package context rather than as an unrelated standalone file.

---

# PART 20 — VIRTUAL ENVIRONMENTS

## 20.1 What Is a Virtual Environment?

A virtual environment creates an isolated Python environment for a project.

It helps prevent dependency conflicts between projects.

Imagine:

Project A needs one version of a library.

Project B needs another version.

Using separate environments helps keep their dependencies independent.

## 20.2 Creating a Virtual Environment

```powershell
python -m venv .venv
```

## 20.3 Activating on Windows PowerShell

```powershell
.venv\Scripts\Activate.ps1
```

## 20.4 Activating on Windows Command Prompt

```cmd
.venv\Scripts\activate.bat
```

## 20.5 Deactivating

```powershell
deactivate
```

## 20.6 Why Use Virtual Environments?

1. Dependency isolation.
2. Cleaner projects.
3. Easier reproducibility.
4. Fewer version conflicts.
5. Better collaboration.
6. Easier deployment.

## 20.7 Important Note

A virtual environment is usually not committed to GitHub.

Add `.venv/` to `.gitignore`.

---

# PART 21 — PIP AND PACKAGE MANAGEMENT

## 21.1 What Is pip?

pip is Python's commonly used package installer.

It helps install and manage third-party Python packages.

## 21.2 Checking pip

```powershell
python -m pip --version
```

## 21.3 Installing Packages

```powershell
python -m pip install numpy
```

## 21.4 Installing Multiple Packages

```powershell
python -m pip install numpy pandas matplotlib
```

## 21.5 Checking Installed Packages

```powershell
python -m pip list
```

## 21.6 Viewing Package Information

```powershell
python -m pip show numpy
```

## 21.7 Upgrading pip

```powershell
python -m pip install --upgrade pip
```

Use trusted package sources and review dependencies before installing them.

---

# PART 22 — REQUIREMENTS.TXT

## 22.1 What Is requirements.txt?

A requirements file records project dependencies.

Example:

```text
numpy
pandas
matplotlib
scikit-learn
```

## 22.2 Generating a Requirements File

```powershell
python -m pip freeze > requirements.txt
```

## 22.3 Installing Requirements

```powershell
python -m pip install -r requirements.txt
```

## 22.4 Why Is It Important?

Imagine sharing a machine learning project with another engineer.

They need to install the appropriate dependencies.

A requirements file helps communicate which packages the project needs.

For professional projects, consider pinning and testing dependency versions.

---

# PART 23 — PROFESSIONAL PYTHON PROJECT ARCHITECTURE

## 23.1 Why Architecture Matters

Software architecture describes how the components of an application are organized and interact.

Good architecture helps:

- Maintainability.
- Testing.
- Reusability.
- Collaboration.
- Debugging.
- Scalability.

## 23.2 Example Structure

```text
ai_project/
|
|-- main.py
|-- README.md
|-- requirements.txt
|-- .gitignore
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
```

## 23.3 Responsibility of Each Directory

### config/

Contains application settings.

### data/

Contains dataset-related functionality.

### models/

Contains machine learning model definitions.

### utils/

Contains reusable helper functions.

### tests/

Contains automated tests.

### main.py

Acts as an application entry point.

---

# PART 24 — REUSABLE UTILITY MODULES

## 24.1 What Is a Utility Module?

A utility module contains reusable helper functions.

For example:

```text
utils/
    __init__.py
    mathematics.py
    data_helpers.py
    validation.py
```

## 24.2 Example

```python
def calculate_average(values):

    if not values:
        return None

    return sum(values) / len(values)
```

The function can be reused across different parts of an application.

## 24.3 Why Avoid Repeating Code?

Suppose five different files need to calculate averages.

Instead of implementing the same logic five times, place it in one reusable module.

This reduces duplication and makes maintenance easier.

---

# PART 25 — MODULES IN ARTIFICIAL INTELLIGENCE ENGINEERING

## 25.1 Why Modules Matter in AI

An AI application contains multiple responsibilities.

For example:

1. Data collection.
2. Data validation.
3. Data preprocessing.
4. Feature engineering.
5. Model training.
6. Model evaluation.
7. Prediction.
8. Model deployment.

Each responsibility can be organized into modules.

## 25.2 Example AI Project

```text
student_prediction/
    main.py

    data/
        __init__.py
        loader.py
        cleaner.py

    features/
        __init__.py
        engineering.py

    models/
        __init__.py
        predictor.py

    evaluation/
        __init__.py
        metrics.py

    utils/
        __init__.py
        helpers.py
```

## 25.3 Benefits

- Easier debugging.
- Clear separation of responsibilities.
- Reusable model components.
- Easier experimentation.
- Better collaboration.

---

# PART 26 — MACHINE LEARNING PROJECT ARCHITECTURE

A typical machine learning project may follow this structure:

```text
machine_learning_project/
    README.md
    requirements.txt
    train.py
    predict.py

    data/
        raw/
        processed/

    notebooks/

    src/
        __init__.py

        data/
            __init__.py
            loader.py

        preprocessing/
            __init__.py
            cleaner.py

        models/
            __init__.py
            trainer.py

        evaluation/
            __init__.py
            metrics.py

    tests/
        test_data.py
        test_models.py

    outputs/
        reports/
        figures/
```

This is an example architecture, not a mandatory structure for every machine learning project.

---

# PART 27 — DEEP LEARNING PROJECT ARCHITECTURE

As we move into neural networks and computer vision, our projects will become more complex.

A possible structure:

```text
deep_learning_project/
    README.md
    requirements.txt
    train.py
    evaluate.py
    predict.py

    configs/
        model_config.json

    data/
        raw/
        processed/

    models/
        __init__.py
        cnn.py
        classifier.py

    training/
        __init__.py
        trainer.py

    evaluation/
        __init__.py
        metrics.py

    utils/
        __init__.py
        visualization.py

    checkpoints/
    logs/
    tests/
```

## 27.1 What Each Component Does

**models/**

Contains neural network architectures.

**training/**

Contains training loops and related functionality.

**evaluation/**

Contains evaluation metrics and procedures.

**configs/**

Contains model and experiment configuration.

**checkpoints/**

Stores saved model states.

**logs/**

Stores training and experiment logs.

**utils/**

Contains reusable supporting functions.

---

# PART 28 — COMMON IMPORT ERRORS

## 28.1 ModuleNotFoundError

This occurs when Python cannot locate a requested module.

Example:

```text
ModuleNotFoundError: No module named 'numpy'
```

Possible solutions:

- Check the active Python environment.
- Install the missing dependency.
- Check the module name.
- Check the Python import path.

## 28.2 ImportError

This occurs when an import cannot retrieve the requested name.

Possible causes:

- The function does not exist.
- The class name is incorrect.
- A circular import exists.
- The wrong module is being imported.

## 28.3 Circular Imports

A circular import occurs when modules depend on each other in a cycle.

Example:

Module A imports B.

Module B imports A.

This can create partially initialized modules and confusing errors.

Solutions:

- Reduce unnecessary dependencies.
- Move shared functionality into a third module.
- Improve module boundaries.
- Delay certain imports when appropriate.

## 28.4 Naming Conflicts

Avoid naming your files after standard-library modules.

For example:

```text
random.py
json.py
statistics.py
```

These filenames can interfere with importing the actual standard-library modules.

Prefer descriptive names such as:

```text
random_experiments.py
json_helpers.py
statistics_analysis.py
```

---

# PART 29 — PYTHON ENGINEERING BEST PRACTICES

1. Use meaningful module names.
2. Keep modules focused.
3. Avoid enormous files.
4. Use explicit imports.
5. Avoid wildcard imports.
6. Avoid circular dependencies.
7. Use virtual environments.
8. Maintain dependency records.
9. Write module docstrings.
10. Keep reusable logic separate.
11. Use pathlib for filesystem paths.
12. Use the main guard.
13. Write tests.
14. Document project architecture.
15. Keep secrets out of source control.
16. Avoid unnecessary dependencies.
17. Use version control.
18. Organize code consistently.
19. Follow PEP 8.
20. Prefer simple and maintainable designs.

---

# PART 30 — PRACTICAL PROJECT ONE
# PERSONAL MATHEMATICS PACKAGE

## Objective

Create a package containing reusable mathematical functions.

### Required structure

```text
mathematics_project/
    main.py

    mathematics/
        __init__.py
        basic.py
        advanced.py
```

### basic.py

Create:

- add()
- subtract()
- multiply()
- divide()

### advanced.py

Create:

- square()
- cube()
- factorial()
- power()

### main.py

Import and execute all functions.

### Learning outcomes

- Create modules.
- Import functions.
- Organize packages.
- Reuse code.

---

# PART 31 — PRACTICAL PROJECT TWO
# STUDENT RECORD PACKAGE

## Objective

Create a student management package.

### Required structure

```text
student_project/
    main.py

    students/
        __init__.py
        student.py
        manager.py
```

### student.py

Create a Student class.

Attributes:

- Student ID.
- Name.
- Course.
- Score.

Methods:

- display()
- calculate_grade()

### manager.py

Create a StudentManager class.

Methods:

- add_student()
- find_student()
- remove_student()
- display_all()

### main.py

Create students and manage their records.

---

# PART 32 — PRACTICAL PROJECT THREE
# AI MODEL REGISTRY PACKAGE

## Objective

Create a reusable AI model registry.

### Required structure

```text
ai_registry/
    main.py

    registry/
        __init__.py
        model.py
        manager.py

    config/
        __init__.py
        settings.py
```

### model.py

Create an AIModel class.

Attributes:

- Name.
- Architecture.
- Accuracy.
- Version.

### manager.py

Create a ModelManager class.

Methods:

- register_model()
- find_model()
- list_models()
- remove_model()

### settings.py

Store configuration constants.

### main.py

Import and use the registry.

### Future extension

Later, connect this registry to actual Scikit-learn and PyTorch models.

---

# PART 33 — BEGINNER EXERCISES

Complete these independently.

1. Import the math module and calculate the square root of 144.
2. Import random and generate ten random integers.
3. Use statistics to calculate the average of ten examination scores.
4. Use datetime to display today's date.
5. Use pathlib to inspect the current directory.
6. Use os to display the current working directory.
7. Use collections.Counter to count repeated words.
8. Convert a Python dictionary to JSON.
9. Create a CSV file containing five students.
10. Display the Python version using sys.

---

# PART 34 — INTERMEDIATE EXERCISES

11. Create your own mathematics.py module.
12. Import three functions into another file.
13. Create a Student class in a separate module.
14. Import that Student class into main.py.
15. Create a package with three modules.
16. Create an __init__.py file.
17. Use the main guard correctly.
18. Create a reusable validation module.
19. Create a utility package.
20. Store application settings in a separate module.

---

# PART 35 — ADVANCED ENGINEERING EXERCISES

21. Build a student management package.
22. Build an inventory management package.
23. Build an AI model registry.
24. Build a data processing package.
25. Create a training configuration module.
26. Design a machine learning project architecture.
27. Create a logging module.
28. Create a reusable evaluation module.
29. Create a package that separates data loading from model training.
30. Design a deep learning project directory.

---

# PART 36 — REVISION QUESTIONS

Answer these without looking at the notes.

1. What is a Python module?
2. What is a Python package?
3. What is the difference between a module and a package?
4. Why do developers use modules?
5. What does import do?
6. What is an import alias?
7. What is the Python Standard Library?
8. What does the math module provide?
9. What does random.seed() do?
10. What is datetime used for?
11. What is the difference between mean and median?
12. What does the os module provide?
13. Why use pathlib?
14. What does sys.path represent?
15. What does Counter do?
16. What is JSON?
17. What is CSV?
18. What is a custom module?
19. What does __name__ represent?
20. Why use if __name__ == "__main__"?
21. What is __init__.py?
22. What is an absolute import?
23. What is a relative import?
24. What is a virtual environment?
25. What does pip do?
26. Why use requirements.txt?
27. What is a dependency?
28. What is a circular import?
29. Why should modules have clear responsibilities?
30. How are modules useful in AI engineering?

---

# PART 37 — DAY 09 PRACTICAL ASSESSMENT

**Total: 100 marks**

| Assessment | Marks |
|---|---:|
| Module fundamentals | 10 |
| Import techniques | 10 |
| Standard library | 10 |
| JSON and CSV | 10 |
| Custom modules | 10 |
| Classes in modules | 10 |
| Packages | 10 |
| Virtual environments and pip | 10 |
| Project architecture | 10 |
| AI engineering package | 10 |
| **TOTAL** | **100** |

### Performance targets

- 90–100: Excellent.
- 80–89: Strong understanding.
- 70–79: Good progress.
- 60–69: More practical work needed.
- Below 60: Review and repeat the lesson.

---

# PART 38 — DAY 09 COMPLETION CHECKLIST

## Theory

- [ ] Understand modules.
- [ ] Understand packages.
- [ ] Understand imports.
- [ ] Understand aliases.
- [ ] Understand the standard library.
- [ ] Understand JSON.
- [ ] Understand CSV.
- [ ] Understand __name__.
- [ ] Understand __main__.
- [ ] Understand virtual environments.
- [ ] Understand pip.
- [ ] Understand requirements.txt.
- [ ] Understand project architecture.

## Practical

- [ ] Run lesson_9.py.
- [ ] Create mathematics.py.
- [ ] Import your own functions.
- [ ] Create a custom package.
- [ ] Import a class from another file.
- [ ] Create a virtual environment.
- [ ] Install a Python package.
- [ ] Generate requirements.txt.
- [ ] Build a student management package.
- [ ] Build an AI model registry.

## Documentation

- [ ] Save lesson_9.py.
- [ ] Save lesson_9.md.
- [ ] Review all examples.
- [ ] Complete the revision questions.
- [ ] Record difficult concepts.
- [ ] Publish the lesson to GitHub.

---

# PART 39 — CONNECTION TO THE 14-MONTH ENGINEERING ROADMAP

Today's knowledge will support future engineering work.

| Future Subject | Connection |
|---|---|
| NumPy | Importing numerical libraries |
| Pandas | Data processing modules |
| Matplotlib | Visualization packages |
| Scikit-learn | Reusable model components |
| PyTorch | Neural network modules |
| Computer Vision | Organized image-processing pipelines |
| Transformers | Modular model architectures |
| LLM Engineering | Application packages |
| RAG | Retrieval and indexing components |
| AI Agents | Tools and reusable services |
| Production AI | Maintainable application architecture |

---

# PART 40 — PERSONAL LEARNING JOURNAL

## What I learned today

Write your own explanation of:

1. Modules.
2. Packages.
3. Imports.
4. Virtual environments.
5. Project architecture.

## What I built

Document the modules and packages you created.

## What I found difficult

Identify concepts that require more practice.

## What I want to improve

Record areas that need further study.

## My engineering progress

Describe how today's lesson contributes to your development as an AI Systems Engineer.

---

# FINAL DAY 09 SUMMARY

Today we moved beyond writing Python code in individual files.

We learned how to organize Python applications using modules, packages and reusable components.

We explored the Python Standard Library, custom imports, JSON, CSV, virtual environments, pip and professional project architecture.

Most importantly, we connected these concepts to machine learning and deep learning applications.

A professional AI engineer must understand not only how to write code, but also how to organize, reuse, test and maintain it.

## ENGINEERING PHILOSOPHY

**LEARN → UNDERSTAND → CODE → EXPERIMENT → BUILD → DOCUMENT → IMPROVE**

---

**AI SYSTEMS ENGINEERING**

**MONTH 01 — PYTHON PROGRAMMING**

**DAY 09 — MODULES, PACKAGES AND PROJECT ARCHITECTURE**

*Learn deeply. Build consistently. Improve endlessly.*
