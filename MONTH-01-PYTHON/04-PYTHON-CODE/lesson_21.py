"""
============================================================
DAY 21 — PYTHON PROJECT DEVELOPMENT AND ENGINEERING PRACTICE
14-MONTH AI SYSTEMS ENGINEERING PROGRAMME

Project: Student Management System

This single file demonstrates the complete architecture
that a professional project would split across modules:

1.  Configuration
2.  Custom Exceptions
3.  Domain Model and Validation
4.  Repository Interface
5.  In-Memory Repository
6.  Service Layer
7.  Logging
8.  Presentation Layer
9.  Application Demo
10. Error Handling
11. Unit Tests
12. Knowledge Check

Author: Abdulsamad Mohamed Hussein
============================================================
"""

import logging
import os
import unittest
from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Dict, List, Optional


# ==========================================================
# SECTION 1: PROJECT OVERVIEW
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 1: PROJECT OVERVIEW")
print("=" * 65)

print("""
STUDENT MANAGEMENT SYSTEM
-------------------------
Layers:
  Presentation  -> main.py / CLI
  Application   -> services.py
  Domain        -> models.py
  Infrastructure-> repositories.py

This script keeps every layer in one file
so it can run as a single lesson demonstration.
""")


# ==========================================================
# SECTION 2: CONFIGURATION
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 2: CONFIGURATION")
print("=" * 65)


@dataclass(frozen=True)
class Settings:
    app_name: str = "Student System"
    mode: str = os.environ.get("APP_MODE", "development")
    log_level: str = os.environ.get("LOG_LEVEL", "INFO")


settings = Settings()

print("App name:", settings.app_name)
print("Mode:", settings.mode)
print("Log level:", settings.log_level)


# ==========================================================
# SECTION 3: CUSTOM EXCEPTIONS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 3: CUSTOM EXCEPTIONS")
print("=" * 65)


class ApplicationError(Exception):
    """Base class for application errors."""


class ValidationError(ApplicationError):
    """Raised when input is invalid."""


class NotFoundError(ApplicationError):
    """Raised when a record cannot be found."""


print("Exception hierarchy defined:")
print("- ApplicationError")
print("- ValidationError(ApplicationError)")
print("- NotFoundError(ApplicationError)")


# ==========================================================
# SECTION 4: DOMAIN MODEL AND VALIDATION
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 4: DOMAIN MODEL AND VALIDATION")
print("=" * 65)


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

    def describe(self) -> str:
        return f"{self.student_id}: {self.name} ({self.course})"


student = Student(1, "  Ahmed  ", "  Artificial Intelligence  ")

print(student.describe())

try:
    Student(2, "", "AI")
except ValidationError as error:
    print("Rejected:", error)


# ==========================================================
# SECTION 5: REPOSITORY INTERFACE
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 5: REPOSITORY INTERFACE")
print("=" * 65)


class StudentRepository(ABC):
    @abstractmethod
    def add(self, student: Student) -> None:
        pass

    @abstractmethod
    def get(self, student_id: int) -> Student:
        pass

    @abstractmethod
    def list_all(self) -> List[Student]:
        pass

    @abstractmethod
    def update(self, student: Student) -> None:
        pass

    @abstractmethod
    def delete(self, student_id: int) -> None:
        pass


print("StudentRepository interface defined with 5 operations.")


# ==========================================================
# SECTION 6: IN-MEMORY REPOSITORY
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 6: IN-MEMORY REPOSITORY")
print("=" * 65)


class InMemoryStudentRepository(StudentRepository):
    def __init__(self) -> None:
        self._students: Dict[int, Student] = {}

    def add(self, student: Student) -> None:
        if student.student_id in self._students:
            raise ValidationError(
                f"Student ID {student.student_id} already exists."
            )

        self._students[student.student_id] = student

    def get(self, student_id: int) -> Student:
        if student_id not in self._students:
            raise NotFoundError(f"No student with ID {student_id}.")

        return self._students[student_id]

    def list_all(self) -> List[Student]:
        return list(self._students.values())

    def update(self, student: Student) -> None:
        if student.student_id not in self._students:
            raise NotFoundError(f"No student with ID {student.student_id}.")

        self._students[student.student_id] = student

    def delete(self, student_id: int) -> None:
        if student_id not in self._students:
            raise NotFoundError(f"No student with ID {student_id}.")

        del self._students[student_id]


print("InMemoryStudentRepository implements the interface.")


# ==========================================================
# SECTION 7: SERVICE LAYER
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 7: SERVICE LAYER")
print("=" * 65)


class StudentService:
    def __init__(self, repository: StudentRepository) -> None:
        self.repository = repository
        self.logger = logging.getLogger("student.service")

    def _next_id(self) -> int:
        existing = self.repository.list_all()
        return max((student.student_id for student in existing), default=0) + 1

    def register(self, name: str, course: str) -> Student:
        student = Student(
            student_id=self._next_id(),
            name=name,
            course=course,
        )

        self.repository.add(student)
        self.logger.info("Registered student %s", student.name)

        return student

    def get(self, student_id: int) -> Student:
        return self.repository.get(student_id)

    def list_all(self) -> List[Student]:
        return self.repository.list_all()

    def update(
        self,
        student_id: int,
        name: Optional[str] = None,
        course: Optional[str] = None,
    ) -> Student:
        current = self.repository.get(student_id)

        updated = Student(
            student_id=current.student_id,
            name=name if name is not None else current.name,
            course=course if course is not None else current.course,
        )

        self.repository.update(updated)
        self.logger.info("Updated student %s", updated.student_id)

        return updated

    def delete(self, student_id: int) -> None:
        self.repository.delete(student_id)
        self.logger.info("Deleted student %s", student_id)


print("StudentService defines register, get, list_all, update, delete.")


# ==========================================================
# SECTION 8: LOGGING
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 8: LOGGING")
print("=" * 65)

logging.basicConfig(
    level=getattr(logging, settings.log_level, logging.INFO),
    format="%(levelname)s %(name)s: %(message)s",
)

print("Logging configured at level:", settings.log_level)


# ==========================================================
# SECTION 9: PRESENTATION LAYER
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 9: PRESENTATION LAYER")
print("=" * 65)


def print_students(students: List[Student]) -> None:
    if not students:
        print("No students found.")
        return

    for student_record in students:
        print(student_record.describe())


print("Presentation helpers are thin and print only.")


# ==========================================================
# SECTION 10: APPLICATION DEMO
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 10: APPLICATION DEMO")
print("=" * 65)

repository = InMemoryStudentRepository()
service = StudentService(repository)

service.register("Ahmed", "Artificial Intelligence")
service.register("Fatima", "Data Engineering")
service.register("Samad", "Python Engineering")

print("\nAll students:")
print_students(service.list_all())

print("\nFind student 2:")
print(service.get(2).describe())

print("\nUpdate student 2:")
updated = service.update(2, course="Machine Learning")
print(updated.describe())

print("\nDelete student 1:")
service.delete(1)
print_students(service.list_all())


# ==========================================================
# SECTION 11: ERROR HANDLING
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 11: ERROR HANDLING")
print("=" * 65)

try:
    service.get(99)
except NotFoundError as error:
    print("Lookup failed:", error)

try:
    service.register("", "AI")
except ValidationError as error:
    print("Validation failed:", error)

try:
    service.register("Hassan", "")
except ValidationError as error:
    print("Validation failed:", error)


# ==========================================================
# SECTION 12: UNIT TESTS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 12: UNIT TESTS")
print("=" * 65)


class TestStudentModel(unittest.TestCase):
    def test_valid_student(self) -> None:
        student_record = Student(1, "Ahmed", "AI")

        self.assertEqual(student_record.name, "Ahmed")
        self.assertEqual(student_record.course, "AI")

    def test_strips_whitespace(self) -> None:
        student_record = Student(1, "  Ahmed  ", "  AI  ")

        self.assertEqual(student_record.name, "Ahmed")
        self.assertEqual(student_record.course, "AI")

    def test_rejects_empty_name(self) -> None:
        with self.assertRaises(ValidationError):
            Student(1, "", "AI")

    def test_rejects_empty_course(self) -> None:
        with self.assertRaises(ValidationError):
            Student(1, "Ahmed", "")

    def test_rejects_invalid_id(self) -> None:
        with self.assertRaises(ValidationError):
            Student(0, "Ahmed", "AI")


class TestStudentService(unittest.TestCase):
    def setUp(self) -> None:
        self.repository = InMemoryStudentRepository()
        self.service = StudentService(self.repository)

    def test_register_assigns_sequential_ids(self) -> None:
        first = self.service.register("Ahmed", "AI")
        second = self.service.register("Fatima", "Data")

        self.assertEqual(first.student_id, 1)
        self.assertEqual(second.student_id, 2)

    def test_register_rejects_empty_name(self) -> None:
        with self.assertRaises(ValidationError):
            self.service.register("", "AI")

    def test_register_rejects_empty_course(self) -> None:
        with self.assertRaises(ValidationError):
            self.service.register("Ahmed", "")

    def test_get_missing_student_raises(self) -> None:
        with self.assertRaises(NotFoundError):
            self.service.get(99)

    def test_update_changes_course(self) -> None:
        student_record = self.service.register("Ahmed", "AI")

        updated_record = self.service.update(
            student_record.student_id,
            course="Machine Learning",
        )

        self.assertEqual(updated_record.course, "Machine Learning")

    def test_delete_removes_student(self) -> None:
        student_record = self.service.register("Ahmed", "AI")

        self.service.delete(student_record.student_id)

        self.assertEqual(self.service.list_all(), [])

    def test_delete_missing_student_raises(self) -> None:
        with self.assertRaises(NotFoundError):
            self.service.delete(42)

    def test_list_all_returns_every_student(self) -> None:
        self.service.register("Ahmed", "AI")
        self.service.register("Fatima", "Data")

        self.assertEqual(len(self.service.list_all()), 2)


for test_case in (TestStudentModel, TestStudentService):
    result = unittest.TextTestRunner(verbosity=1).run(
        unittest.defaultTestLoader.loadTestsFromTestCase(test_case)
    )
    print(f"{test_case.__name__}: {result.testsRun} tests, "
          f"failures={len(result.failures)}, errors={len(result.errors)}")


# ==========================================================
# SECTION 13: KNOWLEDGE CHECK
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 13: KNOWLEDGE CHECK")
print("=" * 65)


questions = [
    (
        "What is the difference between a requirement and a feature?",
        "A requirement describes behaviour; a feature implements it."
    ),
    (
        "Why separate presentation from business logic?",
        "So business rules can be reused and tested without UI code."
    ),
    (
        "What does a repository abstract?",
        "The storage mechanism behind a stable interface."
    ),
    (
        "Why should services not print?",
        "Printing couples logic to output and makes testing harder."
    ),
    (
        "Where does validation belong?",
        "In the domain model and at system boundaries."
    ),
    (
        "Why use custom exceptions?",
        "To handle specific failures clearly and consistently."
    ),
    (
        "Why commit in small steps?",
        "Small commits are easier to review, revert and understand."
    ),
    (
        "What is semantic versioning?",
        "MAJOR.MINOR.PATCH version numbers with defined meaning."
    ),
    (
        "How does CI protect a project?",
        "It runs tests and checks automatically on every change."
    ),
    (
        "How do tests enable refactoring?",
        "They prove behaviour is unchanged after changes."
    ),
]

for number, (question, answer) in enumerate(questions, 1):
    print(f"\n{number}. {question}")
    print("Answer:", answer)


# ==========================================================
# SECTION 14: FINAL SUMMARY
# ==========================================================

print("\n" + "=" * 65)

print("DAY 21 — PROJECT DEVELOPMENT COMPLETED")

print("=" * 65)

print("""
Today we built a complete project:

1. Requirements
2. Architecture
3. Project Structure
4. Configuration
5. Custom Exceptions
6. Domain Model and Validation
7. Repository Interface
8. In-Memory Repository
9. Service Layer
10. Logging
11. Presentation Layer
12. Application Demo
13. Error Handling
14. Unit Tests

DELIVERABLES:
- A working application
- Clean layered architecture
- Validated domain model
- Tested services
- Clear error handling

NEXT:
DAY 22 — PYTHON FILE HANDLING AND DATA
PERSISTENCE FOR PROJECTS.
""")

print("=" * 65)
