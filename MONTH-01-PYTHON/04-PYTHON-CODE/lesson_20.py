"""
============================================================
DAY 20 — MODULES, PACKAGES AND PROJECT ORGANISATION
14-MONTH AI SYSTEMS ENGINEERING PROGRAMME

Topics:
1. Modules
2. Import Styles
3. Module Search Path
4. __name__ and the Main Guard
5. Standard Library
6. Packages and __init__.py
7. Subpackages
8. Public API and __all__
9. Circular Imports
10. Virtual Environments
11. requirements.txt
12. pyproject.toml
13. Project Layout
14. Configuration and Environment Variables
15. Logging Configuration
16. Application Entry Point

Author: Abdulsamad Mohamed Hussein
============================================================
"""

import logging
import logging.config
import os
import shutil
import sys
import tempfile
from pathlib import Path
from typing import List


# ==========================================================
# SECTION 1: WHAT IS A MODULE
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 1: WHAT IS A MODULE")
print("=" * 65)

import json
import math

print("Module name:", json.__name__)
print("Module file:", json.__file__)
print("sqrt(16):", math.sqrt(16))


# ==========================================================
# SECTION 2: IMPORT STYLES
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 2: IMPORT STYLES")
print("=" * 65)

import math as m

from math import sqrt

from math import sqrt as square_root

print("Aliased module:", m.sqrt(25))
print("From-import:", sqrt(36))
print("Aliased name:", square_root(49))


# ==========================================================
# SECTION 3: MODULE SEARCH PATH
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 3: MODULE SEARCH PATH")
print("=" * 65)

print("First search locations:")

for location in sys.path[:5]:
    print("-", location or "(empty string: current directory)")


# ==========================================================
# SECTION 4: __NAME__ AND THE MAIN GUARD
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 4: __NAME__ AND THE MAIN GUARD")
print("=" * 65)

print("This file is running as:", __name__)


def describe_main_guard() -> str:
    if __name__ == "__main__":
        return "Executed directly: the main guard would run."

    return "Imported: the main guard would be skipped."


print(describe_main_guard())


# ==========================================================
# SECTION 5: STANDARD LIBRARY TOUR
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 5: STANDARD LIBRARY TOUR")
print("=" * 65)

from collections import Counter
from datetime import datetime
from itertools import combinations
from statistics import mean


print("Now:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
print("Counter:", Counter(["python", "ai", "python"]))
print("Combinations:", list(combinations([1, 2, 3], 2)))
print("Mean:", mean([10, 20, 30]))

data_path = Path("data") / "students.csv"

print("Path object:", data_path)
print("Suffix:", data_path.suffix)


# ==========================================================
# SECTION 6: BUILDING AND IMPORTING A PACKAGE
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 6: BUILDING AND IMPORTING A PACKAGE")
print("=" * 65)

temp_root = Path(tempfile.mkdtemp(prefix="day20_"))
package_dir = temp_root / "day20_pkg"
utils_dir = package_dir / "utils"

utils_dir.mkdir(parents=True)

(package_dir / "__init__.py").write_text(
    '"""Day 20 demonstration package."""\n\n'
    'from .models import Student\n'
    'from .services import StudentService\n\n'
    '__all__ = ["Student", "StudentService"]\n',
    encoding="utf-8",
)

(package_dir / "models.py").write_text(
    '"""Data models for the demonstration package."""\n\n'
    'from dataclasses import dataclass\n\n\n'
    '@dataclass\n'
    'class Student:\n'
    '    student_id: int\n'
    '    name: str\n'
    '    course: str\n\n'
    '    def describe(self) -> str:\n'
    '        return f"{self.student_id}: {self.name} ({self.course})"\n',
    encoding="utf-8",
)

(package_dir / "services.py").write_text(
    '"""Business logic for the demonstration package."""\n\n'
    'from typing import List\n\n'
    'from .models import Student\n\n\n'
    'class StudentService:\n'
    '    def __init__(self) -> None:\n'
    '        self._students: List[Student] = []\n\n'
    '    def register(self, name: str, course: str) -> Student:\n'
    '        student = Student(len(self._students) + 1, name, course)\n'
    '        self._students.append(student)\n'
    '        return student\n\n'
    '    def list_all(self) -> List[Student]:\n'
    '        return list(self._students)\n',
    encoding="utf-8",
)

(utils_dir / "__init__.py").write_text(
    '"""Utility subpackage."""\n',
    encoding="utf-8",
)

(utils_dir / "helpers.py").write_text(
    '"""Helper functions."""\n\n\n'
    'def slugify(text: str) -> str:\n'
    '    return "-".join(text.lower().split())\n',
    encoding="utf-8",
)

print("Temporary package created at:", package_dir)

sys.path.insert(0, str(temp_root))

import day20_pkg
from day20_pkg.models import Student as PackageStudent
from day20_pkg.services import StudentService as PackageStudentService

print("Package name:", day20_pkg.__name__)
print("Package file:", day20_pkg.__file__)

package_service = PackageStudentService()
package_service.register("Ahmed", "Artificial Intelligence")
package_service.register("Fatima", "Data Engineering")

for package_student in package_service.list_all():
    print(package_student.describe())


# ==========================================================
# SECTION 7: SUBPACKAGES
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 7: SUBPACKAGES")
print("=" * 65)

from day20_pkg.utils.helpers import slugify

print("Subpackage import works:", slugify("AI Systems Engineering"))


# ==========================================================
# SECTION 8: PUBLIC API AND __ALL__
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 8: PUBLIC API AND __ALL__")
print("=" * 65)

print("Package exports:", day20_pkg.__all__)

from day20_pkg import Student as ExportedStudent

exported = ExportedStudent(99, "Samad", "AI Engineering")

print("Imported from package root:", exported.describe())


# ==========================================================
# SECTION 9: CIRCULAR IMPORTS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 9: CIRCULAR IMPORTS")
print("=" * 65)

print("Circular imports occur when two modules import each other.")
print("A local (function-level) import can break the cycle safely.")


def build_package_service() -> PackageStudentService:
    # A local import is one strategy to avoid a circular dependency.
    from day20_pkg.services import StudentService as LocalService

    return LocalService()


print("Built with a local import:", build_package_service().__class__.__name__)

# Clean up the temporary package.
for module_name in list(sys.modules):
    if module_name == "day20_pkg" or module_name.startswith("day20_pkg."):
        del sys.modules[module_name]

if str(temp_root) in sys.path:
    sys.path.remove(str(temp_root))

shutil.rmtree(temp_root, ignore_errors=True)

print("Temporary package cleaned up.")


# ==========================================================
# SECTION 10: VIRTUAL ENVIRONMENTS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 10: VIRTUAL ENVIRONMENTS")
print("=" * 65)

base_prefix = getattr(sys, "base_prefix", sys.prefix)
in_virtual_environment = sys.prefix != base_prefix

print("sys.prefix:", sys.prefix)
print("sys.base_prefix:", base_prefix)
print("Virtual environment active:", in_virtual_environment)
print("Create one with: python -m venv .venv")


# ==========================================================
# SECTION 11: REQUIREMENTS.TXT
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 11: REQUIREMENTS.TXT")
print("=" * 65)

requirements_example = """requests==2.32.3
numpy==2.1.0
pytest==8.3.0"""

print(requirements_example)
print("\nInstall with: pip install -r requirements.txt")
print("Freeze with:  pip freeze > requirements.txt")


# ==========================================================
# SECTION 12: PYPROJECT.TOML
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 12: PYPROJECT.TOML")
print("=" * 65)

pyproject_example = """[project]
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
"""

print(pyproject_example)


# ==========================================================
# SECTION 13: PROJECT LAYOUT
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 13: PROJECT LAYOUT")
print("=" * 65)

layout = """project/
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
└── README.md"""

print(layout)


# ==========================================================
# SECTION 14: CONFIGURATION AND ENVIRONMENT VARIABLES
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 14: CONFIGURATION AND ENVIRONMENT VARIABLES")
print("=" * 65)

from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    app_name: str = "Student Service"
    mode: str = os.environ.get("APP_MODE", "development")
    database_url: str = os.environ.get("DATABASE_URL", "sqlite:///app.db")


settings = Settings()

print("App name:", settings.app_name)
print("Mode:", settings.mode)
print("Database:", settings.database_url)


# ==========================================================
# SECTION 15: LOGGING CONFIGURATION MODULE
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 15: LOGGING CONFIGURATION")
print("=" * 65)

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

logging.config.dictConfig(LOGGING_CONFIG)

config_logger = logging.getLogger("day20.config")

config_logger.info("Logging configured from a dictionary.")
config_logger.info("Application mode is %s.", settings.mode)


# ==========================================================
# SECTION 16: APPLICATION ENTRY POINT
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 16: APPLICATION ENTRY POINT")
print("=" * 65)


def main() -> None:
    config_logger.info("Application starting.")
    print("Running main() for", settings.app_name)
    config_logger.info("Application finished.")


main()

print("Tip: run a package with 'python -m app' using __main__.py.")


# ==========================================================
# SECTION 17: KNOWLEDGE CHECK
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 17: KNOWLEDGE CHECK")
print("=" * 65)


questions = [
    (
        "What is a module?",
        "A Python file containing reusable code."
    ),
    (
        "What is a package?",
        "A directory of modules, usually with __init__.py."
    ),
    (
        "What does __init__.py do?",
        "Marks a package and can expose a public API."
    ),
    (
        "What is the difference between absolute and relative imports?",
        "Absolute starts from the project root; relative starts from the current package."
    ),
    (
        "What does sys.path control?",
        "The locations Python searches when importing."
    ),
    (
        "What is __name__ when a file runs directly?",
        'It is the string "__main__".'
    ),
    (
        "Why use a main guard?",
        "To separate reusable code from executable code."
    ),
    (
        "What does __all__ control?",
        "The names exported by a module or package."
    ),
    (
        "Why are virtual environments necessary?",
        "They isolate project dependencies."
    ),
    (
        "What is requirements.txt used for?",
        "Recording pinned project dependencies."
    ),
    (
        "What is a circular import?",
        "Two modules importing each other, often causing errors."
    ),
    (
        "How can circular imports be avoided?",
        "Move shared code, use local imports, or depend on abstractions."
    ),
]

for number, (question, answer) in enumerate(questions, 1):
    print(f"\n{number}. {question}")
    print("Answer:", answer)


# ==========================================================
# SECTION 18: FINAL SUMMARY
# ==========================================================

print("\n" + "=" * 65)

print("DAY 20 — MODULES AND PACKAGES LESSON COMPLETED")

print("=" * 65)

print("""
Today we studied:

1. Modules
2. Import Styles
3. Aliases
4. From-Imports
5. Absolute and Relative Imports
6. sys.path
7. __name__ and the Main Guard
8. Module Docstrings
9. Packages and __init__.py
10. Subpackages
11. Public API and __all__
12. Namespaces
13. Standard Library
14. Third-Party Packages
15. Virtual Environments
16. requirements.txt
17. pyproject.toml
18. Project Layout
19. Configuration and Environment Variables
20. Logging Configuration
21. Application Entry Point
22. Circular Imports
23. Packaging and Versioning
24. CI and Quality Tools

NEXT:
DAY 21 — PYTHON PROJECT DEVELOPMENT
AND ENGINEERING PRACTICE.
""")

print("=" * 65)
