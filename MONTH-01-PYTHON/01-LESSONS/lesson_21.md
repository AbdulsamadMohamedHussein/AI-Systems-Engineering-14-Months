<div align="center">

<img src="https://img.shields.io/badge/AI_SYSTEMS_ENGINEERING-DAY_21-2563EB?style=for-the-badge&logo=python&logoColor=white" />

# 🚀 DAY 21 — PYTHON PROJECT DEVELOPMENT

### REQUIREMENTS · ARCHITECTURE · IMPLEMENTATION · TESTING · DELIVERY

<img src="https://img.shields.io/badge/PYTHON-PROJECT_BUILD-3776AB?style=for-the-badge&logo=python&logoColor=white" />
<img src="https://img.shields.io/badge/SOFTWARE_ENGINEERING-PRACTICE-8B5CF6?style=for-the-badge" />
<img src="https://img.shields.io/badge/MONTH_01-DAY_21-16A34A?style=for-the-badge" />

<br>

**PLAN · DESIGN · BUILD · TEST · DOCUMENT · DELIVER**

*Turning 20 days of Python knowledge
into one complete engineering project.*

</div>

---

# 📚 TABLE OF CONTENTS

1. Learning Objectives
2. What Project Development Means
3. The Engineering Lifecycle
4. From Requirements to Features
5. Choosing a Project
6. Student Management System Overview
7. Functional Requirements
8. Non-Functional Requirements
9. Architecture Overview
10. Layered Design
11. Project Folder Structure
12. Setting Up the Environment
13. Initialising Git
14. Creating the Skeleton
15. Writing Requirements Files
16. Domain Models
17. Validation Rules
18. Custom Exceptions
19. The Repository Layer
20. In-Memory and Database Repositories
21. The Service Layer
22. Separation of Concerns
23. The Configuration Module
24. The Logging Module
25. The Presentation Layer
26. The Application Entry Point
27. Running the Application
28. Handling User Input
29. Defensive Input Validation
30. Error Handling in the Project
31. Testing Strategy
32. Unit Tests for Models
33. Unit Tests for Services
34. Unit Tests for Validation
35. Running the Test Suite
36. Measuring Coverage
37. Refactoring Safely
38. Code Quality Checks
39. Writing the README
40. Commit Discipline
41. Branching and Pull Requests
42. Versioning the Project
43. Packaging for Reuse
44. Continuous Integration
45. Common Engineering Mistakes
46. Debugging the Project
47. Performance Considerations
48. Security Considerations
49. Extending the Project
50. Practical Deliverables
51. Exercises
52. Assessment
53. Revision Notes
54. Connection to AI Engineering
55. Completion Checklist

---

# 01. 🎯 LEARNING OBJECTIVES

Welcome to Day 21.

For twenty days we learned individual skills.

Today we bring them together.

We are going to build a complete Python project
from requirements to delivery.

This is the moment where separate lessons
become one engineering practice.

## Learning Outcomes

By the end of this lesson, we should be able to:

- Translate requirements into features.
- Design a layered architecture.
- Create a professional project structure.
- Build domain models and validation.
- Write a repository layer.
- Write a service layer.
- Add configuration and logging.
- Build a presentation layer.
- Write and run tests.
- Refactor safely.
- Document a project.
- Follow a professional Git workflow.
- Version and package a project.
- Set up continuous integration.
- Deliver a working application.

## Engineering Objectives

The objective is not to build a large system.

The objective is to build a **complete** one.

Complete means:

- It runs.
- It is structured.
- It is tested.
- It is documented.
- It can be extended.
- It can be understood by another engineer.

---

# 02. 🧠 WHAT PROJECT DEVELOPMENT MEANS

Writing code is only part of engineering.

Project development includes:

1. Understanding the problem.
2. Defining requirements.
3. Designing a solution.
4. Implementing it.
5. Testing it.
6. Documenting it.
7. Delivering it.
8. Maintaining it.

## The Difference

| Script Writer | Engineer |
|---|---|
| Starts coding immediately | Plans first |
| One file | Layered structure |
| No tests | Automated tests |
| No documentation | Clear README |
| Works once | Works reliably |
| Hard to change | Easy to extend |

The goal of this programme is engineering,
not only coding.

---

# 03. 🔄 THE ENGINEERING LIFECYCLE

A professional project follows a lifecycle.

```text
Requirements → Design → Implementation
      ↑                         ↓
   Maintenance ← Testing ← Documentation
```

## Phases

| Phase | Key Question |
|---|---|
| Requirements | What must the system do? |
| Design | How will it be structured? |
| Implementation | How do we build it? |
| Testing | How do we prove it works? |
| Documentation | How do others use it? |
| Maintenance | How do we change it safely? |

Skipping phases creates technical debt.

---

# 04. 📋 FROM REQUIREMENTS TO FEATURES

Requirements describe behaviour.

Features are the implementation of requirements.

## Example

Requirement:

"The system must allow registering students."

Feature:

A service method `register(name, course)` that validates input
and stores the student.

## Good Requirements Are

- Specific.
- Testable.
- Unambiguous.
- Prioritised.

A requirement that cannot be tested
is not yet a requirement.

---

# 05. 🎯 CHOOSING A PROJECT

A good learning project is:

- Small enough to finish.
- Large enough to require architecture.
- Based on real use.
- Testable.
- Extendable.

## Suggested Projects

| Project | Main Skills |
|---|---|
| Student Management System | OOP, CRUD, validation |
| Personal Finance Tracker | Files, CSV, calculations |
| Task Manager | OOP, persistence |
| Inventory System | CRUD, reporting |
| Contact Book | CSV/JSON, search |

In this lesson we build the
**Student Management System**.

---

# 06. 🏫 STUDENT MANAGEMENT SYSTEM OVERVIEW

## Purpose

Manage student records in a small institution.

## Core Entities

- Student.

## Core Actions

- Register a student.
- List students.
- Find a student.
- Update a student.
- Delete a student.

## Why This Project

It exercises:

- Data modelling.
- Validation.
- Persistence.
- Business rules.
- Testing.
- Architecture.

It is small but complete.

---

# 07. ✅ FUNCTIONAL REQUIREMENTS

The system must:

1. Register a student with a name and course.
2. Assign a unique student ID.
3. Reject empty names.
4. Reject empty courses.
5. List all students.
6. Find a student by ID.
7. Update a student's name or course.
8. Delete a student.
9. Report missing students clearly.
10. Log important events.

Each requirement becomes at least one test.

---

# 08. ⚙️ NON-FUNCTIONAL REQUIREMENTS

Functional requirements describe what.

Non-functional requirements describe how well.

## Examples

| Requirement | Target |
|---|---|
| Readability | Clear modules and names |
| Testability | Unit tests for all services |
| Reliability | Graceful error handling |
| Maintainability | Layered architecture |
| Performance | List operations under 100 ms |
| Security | No secrets in source |
| Portability | Runs on Windows and Linux |

Non-functional requirements shape design.

---

# 09. 🏛️ ARCHITECTURE OVERVIEW

```text
┌──────────────────────────────┐
│        Presentation          │  CLI / API / UI
├──────────────────────────────┤
│         Application          │  Services
├──────────────────────────────┤
│           Domain             │  Models, rules
├──────────────────────────────┤
│        Infrastructure        │  Repositories, storage
└──────────────────────────────┘
```

## Responsibilities

| Layer | Responsibility |
|---|---|
| Presentation | Input and output |
| Application | Use cases and coordination |
| Domain | Entities and business rules |
| Infrastructure | Storage and external systems |

Dependencies point inward.

---

# 10. 🧱 LAYERED DESIGN

Each layer depends only on the layer beneath it.

## Rules

- Presentation does not contain business rules.
- Services do not print directly.
- Repositories do not validate business rules.
- Models do not know where they are stored.

## Benefits

- Independent testing.
- Replaceable storage.
- Clear responsibilities.
- Predictable changes.

Layering is the backbone of maintainable projects.

---

# 11. 📁 PROJECT FOLDER STRUCTURE

```text
student_system/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── models.py
│   ├── exceptions.py
│   ├── repositories.py
│   ├── services.py
│   ├── config.py
│   └── logging_config.py
├── tests/
│   ├── __init__.py
│   ├── test_models.py
│   └── test_services.py
├── .gitignore
├── requirements.txt
├── pyproject.toml
└── README.md
```

## Principles

- Code and tests separate.
- One module, one responsibility.
- Configuration explicit.
- Documentation at the root.

---

# 12. 🛠️ SETTING UP THE ENVIRONMENT

```bash
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## `.gitignore`

```text
.venv/
__pycache__/
*.pyc
.env
*.db
.pytest_cache/
.mypy_cache/
```

Never commit the environment or secrets.

---

# 13. 🧾 INITIALISING GIT

```bash
git init
git add .
git commit -m "Initial project skeleton"
```

## Why Start With Git

- History from day one.
- Safe experimentation.
- Reviewable changes.
- Professional habit.

A project without version control
is a project without memory.

---

# 14. 🧱 CREATING THE SKELETON

Create the folders and empty modules first.

```bash
mkdir app tests
```

Create `__init__.py` files to mark packages.

```python
# app/__init__.py
"""Student management application package."""
```

Then fill modules incrementally,
committing after each meaningful step.

---

# 15. 📋 WRITING REQUIREMENTS FILES

## `requirements.txt`

```text
# Runtime dependencies
```

For this project the standard library is enough.

## `pyproject.toml`

```toml
[project]
name = "student-system"
version = "0.1.0"
description = "Student management system"
requires-python = ">=3.10"

[project.optional-dependencies]
dev = [
    "pytest",
    "black",
    "flake8",
    "mypy",
]
```

Document what the project needs.

---

# 16. 🧩 DOMAIN MODELS

The model represents the core entity.

```python
from dataclasses import dataclass

@dataclass
class Student:
    student_id: int
    name: str
    course: str
```

## Why a Dataclass

- Less boilerplate.
- Clear structure.
- Automatic equality and representation.
- Easy to test.

Models should describe data,
not how it is stored.

---

# 17. 🛡️ VALIDATION RULES

Business rules belong in the domain or service.

```python
from dataclasses import dataclass

@dataclass
class Student:
    student_id: int
    name: str
    course: str

    def __post_init__(self) -> None:
        if self.student_id <= 0:
            raise ValidationError("Student ID must be positive.")

        if not self.name.strip():
            raise ValidationError("Student name is required.")

        if not self.course.strip():
            raise ValidationError("Course is required.")

        self.name = self.name.strip()
        self.course = self.course.strip()
```

Invalid objects can never exist.

---

# 18. 🚨 CUSTOM EXCEPTIONS

Define application-specific errors.

```python
class ApplicationError(Exception):
    """Base class for application errors."""

class ValidationError(ApplicationError):
    """Raised when input is invalid."""

class NotFoundError(ApplicationError):
    """Raised when a record cannot be found."""
```

## Benefits

- Specific handling.
- Clear messages.
- Testable error paths.
- Consistent API responses.

---

# 19. 🗄️ THE REPOSITORY LAYER

Repositories isolate storage.

```python
from abc import ABC, abstractmethod

class StudentRepository(ABC):
    @abstractmethod
    def add(self, student: Student) -> None:
        pass

    @abstractmethod
    def get(self, student_id: int) -> Student:
        pass

    @abstractmethod
    def list_all(self) -> list[Student]:
        pass

    @abstractmethod
    def update(self, student: Student) -> None:
        pass

    @abstractmethod
    def delete(self, student_id: int) -> None:
        pass
```

## Why an Interface

- Storage can change.
- Tests can use fakes.
- Services depend on abstractions.

---

# 20. 💾 IN-MEMORY AND DATABASE REPOSITORIES

## In-Memory Implementation

```python
class InMemoryStudentRepository(StudentRepository):
    def __init__(self) -> None:
        self._students: dict[int, Student] = {}

    def add(self, student: Student) -> None:
        self._students[student.student_id] = student

    def get(self, student_id: int) -> Student:
        if student_id not in self._students:
            raise NotFoundError(f"No student with ID {student_id}.")
        return self._students[student_id]
```

## Database Version

The same interface can be implemented with SQLite.

The service layer never needs to change.

This is the power of abstraction.

---

# 21. 🧠 THE SERVICE LAYER

Services implement use cases.

```python
class StudentService:
    def __init__(self, repository: StudentRepository) -> None:
        self.repository = repository

    def register(self, name: str, course: str) -> Student:
        student = Student(
            student_id=self._next_id(),
            name=name,
            course=course,
        )
        self.repository.add(student)
        return student

    def _next_id(self) -> int:
        existing = self.repository.list_all()
        return max((s.student_id for s in existing), default=0) + 1
```

Services coordinate; they do not print or store directly.

---

# 22. ✂️ SEPARATION OF CONCERNS

Each concern has a home.

| Concern | Module |
|---|---|
| Data structure | `models.py` |
| Validation | `models.py` / `services.py` |
| Storage | `repositories.py` |
| Use cases | `services.py` |
| Input/Output | `main.py` |
| Settings | `config.py` |
| Errors | `exceptions.py` |
| Logging | `logging_config.py` |

## Why It Works

- Changes stay local.
- Tests target one concern.
- Code is easy to navigate.

---

# 23. ⚙️ THE CONFIGURATION MODULE

Configuration should be external and typed.

```python
from dataclasses import dataclass
import os

@dataclass(frozen=True)
class Settings:
    app_name: str = "Student System"
    mode: str = os.environ.get("APP_MODE", "development")
    log_level: str = os.environ.get("LOG_LEVEL", "INFO")
```

## Benefits

- Same code, different environments.
- No hard-coded values.
- Easy to test.

---

# 24. 📝 THE LOGGING MODULE

Centralise logging setup.

```python
import logging.config

LOGGING_CONFIG = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "simple": {"format": "%(levelname)s %(name)s: %(message)s"},
    },
    "handlers": {
        "console": {
            "class": "logging.StreamHandler",
            "formatter": "simple",
            "level": "INFO",
        },
    },
    "root": {"handlers": ["console"], "level": "INFO"},
}

def configure_logging() -> None:
    logging.config.dictConfig(LOGGING_CONFIG)
```

Logs make behaviour observable.

---

# 25. 🖥️ THE PRESENTATION LAYER

The presentation layer handles input and output.

```python
def print_student(student: Student) -> None:
    print(
        f"{student.student_id}: "
        f"{student.name} ({student.course})"
    )


def print_students(students: list[Student]) -> None:
    if not students:
        print("No students found.")
        return

    for student in students:
        print_student(student)
```

Presentation should stay thin.

---

# 26. 🚪 THE APPLICATION ENTRY POINT

```python
def main() -> None:
    configure_logging()

    repository = InMemoryStudentRepository()
    service = StudentService(repository)

    service.register("Ahmed", "Artificial Intelligence")
    service.register("Fatima", "Data Engineering")

    print_students(service.list_all())


if __name__ == "__main__":
    main()
```

One entry point starts the application.

---

# 27. ▶️ RUNNING THE APPLICATION

```bash
python -m app.main
```

Or, with a package entry point:

```bash
python -m app
```

## Expected Output

```text
1: Ahmed (Artificial Intelligence)
2: Fatima (Data Engineering)
```

If it runs, the skeleton is complete.

---

# 28. ⌨️ HANDLING USER INPUT

Real applications receive input.

```python
def read_student_input() -> tuple[str, str]:
    name = input("Student name: ").strip()
    course = input("Course: ").strip()
    return name, course
```

## Rules

- Strip whitespace.
- Validate immediately.
- Catch errors gracefully.
- Never trust input.

Input is the most common source of failure.

---

# 29. 🛡️ DEFENSIVE INPUT VALIDATION

Validate everything that crosses a boundary.

```python
def register_from_input(service: StudentService) -> None:
    name, course = read_student_input()

    try:
        student = service.register(name, course)
    except ValidationError as error:
        print("Invalid input:", error)
        return

    print("Registered:", student.student_id)
```

Validation protects the system and the user.

---

# 30. 🚨 ERROR HANDLING IN THE PROJECT

Handle errors at the right layer.

## Rules

- Models raise validation errors.
- Services propagate meaningful errors.
- Presentation decides how to display them.
- Logging records what happened.

```python
try:
    service.delete(99)
except NotFoundError as error:
    logger.warning("Delete failed: %s", error)
    print("Student not found.")
```

Never silently swallow errors.

---

# 31. 🧪 TESTING STRATEGY

Test each layer appropriately.

| Layer | Test Type |
|---|---|
| Models | Validation tests |
| Services | Behaviour tests |
| Repositories | Storage tests |
| Presentation | Manual or integration |

## Goal

Prove that:

- Valid input works.
- Invalid input fails correctly.
- Missing records are reported.
- Updates and deletes behave.

---

# 32. 🧪 UNIT TESTS FOR MODELS

```python
class TestStudentModel(unittest.TestCase):
    def test_valid_student(self) -> None:
        student = Student(1, "Ahmed", "AI")
        self.assertEqual(student.name, "Ahmed")

    def test_rejects_empty_name(self) -> None:
        with self.assertRaises(ValidationError):
            Student(1, "", "AI")
```

Models are easy to test because they have no dependencies.

---

# 33. 🧪 UNIT TESTS FOR SERVICES

```python
class TestStudentService(unittest.TestCase):
    def setUp(self) -> None:
        self.service = StudentService(InMemoryStudentRepository())

    def test_register_assigns_id(self) -> None:
        student = self.service.register("Ahmed", "AI")
        self.assertEqual(student.student_id, 1)

    def test_register_rejects_empty_course(self) -> None:
        with self.assertRaises(ValidationError):
            self.service.register("Ahmed", "")
```

Services are tested with a real or fake repository.

---

# 34. 🧪 UNIT TESTS FOR VALIDATION

Test every rule explicitly.

```python
class TestValidation(unittest.TestCase):
    def test_rejects_empty_name(self) -> None:
        with self.assertRaises(ValidationError):
            Student(1, "", "AI")

    def test_rejects_empty_course(self) -> None:
        with self.assertRaises(ValidationError):
            Student(1, "Ahmed", "")

    def test_strips_whitespace(self) -> None:
        student = Student(1, "  Ahmed  ", "  AI  ")
        self.assertEqual(student.name, "Ahmed")
```

Rules without tests are assumptions.

---

# 35. ▶️ RUNNING THE TEST SUITE

```bash
python -m unittest discover -s tests
```

Or, inside one file:

```bash
python -m unittest
```

## Expected Result

```text
Ran 12 tests in 0.004s

OK
```

A green suite is evidence, not decoration.

---

# 36. 📏 MEASURING COVERAGE

```bash
pip install coverage
python -m coverage run -m unittest
python -m coverage report
```

## Interpreting Results

- High coverage means more code is exercised.
- It does not guarantee correctness.
- Focus on critical logic.

Coverage guides attention.

---

# 37. 🔧 REFACTORING SAFELY

Refactoring improves structure without changing behaviour.

## Safe Process

1. Ensure tests pass.
2. Make one small change.
3. Run tests.
4. Commit.
5. Repeat.

## Examples

- Rename a method.
- Extract a function.
- Move code to a module.
- Replace duplication.

Tests make refactoring safe.

---

# 38. 🧹 CODE QUALITY CHECKS

```bash
black .
flake8 .
mypy app
```

## What Each Tool Does

| Tool | Purpose |
|---|---|
| `black` | Consistent formatting |
| `flake8` | Style and errors |
| `mypy` | Type checking |

Automate checks so quality is consistent.

---

# 39. 📖 WRITING THE README

A README explains the project.

```markdown
# Student Management System

## Features
- Register students
- List students
- Update students
- Delete students

## Installation
pip install -r requirements.txt

## Usage
python -m app.main

## Testing
python -m unittest

## Structure
app/ and tests/
```

The README is the front door of the project.

---

# 40. 🧾 COMMIT DISCIPLINE

Commits should be small and meaningful.

## Good Commit Messages

```text
Add Student model with validation
Add in-memory student repository
Implement student registration service
Add tests for validation rules
Document usage in README
```

## Bad Examples

```text
update
fix
stuff
asdf
```

A commit should explain **why** a change exists.

---

# 41. 🌿 BRANCHING AND PULL REQUESTS

## Feature Branch Workflow

```bash
git checkout -b feature/student-update
git add .
git commit -m "Add student update service"
git push origin feature/student-update
```

Then open a pull request.

## Benefits

- Isolated work.
- Review before merge.
- Clean history.
- Safer collaboration.

---

# 42. 🔢 VERSIONING THE PROJECT

Use semantic versioning.

```text
MAJOR.MINOR.PATCH
```

## Example

```text
0.1.0  → initial working version
0.2.0  → new feature
0.2.1  → bug fix
1.0.0  → stable release
```

Record versions in `pyproject.toml` and Git tags.

---

# 43. 📦 PACKAGING FOR REUSE

```bash
python -m build
```

Produces:

```text
dist/student_system-0.1.0-py3-none-any.whl
```

This allows:

```bash
pip install student_system-0.1.0-py3-none-any.whl
```

Packaging turns a folder into a distributable product.

---

# 44. 🔁 CONTINUOUS INTEGRATION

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

Every push is verified automatically.

CI prevents broken code from spreading.

---

# 45. ⚠️ COMMON ENGINEERING MISTAKES

| Mistake | Consequence |
|---|---|
| Business logic in UI | Hard to reuse |
| Printing inside services | Hard to test |
| No input validation | Crashes and bad data |
| Catching all errors | Hidden bugs |
| No tests | Silent regressions |
| Huge commits | Hard reviews |
| Hard-coded secrets | Security risk |
| No README | Unusable project |

Avoiding these mistakes is a professional signal.

---

# 46. 🐞 DEBUGGING THE PROJECT

## Process

1. Reproduce the issue.
2. Read the traceback.
3. Check the input.
4. Inspect the state with a debugger.
5. Fix the cause.
6. Add a regression test.

## Tools

- `print` for quick checks.
- `logging` for lasting records.
- `pdb` or VS Code debugger for state.
- Tests to confirm the fix.

Debugging is part of development, not an interruption.

---

# 47. ⚡ PERFORMANCE CONSIDERATIONS

## Simple Improvements

- Use dictionaries for lookups.
- Avoid repeated file reads.
- Cache expensive results.
- Use generators for large data.

## Measure First

```python
import time

start = time.perf_counter()
process()
print(time.perf_counter() - start)
```

Do not optimise without evidence.

---

# 48. 🔐 SECURITY CONSIDERATIONS

- Validate input.
- Do not hard-code secrets.
- Use parameterised queries.
- Apply least privilege.
- Keep dependencies updated.
- Log without exposing secrets.

Security is a design property.

---

# 49. 🔄 EXTENDING THE PROJECT

Good architecture makes extension easy.

## Possible Extensions

- SQLite persistence.
- Search by name.
- Course counts.
- Export to CSV.
- REST API with FastAPI.
- Web interface.
- Authentication.

Each extension should add a module,
not rewrite the system.

---

# 50. 📦 PRACTICAL DELIVERABLES

By the end of this project we should have:

1. A working application.
2. A clean project structure.
3. Domain models with validation.
4. Thin services.
5. A repository layer.
6. Configuration and logging.
7. Unit tests.
8. A README.
9. Meaningful commit history.
10. A version tag.

These deliverables form a portfolio item.

---

# 51. 🏋️ EXERCISES

## Exercise 1

Add a `search_by_name` service method.

## Exercise 2

Add a SQLite repository without changing the service.

## Exercise 3

Add CSV export.

## Exercise 4

Write tests for update and delete.

## Exercise 5

Add configuration for a data file path.

## Exercise 6

Add logging to every service method.

## Exercise 7

Refactor duplicate validation into one helper.

## Exercise 8

Improve the README with screenshots.

## Exercise 9

Add a GitHub Actions workflow.

## Exercise 10

Tag version `0.1.0`.

---

# 52. 📊 ASSESSMENT

Answer the following.

1. What is the difference between a requirement and a feature?
2. Why separate presentation from business logic?
3. What does a repository abstract?
4. Why should services not print?
5. Where does validation belong?
6. Why use custom exceptions?
7. What makes a project testable?
8. Why commit in small steps?
9. What is semantic versioning?
10. How does CI protect a project?
11. Why is a README important?
12. How do tests enable refactoring?

## Self-Assessment

| Skill | Rating (1–10) |
|---|---|
| Requirements | |
| Architecture | |
| Project structure | |
| Models and validation | |
| Repositories | |
| Services | |
| Testing | |
| Documentation | |
| Git workflow | |
| CI | |

---

# 53. 📝 REVISION NOTES

## Key Ideas

- Plan before coding.
- Separate concerns into layers.
- Depend on abstractions.
- Validate at boundaries.
- Test behaviour.
- Document decisions.
- Commit meaningfully.
- Deliver something that runs.

## Quick Reference

```text
Requirements → Design → Build → Test → Document → Deliver
models.py       → entities and rules
repositories.py → storage
services.py     → use cases
main.py         → entry point
config.py       → settings
tests/          → proof of behaviour
```

---

# 54. 🤖 CONNECTION TO AI ENGINEERING

This project structure scales directly to AI systems.

| Project Module | AI Equivalent |
|---|---|
| `models.py` | Dataset and prediction records |
| `repositories.py` | Vector store or database access |
| `services.py` | Retrieval and inference pipelines |
| `config.py` | Model names and API settings |
| `logging_config.py` | Experiment and error tracking |
| `tests/` | Evaluation and regression tests |
| `main.py` | API or CLI entry point |

## Lesson

A production AI system is not a notebook.

It is a layered, tested, documented application.

The engineering practice learned today
is exactly what production AI requires.

---

# 55. ✅ COMPLETION CHECKLIST

- [ ] I can turn requirements into features.
- [ ] I can design a layered architecture.
- [ ] I can create a professional project structure.
- [ ] I can build validated domain models.
- [ ] I can write a repository interface and implementation.
- [ ] I can write a service layer.
- [ ] I can add configuration and logging.
- [ ] I can build a thin presentation layer.
- [ ] I can write and run unit tests.
- [ ] I can refactor safely.
- [ ] I can document a project.
- [ ] I can follow a professional Git workflow.
- [ ] I can version and package a project.
- [ ] I can set up continuous integration.
- [ ] I have a complete, runnable project.

---

<div align="center">

# PLAN. DESIGN. BUILD. TEST. DOCUMENT. DELIVER.

### Day 21 — Python Project Development

*A project is finished
when someone else can run it,
understand it and extend it.*

</div>
