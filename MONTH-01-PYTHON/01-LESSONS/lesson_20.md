<div align="center">

<img src="https://img.shields.io/badge/AI_SYSTEMS_ENGINEERING-DAY_20-2563EB?style=for-the-badge&logo=python&logoColor=white" />

# 📦 DAY 20 — MODULES, PACKAGES AND PROJECT ORGANISATION

### MODULES · PACKAGES · IMPORTS · VIRTUAL ENVIRONMENTS · PROJECT LAYOUT

<img src="https://img.shields.io/badge/PYTHON-MODULES-3776AB?style=for-the-badge&logo=python&logoColor=white" />
<img src="https://img.shields.io/badge/SOFTWARE_ENGINEERING-PROJECT_STRUCTURE-8B5CF6?style=for-the-badge" />
<img src="https://img.shields.io/badge/MONTH_01-DAY_20-16A34A?style=for-the-badge" />

<br>

**SPLIT · ORGANISE · IMPORT · ENVIRONMENT · SCALE**

*Moving from single files
to structured, installable projects.*

</div>

---

# 📚 TABLE OF CONTENTS

1. Learning Objectives
2. Why Organisation Matters
3. What Is a Module
4. Importing Modules
5. Import Styles
6. The `import ... as` Alias
7. From-Import
8. Absolute vs Relative Imports
9. The Module Search Path (`sys.path`)
10. The `__name__` Special Variable
11. The `if __name__ == "__main__"` Pattern
12. Module Docstrings
13. What Is a Package
14. Package Structure and `__init__.py`
15. Subpackages
16. Exposing a Public API
17. `__all__` and Public Names
18. Namespaces
19. The Standard Library Tour
20. Useful Standard Library Modules
21. Third-Party Packages
22. Why Virtual Environments Matter
23. Creating a Virtual Environment
24. Activating a Virtual Environment
25. `requirements.txt`
26. `pyproject.toml`
27. Installing and Freezing Dependencies
28. Project Layout
29. `src` Layout vs Flat Layout
30. Separating Concerns Across Modules
31. Configuration Management
32. Environment Variables
33. `.env` Files
34. Secrets Management
35. A Logging Configuration Module
36. The Application Entry Point
37. `__main__.py` and `python -m`
38. Circular Imports
39. Avoiding Circular Dependencies
40. Module-Level vs Function-Level Imports
41. Lazy Imports
42. Packaging and Distribution
43. Versioning
44. README and Project Documentation
45. Git and `.gitignore`
46. Task Automation
47. Linting and Formatting Tools
48. Continuous Integration
49. Practical Project — Modular Student System
50. Exercises
51. Assessment
52. Revision Notes
53. Connection to AI Engineering
54. Completion Checklist

---

# 01. 🎯 LEARNING OBJECTIVES

Welcome to Day 20.

On Day 19 we learned how to keep software correct
through error handling, debugging and testing.

Today we learn how to keep software **organised**
as it grows.

A program that lives in one file is easy to start
and hard to maintain.

A professional application is split into
modules, packages and configuration.

## Learning Outcomes

By the end of this lesson, we should be able to:

- Explain what a module is.
- Import modules in several ways.
- Use aliases and from-imports correctly.
- Distinguish absolute and relative imports.
- Understand `sys.path`.
- Use the `__name__` variable.
- Write the main guard.
- Create packages with `__init__.py`.
- Build subpackages.
- Expose a clean public API.
- Use `__all__`.
- Navigate the standard library.
- Install third-party packages.
- Create and use virtual environments.
- Manage dependencies with `requirements.txt`.
- Describe a modern project with `pyproject.toml`.
- Structure a project professionally.
- Configure logging and settings.
- Avoid circular imports.
- Package and version a project.
- Automate quality checks.

## Engineering Objectives

The objective is not to memorise the standard library.

The objective is to make code:

- Easy to find.
- Easy to reuse.
- Easy to test.
- Easy to install.
- Easy to extend.

Good organisation is invisible when it works
and painful when it is missing.

---

# 02. 🧠 WHY ORGANISATION MATTERS

Imagine a Python file with 5,000 lines.

It contains:

- Database code.
- Business rules.
- Logging.
- Input validation.
- Command-line handling.
- Utility functions.

Every change risks breaking something unrelated.

## Problems With One Large File

| Problem | Consequence |
|---|---|
| Hard to navigate | Slow development |
| Mixed responsibilities | Difficult testing |
| Name collisions | Subtle bugs |
| No reuse | Duplicated logic |
| Hard to review | More mistakes |

## Benefits of Modules and Packages

- Clear ownership of code.
- Smaller, focused files.
- Reusable components.
- Easier testing.
- Cleaner imports.
- Professional structure.

Organisation is a form of communication.

It tells other engineers where things belong.

---

# 03. 🧩 WHAT IS A MODULE

A module is a Python file containing code.

The filename becomes the module name.

```text
calculator.py  →  calculator
```

Given a file `calculator.py`:

```python
def add(a, b):
    return a + b
```

We can import it elsewhere.

## Modules Can Contain

- Functions.
- Classes.
- Variables.
- Constants.
- Executable statements.
- Docstrings.

A module is the smallest unit of reusable code.

---

# 04. 📥 IMPORTING MODULES

Python provides several import forms.

## Import the Whole Module

```python
import math

print(math.sqrt(16))
```

## Import With an Alias

```python
import math as m

print(m.sqrt(16))
```

## Import Specific Names

```python
from math import sqrt

print(sqrt(16))
```

## Import Specific Names With Aliases

```python
from math import sqrt as square_root

print(square_root(16))
```

Each style has trade-offs.

---

# 05. 🎛️ IMPORT STYLES

Choosing an import style affects readability.

| Style | Example | When to Use |
|---|---|---|
| Module import | `import math` | Clear ownership |
| Aliased module | `import numpy as np` | Common conventions |
| From-import | `from math import sqrt` | Short, focused use |
| Star import | `from math import *` | Avoid in real code |

## Why Avoid Star Imports

```python
from math import *
from statistics import *
```

This hides where names come from
and can silently overwrite names.

Prefer explicit imports.

---

# 06. 🏷️ THE `import ... as` ALIAS

Aliases are useful for long names
and established conventions.

```python
import datetime as dt

now = dt.datetime.now()
```

## Common Conventions

| Package | Common Alias |
|---|---|
| `numpy` | `np` |
| `pandas` | `pd` |
| `matplotlib.pyplot` | `plt` |
| `datetime` | `dt` (sometimes) |

Aliases should improve clarity, not obscure it.

---

# 07. 🎯 FROM-IMPORT

A from-import brings specific names into scope.

```python
from pathlib import Path

path = Path("data/students.csv")
```

## Trade-Offs

- Shorter usage.
- Less obvious origin.
- Possible name collisions.

## Best Practice

Use from-imports for a small number of names.

Use full module imports when the origin matters.

---

# 08. 🧭 ABSOLUTE VS RELATIVE IMPORTS

## Absolute Import

Starts from the project or package root.

```python
from app.services import StudentService
```

## Relative Import

Starts from the current package.

```python
from .models import Student
from ..utils import helpers
```

| Symbol | Meaning |
|---|---|
| `.` | Current package |
| `..` | Parent package |

## Guidance

- Prefer absolute imports in application code.
- Use relative imports inside a package for siblings.
- Be consistent within a project.

Relative imports cannot run in a script
that is executed directly as the main file.

---

# 09. 🗺️ THE MODULE SEARCH PATH (`sys.path`)

When we import a module, Python searches
through a list of locations.

```python
import sys

for location in sys.path:
    print(location)
```

## Search Order

1. The script's directory.
2. Paths from the `PYTHONPATH` variable.
3. Standard library directories.
4. Site-packages (installed packages).

## Important

Do not name your file after a standard module.

A file named `random.py` can shadow the standard
`random` module and cause confusing errors.

---

# 10. 🏷️ THE `__name__` SPECIAL VARIABLE

Every module has a `__name__` attribute.

- When imported, `__name__` is the module name.
- When run directly, `__name__` is `"__main__"`.

```python
print(__name__)
```

This lets a file behave differently
when imported versus executed.

---

# 11. 🚪 THE `if __name__ == "__main__"` PATTERN

The main guard separates reusable code
from executable code.

```python
def main():
    print("Application starting...")


if __name__ == "__main__":
    main()
```

## Why It Matters

- Importing the module does not run the app.
- The module can be reused safely.
- Tests can import functions freely.
- The entry point is explicit.

This is a fundamental professional pattern.

---

# 12. 📖 MODULE DOCSTRINGS

A module docstring explains the module's purpose.

```python
"""
Student data models and validation rules.

This module contains the Student dataclass
and related validation helpers.
"""
```

## Accessing a Docstring

```python
import math

print(math.__doc__)
```

Good docstrings help tools and humans
understand a module without reading all its code.

---

# 13. 📦 WHAT IS A PACKAGE

A package is a directory containing modules.

```text
app/
├── __init__.py
├── models.py
└── services.py
```

The directory becomes an importable package.

```python
from app.models import Student
```

Packages let us group related modules
into a single namespace.

---

# 14. 🗂️ PACKAGE STRUCTURE AND `__init__.py`

The `__init__.py` file marks a directory as a package.

It can also:

- Initialise package state.
- Re-export names.
- Define `__all__`.
- Contain package documentation.

## Example

```python
# app/__init__.py
"""Application package."""

from .models import Student
from .services import StudentService

__all__ = ["Student", "StudentService"]
```

Now callers can import directly from the package.

```python
from app import Student, StudentService
```

Modern Python supports namespace packages
without `__init__.py`, but explicit packages
are clearer for most projects.

---

# 15. 🧱 SUBPACKAGES

Packages can contain other packages.

```text
app/
├── __init__.py
├── models.py
├── services.py
└── utils/
    ├── __init__.py
    └── helpers.py
```

Import a subpackage module:

```python
from app.utils.helpers import slugify
```

Subpackages keep large applications organised
by feature or responsibility.

---

# 16. 🌐 EXPOSING A PUBLIC API

A package should present a clean surface.

Instead of forcing callers to know
the internal file layout, re-export key names.

```python
# app/__init__.py
from .models import Student
from .services import StudentService

__all__ = ["Student", "StudentService"]
```

## Benefits

- Callers use a stable interface.
- Internal files can move.
- Imports stay readable.

This is a simple form of encapsulation
at the package level.

---

# 17. 🔒 `__all__` AND PUBLIC NAMES

`__all__` lists the names exported by a module.

```python
__all__ = ["Student", "StudentService"]
```

## Effects

- Controls `from package import *`.
- Documents the public API.
- Signals what is safe to use.

Names not listed are considered internal.

Convention: prefix internal names with an underscore.

---

# 18. 🏷️ NAMESPACES

A namespace is a container for names.

Python has several:

| Namespace | Example |
|---|---|
| Built-in | `len`, `print` |
| Global (module) | Module-level variables |
| Local | Variables inside a function |
| Package | `app.models` |

Namespaces prevent collisions.

Two modules can both define `process`
without conflict if accessed through their modules.

---

# 19. 📚 THE STANDARD LIBRARY TOUR

Python ships with a large standard library.

## Categories

| Category | Examples |
|---|---|
| Mathematics | `math`, `statistics`, `random` |
| Dates | `datetime`, `zoneinfo` |
| Files | `pathlib`, `os`, `shutil` |
| Data formats | `json`, `csv`, `sqlite3` |
| Collections | `collections`, `heapq` |
| Iteration | `itertools`, `functools` |
| Text | `re`, `string`, `textwrap` |
| Networking | `http`, `urllib`, `socket` |
| Concurrency | `threading`, `asyncio`, `multiprocessing` |
| Testing | `unittest`, `doctest` |
| Logging | `logging` |
| Debugging | `pdb`, `traceback` |

Knowing the standard library reduces
unnecessary dependencies.

---

# 20. 🧰 USEFUL STANDARD LIBRARY MODULES

## `pathlib`

```python
from pathlib import Path

path = Path("data") / "students.csv"

print(path.exists())
```

## `collections`

```python
from collections import Counter

counts = Counter(["python", "ai", "python"])

print(counts)
```

## `itertools`

```python
from itertools import combinations

print(list(combinations([1, 2, 3], 2)))
```

## `statistics`

```python
import statistics

print(statistics.mean([10, 20, 30]))
```

These modules save time and reduce bugs.

---

# 21. 🌍 THIRD-PARTY PACKAGES

Third-party packages extend Python.

Examples:

- `requests` for HTTP.
- `numpy` for numerical computing.
- `pandas` for data analysis.
- `fastapi` for web APIs.
- `pytest` for testing.

## Installing

```bash
pip install requests
```

## Rule

Prefer the standard library first.

Add third-party packages when they provide
clear value and are well maintained.

---

# 22. 🧪 WHY VIRTUAL ENVIRONMENTS MATTER

Different projects need different package versions.

Without isolation, projects conflict.

A virtual environment is an isolated Python
environment for a single project.

## Benefits

- Independent dependencies.
- Reproducible setups.
- No global pollution.
- Safe experimentation.

Always use a virtual environment per project.

---

# 23. 🛠️ CREATING A VIRTUAL ENVIRONMENT

```bash
python -m venv .venv
```

This creates a `.venv` folder containing
an isolated Python interpreter.

## Directory Contents

```text
.venv/
├── Scripts/        (Windows)
├── bin/            (Linux / macOS)
├── Lib/
└── pyvenv.cfg
```

Never commit `.venv` to Git.

---

# 24. ▶️ ACTIVATING A VIRTUAL ENVIRONMENT

## Windows (PowerShell)

```powershell
.\.venv\Scripts\Activate.ps1
```

## Linux / macOS

```bash
source .venv/bin/activate
```

## Verifying

```bash
python -c "import sys; print(sys.prefix)"
```

When active, `sys.prefix` points to the environment.

Deactivate with:

```bash
deactivate
```

---

# 25. 📋 `requirements.txt`

`requirements.txt` lists project dependencies.

```text
requests==2.32.3
numpy==2.1.0
pytest==8.3.0
```

## Installing

```bash
pip install -r requirements.txt
```

## Freezing

```bash
pip freeze > requirements.txt
```

Pinning versions makes installs reproducible.

---

# 26. ⚙️ `pyproject.toml`

`pyproject.toml` is the modern project definition.

```toml
[project]
name = "student-service"
version = "0.1.0"
description = "A modular student management service"
requires-python = ">=3.10"
dependencies = [
    "requests>=2.32",
]

[project.optional-dependencies]
dev = [
    "pytest",
    "black",
    "flake8",
    "mypy",
]

[project.scripts]
student-service = "app.main:main"
```

## Why It Matters

- Defines project metadata.
- Declares dependencies.
- Configures tools.
- Supports packaging.

It is becoming the standard configuration file.

---

# 27. 📥 INSTALLING AND FREEZING DEPENDENCIES

## Typical Workflow

```bash
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install requests
pip freeze > requirements.txt
```

## Best Practices

- Install into the virtual environment.
- Record versions.
- Separate development dependencies.
- Rebuild environments from files, not memory.

---

# 28. 🗂️ PROJECT LAYOUT

A clear layout helps everyone.

```text
project/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── models.py
│   ├── services.py
│   ├── repositories.py
│   ├── config.py
│   └── exceptions.py
├── tests/
│   ├── __init__.py
│   └── test_services.py
├── data/
├── .gitignore
├── requirements.txt
├── pyproject.toml
└── README.md
```

## Principles

- Application code in one place.
- Tests separate.
- Configuration explicit.
- Data not mixed with code.
- Documentation at the root.

---

# 29. 🏗️ `src` LAYOUT VS FLAT LAYOUT

## Flat Layout

```text
project/
├── app/
└── tests/
```

Simple and common.

## `src` Layout

```text
project/
├── src/
│   └── app/
└── tests/
```

## Trade-Offs

| Layout | Advantage |
|---|---|
| Flat | Simpler imports for beginners |
| `src` | Prevents accidental imports of local code |

For larger or packaged projects, `src`
enforces that code is imported as installed.

---

# 30. ✂️ SEPARATING CONCERNS ACROSS MODULES

Each module should have a clear job.

| Module | Responsibility |
|---|---|
| `models.py` | Data structures |
| `repositories.py` | Data access |
| `services.py` | Business logic |
| `config.py` | Settings |
| `exceptions.py` | Custom errors |
| `main.py` | Entry point |

## Benefits

- Easy navigation.
- Clear ownership.
- Independent testing.
- Fewer merge conflicts.

Organisation mirrors design.

---

# 31. ⚙️ CONFIGURATION MANAGEMENT

Configuration should not be hard-coded.

```python
# app/config.py
from dataclasses import dataclass
import os


@dataclass(frozen=True)
class Settings:
    app_name: str = "Student Service"
    mode: str = os.environ.get("APP_MODE", "development")
    database_url: str = os.environ.get("DATABASE_URL", "sqlite:///app.db")
```

## Benefits

- Same code runs in different environments.
- Secrets stay outside source code.
- Changes do not require code edits.

Configuration is an input, not a constant.

---

# 32. 🌱 ENVIRONMENT VARIABLES

Environment variables configure behaviour
without changing code.

```python
import os

mode = os.environ.get("APP_MODE", "development")

print("Running in", mode)
```

## Common Variables

| Variable | Purpose |
|---|---|
| `APP_MODE` | development / production |
| `DATABASE_URL` | Database location |
| `LOG_LEVEL` | Logging verbosity |
| `API_KEY` | Secret credentials |

Never hard-code secrets in source files.

---

# 33. 📄 `.env` FILES

A `.env` file stores local configuration.

```text
APP_MODE=development
DATABASE_URL=sqlite:///app.db
API_KEY=replace_me
```

## Loading (with a library)

```python
from dotenv import load_dotenv

load_dotenv()
```

## Rules

- Never commit `.env`.
- Add `.env` to `.gitignore`.
- Provide a `.env.example` with placeholders.
- Use real secret stores in production.

---

# 34. 🔐 SECRETS MANAGEMENT

Secrets include:

- API keys.
- Database passwords.
- Access tokens.
- Private certificates.

## Principles

- Keep secrets out of Git.
- Use environment variables or secret managers.
- Rotate leaked secrets immediately.
- Limit access to secrets.

A single committed secret can compromise
an entire system.

---

# 35. 📝 A LOGGING CONFIGURATION MODULE

Centralise logging configuration.

```python
# app/logging_config.py
import logging.config

LOGGING_CONFIG = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "simple": {
            "format": "%(levelname)s %(name)s: %(message)s",
        },
    },
    "handlers": {
        "console": {
            "class": "logging.StreamHandler",
            "formatter": "simple",
            "level": "INFO",
        },
    },
    "root": {
        "handlers": ["console"],
        "level": "INFO",
    },
}


def configure_logging() -> None:
    logging.config.dictConfig(LOGGING_CONFIG)
```

## Benefits

- One source of truth.
- Easy to change levels.
- Consistent output.
- Production-ready structure.

---

# 36. 🚪 THE APPLICATION ENTRY POINT

A single entry point starts the application.

```python
# app/main.py
from app.logging_config import configure_logging
from app.services import StudentService


def main() -> None:
    configure_logging()

    service = StudentService()
    service.register("Ahmed", "AI")

    print("Application started.")


if __name__ == "__main__":
    main()
```

## Why One Entry Point

- Clear starting location.
- Easy to test.
- Easy to document.
- Easy to package.

---

# 37. ▶️ `__main__.py` AND `python -m`

A package can be executed as a module
if it contains `__main__.py`.

```text
app/
├── __init__.py
├── main.py
└── __main__.py
```

```python
# app/__main__.py
from app.main import main

main()
```

Run with:

```bash
python -m app
```

This is a professional way to run packages
without referencing file paths.

---

# 38. 🔄 CIRCULAR IMPORTS

A circular import happens when two modules
import each other.

```text
module_a  imports  module_b
module_b  imports  module_a
```

## Symptoms

- `ImportError`.
- Partially initialised modules.
- `AttributeError` on import.

## Example

```python
# a.py
from b import B

class A:
    pass

# b.py
from a import A

class B:
    pass
```

Circular imports signal a design problem.

---

# 39. 🛠️ AVOIDING CIRCULAR DEPENDENCIES

## Strategies

1. Move shared code to a third module.
2. Import inside functions instead of at module level.
3. Depend on abstractions, not concrete classes.
4. Use type checking imports.

## Example — Local Import

```python
def build():
    from app.services import StudentService
    return StudentService()
```

## Example — Type-Only Import

```python
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.models import Student
```

Fix the design, not just the symptom.

---

# 40. 📥 MODULE-LEVEL VS FUNCTION-LEVEL IMPORTS

## Module-Level

```python
import json
```

- Imports once.
- Fast repeated use.
- Standard practice.

## Function-Level

```python
def load(path):
    import json
    ...
```

- Imports when needed.
- Can break cycles.
- Slightly slower on repeated calls.

Use module-level imports by default.
Use function-level imports deliberately.

---

# 41. 🦥 LAZY IMPORTS

Lazy imports defer loading until required.

```python
def get_heavy_client():
    import heavy_library
    return heavy_library.Client()
```

## When to Use

- Optional dependencies.
- Slow imports.
- Breaking cycles.
- Command-specific paths.

Lazy imports improve startup time
at the cost of complexity.

---

# 42. 📦 PACKAGING AND DISTRIBUTION

A package can be built and distributed.

## Build

```bash
python -m build
```

## Output

```text
dist/
├── student_service-0.1.0-py3-none-any.whl
└── student_service-0.1.0.tar.gz
```

## Publish (when appropriate)

```bash
python -m twine upload dist/*
```

Packaging lets others install your project
with `pip install`.

---

# 43. 🔢 VERSIONING

Versions communicate compatibility.

## Semantic Versioning

```text
MAJOR.MINOR.PATCH
```

| Part | Meaning |
|---|---|
| MAJOR | Breaking changes |
| MINOR | New features, backwards compatible |
| PATCH | Bug fixes |

## Example

```text
1.4.2
```

## Practice

- Start at `0.1.0` during development.
- Increment deliberately.
- Record versions in `pyproject.toml`.
- Tag releases in Git.

---

# 44. 📖 README AND PROJECT DOCUMENTATION

A README explains the project.

## Essential Sections

1. Project name and purpose.
2. Features.
3. Installation.
4. Usage.
5. Project structure.
6. Testing.
7. Configuration.
8. License.

## Example Skeleton

```markdown
# Student Service

A modular student management service.

## Installation

pip install -r requirements.txt

## Usage

python -m app
```

Documentation is part of the product.

---

# 45. 🧾 GIT AND `.gitignore`

Version control protects the project.

## `.gitignore` Example

```text
.venv/
__pycache__/
*.pyc
.env
data/*.db
dist/
build/
.pytest_cache/
.mypy_cache/
```

## Rules

- Never commit environments.
- Never commit secrets.
- Never commit generated files.
- Commit source, tests and documentation.

---

# 46. ⚙️ TASK AUTOMATION

Automate repeated commands.

## Common Tasks

| Task | Command |
|---|---|
| Install | `pip install -r requirements.txt` |
| Test | `python -m unittest` |
| Format | `black .` |
| Lint | `flake8 .` |
| Type check | `mypy app` |
| Run | `python -m app` |

## Tools

- `Makefile`.
- `tasks.py` (Invoke).
- `npm`-style scripts in `pyproject.toml`.
- Shell scripts.

Automation reduces human error.

---

# 47. 🧹 LINTING AND FORMATTING TOOLS

## Formatters

- `black` — opinionated formatting.
- `isort` — import ordering.

## Linters

- `flake8` — style and error checks.
- `ruff` — fast combined linter.
- `pylint` — detailed analysis.

## Type Checkers

- `mypy`.
- `pyright`.

## Example

```bash
black .
isort .
flake8 .
mypy app
```

Consistent style makes reviews faster.

---

# 48. 🔁 CONTINUOUS INTEGRATION

CI runs checks automatically.

## Typical Pipeline

1. Install dependencies.
2. Run formatter check.
3. Run linter.
4. Run type checker.
5. Run tests.
6. Report results.

## GitHub Actions Example

```yaml
name: Python CI

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - run: pip install -r requirements.txt
      - run: python -m unittest
```

CI protects the main branch from broken code.

---

# 49. 🏗️ PRACTICAL PROJECT — MODULAR STUDENT SYSTEM

## Goal

Build a student management system
split into clear modules.

## Structure

```text
student_system/
├── app/
│   ├── __init__.py
│   ├── models.py
│   ├── repositories.py
│   ├── services.py
│   ├── config.py
│   ├── logging_config.py
│   ├── exceptions.py
│   └── main.py
├── tests/
│   └── test_services.py
├── .gitignore
├── requirements.txt
├── pyproject.toml
└── README.md
```

## Requirements

- Student dataclass in `models.py`.
- In-memory repository in `repositories.py`.
- Business logic in `services.py`.
- Settings in `config.py`.
- Custom errors in `exceptions.py`.
- Entry point in `main.py`.
- Tests for the service.

## Acceptance Criteria

- Each module has one responsibility.
- Imports are absolute and clear.
- The app runs with `python -m app`.
- Tests pass.
- No secrets committed.

---

# 50. 🏋️ EXERCISES

## Exercise 1 — Split a Script

Take a long script and split it into
three modules.

## Exercise 2 — Package It

Convert a folder of modules into a package
with `__init__.py`.

## Exercise 3 — Public API

Re-export two key classes from `__init__.py`.

## Exercise 4 — Main Guard

Add `if __name__ == "__main__"` to a script.

## Exercise 5 — Virtual Environment

Create a `.venv` and install one package.

## Exercise 6 — Requirements

Freeze dependencies into `requirements.txt`.

## Exercise 7 — Configuration

Move a hard-coded value into an environment variable.

## Exercise 8 — Logging

Create a `logging_config.py` module.

## Exercise 9 — `python -m`

Add `__main__.py` and run the package.

## Exercise 10 — Circular Import

Find and fix a circular import.

---

# 51. 📊 ASSESSMENT

Answer the following.

1. What is a module?
2. What is a package?
3. What does `__init__.py` do?
4. What is the difference between absolute and relative imports?
5. What does `sys.path` control?
6. What is `__name__` when a file runs directly?
7. Why use a main guard?
8. What does `__all__` control?
9. Why are virtual environments necessary?
10. What is `requirements.txt` used for?
11. What is `pyproject.toml`?
12. What is a circular import?
13. How can circular imports be avoided?
14. Why should secrets not be committed?
15. How does CI protect a project?

## Self-Assessment

| Skill | Rating (1–10) |
|---|---|
| Modules | |
| Packages | |
| Imports | |
| Virtual environments | |
| Dependency management | |
| Project layout | |
| Configuration | |
| Packaging | |
| CI | |

---

# 52. 📝 REVISION NOTES

## Key Ideas

- One file, one clear purpose.
- Packages group related modules.
- Prefer explicit imports.
- Use the main guard.
- Keep a clean public API.
- Isolate dependencies.
- Configure, do not hard-code.
- Never commit secrets or environments.
- Automate quality checks.

## Quick Reference

```text
module            → a .py file
package           → a folder of modules
__init__.py       → package marker and API
__name__          → module name
"__main__"        → direct execution
sys.path          → import search paths
.venv             → isolated environment
requirements.txt  → pinned dependencies
pyproject.toml    → project definition
__main__.py       → python -m entry point
```

---

# 53. 🤖 CONNECTION TO AI ENGINEERING

AI projects are composition of many modules.

| Module | Responsibility |
|---|---|
| `config.py` | Model names, keys, paths |
| `data.py` | Loading and cleaning data |
| `models.py` | Model definitions |
| `training.py` | Training loops |
| `evaluation.py` | Metrics and reports |
| `retrieval.py` | RAG retrieval |
| `agents.py` | Agent orchestration |
| `api.py` | Serving predictions |
| `logging_config.py` | Observability |

## Why It Matters

- Experiments are reproducible.
- Components are testable.
- Dependencies are isolated.
- Configuration is external.
- Deployments are predictable.

A well-structured AI project can move
from notebook to production without a rewrite.

---

# 54. ✅ COMPLETION CHECKLIST

- [ ] I can explain modules and packages.
- [ ] I can import modules in different styles.
- [ ] I understand absolute and relative imports.
- [ ] I understand `sys.path`.
- [ ] I use the main guard.
- [ ] I can create a package with `__init__.py`.
- [ ] I can build subpackages.
- [ ] I can expose a public API.
- [ ] I use `__all__`.
- [ ] I know useful standard library modules.
- [ ] I install third-party packages.
- [ ] I create and activate virtual environments.
- [ ] I manage dependencies with `requirements.txt`.
- [ ] I understand `pyproject.toml`.
- [ ] I can structure a project professionally.
- [ ] I can configure logging and settings.
- [ ] I can avoid circular imports.
- [ ] I can add `__main__.py`.
- [ ] I understand packaging and versioning.
- [ ] I automate quality checks.

---

<div align="center">

# SPLIT. ORGANISE. IMPORT. ENVIRONMENT. SCALE.

### Day 20 — Modules, Packages and Project Organisation

*Organised code is not a luxury.
It is how software survives its second month.*

</div>
