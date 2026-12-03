# PYTHON DAY 06 — MODULES, PACKAGES AND IMPORTS

**Programme:** AI Systems Engineering — 14 Months  
**Module:** Month 01 — Python Programming  
**Lesson:** 06  
**Level:** Beginner to Intermediate

---

# 1. INTRODUCTION

As Python applications grow, putting all code into one file
becomes difficult to maintain.

Professional developers divide applications into smaller
reusable files.

Python provides modules and packages to organize code.

Modules and packages help us:

- Reuse code.
- Avoid unnecessary duplication.
- Organize large applications.
- Improve testing.
- Maintain software.
- Collaborate with other developers.
- Build scalable AI applications.

# 2. WHAT IS A MODULE?

A module is a Python file containing code.

A module can contain:

- Variables.
- Functions.
- Classes.
- Constants.
- Import statements.

Example structure:

```text
project/
    main.py
    calculator.py
    student.py
```

Each Python file can be imported as a module.

# 3. WHY DO WE NEED MODULES?

Imagine building an AI application containing:

- Data cleaning.
- Data visualization.
- Model training.
- Model evaluation.
- Prediction.
- API development.

Putting everything into one file makes the project difficult
to understand.

A modular project separates these responsibilities.

# 4. IMPORTING A MODULE

The `import` keyword loads a module.

```python
import math

print(math.sqrt(64))
print(math.pi)
```

The module name is used to access its members.

# 5. IMPORTING SPECIFIC FUNCTIONS

You can import selected functions.

```python
from math import sqrt, factorial

print(sqrt(100))
print(factorial(5))
```

This avoids repeatedly writing the module prefix.

# 6. IMPORT ALIASES

Aliases give modules shorter names.

```python
import statistics as stats
import datetime as dt

print(stats.mean([10, 20, 30]))
print(dt.date.today())
```

Common examples:

- `import numpy as np`
- `import pandas as pd`
- `import matplotlib.pyplot as plt`

# 7. IMPORTING EVERYTHING

Python allows:

```python
from math import *
```

However, this is generally discouraged because it can:

- Make code difficult to understand.
- Create naming conflicts.
- Hide where functions originated.

Prefer explicit imports.

# 8. BUILT-IN MODULES

Python includes a large standard library.

You do not need to install these modules separately.

Important modules:

| Module | Purpose |
|---|---|
| math | Mathematical operations |
| random | Random numbers |
| statistics | Statistical calculations |
| datetime | Dates and times |
| os | Operating system operations |
| sys | Python interpreter information |
| pathlib | File paths |
| json | JSON data |
| csv | CSV files |
| collections | Specialized containers |
| itertools | Iterator utilities |
| functools | Higher-order functions |
| re | Regular expressions |
| logging | Application logging |
| argparse | Command-line arguments |
| unittest | Testing |

# 9. MATH MODULE

```python
import math

print(math.sqrt(144))
print(math.factorial(5))
print(math.ceil(4.2))
print(math.floor(4.8))
print(math.gcd(24, 36))
```

Useful for numerical calculations.

# 10. RANDOM MODULE

```python
import random

print(random.randint(1, 100))
print(random.choice(["Python", "AI", "ML"]))

numbers = [1, 2, 3, 4, 5]
random.shuffle(numbers)

print(numbers)
```

Randomness is useful in simulations and educational
machine learning experiments.

For reproducibility:

```python
random.seed(42)
```

# 11. STATISTICS MODULE

```python
import statistics

scores = [70, 80, 90, 100]

print(statistics.mean(scores))
print(statistics.median(scores))
print(statistics.stdev(scores))
```

Important concepts:

- Mean: arithmetic average.
- Median: middle value.
- Variance: average squared deviation from the mean.
- Standard deviation: square root of variance.

# 12. DATETIME MODULE

```python
from datetime import datetime, date

now = datetime.now()

print(now)
print(now.year)
print(now.month)

print(date.today())
```

Formatting:

```python
print(now.strftime("%Y-%m-%d"))
```

# 13. OS MODULE

The `os` module provides operating-system functionality.

```python
import os

print(os.getcwd())
print(os.name)
```

Create a directory:

```python
os.makedirs("data", exist_ok=True)
```

List files:

```python
print(os.listdir("."))
```

# 14. PATHLIB MODULE

`pathlib` provides an object-oriented way to work with paths.

```python
from pathlib import Path

folder = Path("data")
folder.mkdir(exist_ok=True)

file = folder / "students.txt"

file.write_text("Python Learning", encoding="utf-8")

print(file.exists())
print(file.read_text(encoding="utf-8"))
```

Pathlib is generally preferred for modern Python path handling.

# 15. SYS MODULE

```python
import sys

print(sys.version)
print(sys.executable)
print(sys.path)
```

`sys.path` helps Python determine where to search
for imported modules.

# 16. JSON MODULE

JSON is a common format for exchanging data.

```python
import json

student = {
    "name": "Ali",
    "score": 90
}

encoded = json.dumps(student, indent=4)

print(encoded)

decoded = json.loads(encoded)

print(decoded["name"])
```

Saving JSON:

```python
with open("student.json", "w", encoding="utf-8") as file:
    json.dump(student, file, indent=4)
```

Loading JSON:

```python
with open("student.json", encoding="utf-8") as file:
    data = json.load(file)
```

# 17. CSV MODULE

CSV stands for Comma-Separated Values.

It is commonly used for tabular datasets.

```python
import csv

with open("students.csv", "w", newline="",
          encoding="utf-8") as file:

    writer = csv.writer(file)

    writer.writerow(["Name", "Score"])
    writer.writerow(["Ali", 90])
    writer.writerow(["Sarah", 95])
```

Reading CSV:

```python
with open("students.csv", newline="",
          encoding="utf-8") as file:

    reader = csv.reader(file)

    for row in reader:
        print(row)
```

# 18. COLLECTIONS MODULE

Collections provides specialized data structures.

```python
from collections import Counter

languages = [
    "Python", "Python", "Java", "Python"
]

counts = Counter(languages)

print(counts)
```

Other useful tools:

- Counter: counts elements.
- defaultdict: supplies default values.
- deque: efficient operations at both ends.
- namedtuple: tuple-like records with named fields.

# 19. ITERTOOLS MODULE

`itertools` provides tools for working with iterators.

```python
from itertools import combinations

items = ["Python", "AI", "Data"]

print(list(combinations(items, 2)))
```

Useful for combinations and permutations.

# 20. FUNCTOOLS MODULE

```python
from functools import reduce

numbers = [1, 2, 3, 4]

result = reduce(
    lambda a, b: a + b,
    numbers
)

print(result)
```

`lru_cache` can cache function results.

# 21. CREATING YOUR OWN MODULE

Create a file called:

`math_tools.py`

```python
def add(a, b):
    return a + b

def multiply(a, b):
    return a * b
```

Create another file called:

`main.py`

```python
from math_tools import add, multiply

print(add(10, 20))
print(multiply(5, 4))
```

Both files should be in the same importable directory.

# 22. WHAT IS A PACKAGE?

A package organizes related Python modules.

Example:

```text
my_project/
    main.py
    my_package/
        __init__.py
        math_tools.py
        text_tools.py
        data_tools.py
```

A package can contain multiple modules.

The `__init__.py` file marks a regular package and can
also expose selected package functionality.

# 23. IMPORTING FROM A PACKAGE

```python
from my_package.math_tools import add

print(add(10, 20))
```

You can also import the module:

```python
from my_package import math_tools

print(math_tools.add(10, 20))
```

# 24. UNDERSTANDING __INIT__.PY

Example:

```python
from .math_tools import add
from .text_tools import clean_text
```

This allows selected functionality to be exposed
through the package.

# 25. THE __NAME__ VARIABLE

Every Python module has a special `__name__` variable.

When executed directly, its value is normally:

`__main__`

When imported, it normally contains the module name.

Example:

```python
def main():
    print("Application started")

if __name__ == "__main__":
    main()
```

This prevents application startup code from running
automatically when the file is imported.

# 26. RELATIVE AND ABSOLUTE IMPORTS

Absolute import:

```python
from my_package.math_tools import add
```

Relative import inside a package:

```python
from .math_tools import add
```

Relative imports are used within packages.

# 27. WHAT IS PIP?

Pip is Python's package installer.

Check pip:

```powershell
python -m pip --version
```

Upgrade pip:

```powershell
python -m pip install --upgrade pip
```

Install NumPy:

```powershell
python -m pip install numpy
```

Install Pandas:

```powershell
python -m pip install pandas
```

Install Matplotlib:

```powershell
python -m pip install matplotlib
```

# 28. VIRTUAL ENVIRONMENTS

A virtual environment isolates project dependencies.

This prevents different projects from interfering
with each other's installed packages.

Create:

```powershell
python -m venv .venv
```

Activate on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Deactivate:

```powershell
deactivate
```

If PowerShell blocks activation, you can use the
environment's Python executable directly:

```powershell
.\.venv\Scripts\python.exe --version
```

Avoid changing system-wide execution policy unnecessarily.

# 29. REQUIREMENTS.TXT

A requirements file records project dependencies.

Example:

```text
numpy
pandas
matplotlib
scikit-learn
```

Install:

```powershell
python -m pip install -r requirements.txt
```

Export installed packages:

```powershell
python -m pip freeze > requirements.txt
```

For reproducible projects, use tested dependency versions.

# 30. IMPORT ERRORS

Common errors:

### ModuleNotFoundError

Python cannot locate a module.

Possible causes:

- Package is not installed.
- Wrong module name.
- Incorrect project structure.
- Incorrect Python interpreter.
- Incorrect import path.

### ImportError

A requested name cannot be imported.

### Circular imports

Two modules depend on each other in a circular way.

Solutions:

- Improve module responsibilities.
- Move shared functionality into another module.
- Avoid unnecessary cross-imports.

# 31. UNDERSTANDING PYTHON PATHS

Python searches directories in `sys.path`.

```python
import sys

for path in sys.path:
    print(path)
```

The current project structure and interpreter
determine whether an import works.

# 32. AI ENGINEERING APPLICATIONS

Modules and packages are essential in AI engineering.

A machine learning project could use:

```text
machine_learning_project/
    main.py
    config.py

    data/
        raw/
        processed/

    preprocessing/
        __init__.py
        cleaning.py
        normalization.py

    models/
        __init__.py
        training.py
        prediction.py

    evaluation/
        __init__.py
        metrics.py

    utils/
        __init__.py
        logging_tools.py
```

Responsibilities:

- preprocessing: prepares data.
- models: trains and predicts.
- evaluation: measures model performance.
- utils: shared application utilities.
- config: stores project configuration.

# 33. AI DATA NORMALIZATION EXAMPLE

```python
def normalize(values):
    minimum = min(values)
    maximum = max(values)

    if minimum == maximum:
        return [0.0 for _ in values]

    return [
        (value - minimum) / (maximum - minimum)
        for value in values
    ]

print(normalize([10, 20, 30, 40]))
```

This is a simple educational min-max normalization example.

# 34. AI PREDICTION EXAMPLE

```python
def predict(features, weights, bias):
    if len(features) != len(weights):
        raise ValueError("Dimensions must match")

    return sum(
        x * w for x, w in zip(features, weights)
    ) + bias
```

This demonstrates a simplified linear model.

# 35. MINI PROJECT — REUSABLE AI TOOLKIT

Create a package with three modules:

```text
ai_toolkit/
    __init__.py
    math_tools.py
    text_tools.py
    data_tools.py
```

Requirements:

1. Mathematical calculations.
2. Text cleaning.
3. Word counting.
4. Numerical normalization.
5. Dataset statistics.
6. Input validation.
7. Reusable functions.
8. A main application importing the modules.

The accompanying `day_06_modules_demo` folder
contains a working example.

# 36. BEGINNER PRACTICAL EXERCISES

1. Import math.
2. Calculate a square root.
3. Import statistics.
4. Calculate a mean.
5. Import random.
6. Generate random numbers.
7. Display today's date.
8. Format a date.
9. Create a text file with pathlib.
10. Read the text file.
11. Convert a dictionary into JSON.
12. Load JSON.
13. Write a CSV file.
14. Read CSV.
15. Count words using a custom function.

# 37. INTERMEDIATE EXERCISES

16. Create calculator.py.
17. Import calculator functions.
18. Create text_tools.py.
19. Create data_tools.py.
20. Build a package with __init__.py.
21. Import from a package.
22. Use aliases.
23. Create a virtual environment.
24. Install a package using pip.
25. Generate requirements.txt.
26. Use Counter.
27. Use defaultdict.
28. Use itertools.
29. Use functools.
30. Handle ModuleNotFoundError.

# 38. ADVANCED EXERCISES

31. Build a multi-file student management system.
32. Build a reusable numerical toolkit.
33. Build a data preprocessing package.
34. Create a configuration module.
35. Create a logging module.
36. Organize an AI project into packages.
37. Prevent circular imports.
38. Create a command-line application.
39. Write tests for custom modules.
40. Document every public function.

# 39. DAY 06 ASSESSMENT

Answer these questions:

1. What is a Python module?
2. What is a Python package?
3. What does import do?
4. What is an import alias?
5. What is the Python standard library?
6. What does pathlib do?
7. What is the difference between JSON and CSV?
8. What is pip?
9. What is a virtual environment?
10. Why do we use requirements.txt?
11. What does __init__.py do?
12. What is __name__?
13. What is __main__?
14. What is a relative import?
15. What is an absolute import?
16. What causes ModuleNotFoundError?
17. What is a circular import?
18. What is sys.path?
19. Why should AI projects use modules?
20. How would you organize a machine learning project?

# 40. COMPLETION CHECKLIST

- [ ] Understand Python modules.
- [ ] Use import statements.
- [ ] Use import aliases.
- [ ] Practise standard library modules.
- [ ] Create custom modules.
- [ ] Create Python packages.
- [ ] Understand __init__.py.
- [ ] Understand __name__ and __main__.
- [ ] Use pathlib.
- [ ] Read and write JSON.
- [ ] Read and write CSV.
- [ ] Understand pip.
- [ ] Create a virtual environment.
- [ ] Create requirements.txt.
- [ ] Understand common import errors.
- [ ] Complete the reusable AI toolkit.
- [ ] Complete the assessment.

---

# 41. NEXT LESSON — DAY 07

**Object-Oriented Programming (OOP)**

Topics:

1. Classes and objects.
2. Attributes and methods.
3. Constructors.
4. The self parameter.
5. Instance variables.
6. Class variables.
7. Encapsulation.
8. Inheritance.
9. Polymorphism.
10. Abstraction.
11. Composition.
12. Magic methods.
13. Building reusable AI classes.

**Learning philosophy:**

Learn → Understand → Code → Experiment → Build → Test → Document.

**AI SYSTEMS ENGINEERING — MONTH 01**

Python is not just about writing code.
It is about designing software systems that can grow.
