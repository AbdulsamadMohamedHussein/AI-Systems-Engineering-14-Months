"""
============================================================
DAY 19 — ERROR HANDLING, DEBUGGING AND ENGINEERING TESTING
14-MONTH AI SYSTEMS ENGINEERING PROGRAMME

Topics:
1. Types of Errors
2. try / except / else / finally
3. Raising and Chaining Exceptions
4. Custom Exception Hierarchies
5. Common Built-in Exceptions
6. File and JSON Errors
7. Retry Strategies
8. Timeouts
9. Logging Exceptions
10. Assertions
11. Reading Tracebacks
12. Unit Testing with unittest
13. setUp / tearDown
14. Testing Exceptions
15. Test Doubles
16. Test-Driven Development
17. Practical Robust Student Service

Author: Abdulsamad Mohamed Hussein
============================================================
"""

import json
import logging
import time
import traceback
import unittest
from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Callable, List


# ==========================================================
# SECTION 1: TYPES OF ERRORS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 1: TYPES OF ERRORS")
print("=" * 65)

# Syntax errors happen before the program runs.
# They cannot be demonstrated inside a valid script.

print("Syntax error: detected before execution (missing colon).")

# A runtime error happens while running.
try:
    result = 10 / 0
except ZeroDivisionError as error:
    print("Runtime error handled:", error)

# A logical error runs but produces the wrong result.
def wrong_average(numbers: List[float]) -> float:
    return sum(numbers) / (len(numbers) + 1)


print("Logical error example:", wrong_average([10.0, 20.0]))


# ==========================================================
# SECTION 2: TRY AND EXCEPT
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 2: TRY AND EXCEPT")
print("=" * 65)

try:
    age = int("not a number")
except ValueError:
    print("That was not a valid number.")


# ==========================================================
# SECTION 3: MULTIPLE EXCEPT BLOCKS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 3: MULTIPLE EXCEPT BLOCKS")
print("=" * 65)


def safe_divide(a: float, b: float):
    try:
        return a / b
    except ZeroDivisionError:
        print("Cannot divide by zero.")
        return None
    except TypeError:
        print("Both values must be numbers.")
        return None


print(safe_divide(10, 2))
print(safe_divide(10, 0))
print(safe_divide(10, "two"))


# ==========================================================
# SECTION 4: ELSE AND FINALLY
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 4: ELSE AND FINALLY")
print("=" * 65)

try:
    value = int("42")
except ValueError:
    print("Invalid input.")
else:
    print("Conversion succeeded:", value)
finally:
    print("This line always runs.")


# ==========================================================
# SECTION 5: RAISING EXCEPTIONS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 5: RAISING EXCEPTIONS")
print("=" * 65)


def calculate_age(year_of_birth: int) -> int:
    if year_of_birth > 2026:
        raise ValueError("Year of birth cannot be in the future.")

    return 2026 - year_of_birth


print("Age:", calculate_age(2000))

try:
    calculate_age(2030)
except ValueError as error:
    print("Rejected:", error)


# ==========================================================
# SECTION 6: CUSTOM EXCEPTION HIERARCHY
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 6: CUSTOM EXCEPTIONS")
print("=" * 65)


class ApplicationError(Exception):
    """Base class for application errors."""


class ValidationError(ApplicationError):
    """Raised when input is invalid."""


class NotFoundError(ApplicationError):
    """Raised when a record is missing."""


def register_student(name: str) -> str:
    if not name.strip():
        raise ValidationError("Student name is required.")

    return name.strip()


print(register_student("Ahmed"))

try:
    register_student("")
except ValidationError as error:
    print("Validation problem:", error)


# ==========================================================
# SECTION 7: EXCEPTION CHAINING
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 7: EXCEPTION CHAINING")
print("=" * 65)

try:
    try:
        raise FileNotFoundError("config.json")
    except FileNotFoundError as error:
        raise RuntimeError("Configuration file is missing.") from error
except RuntimeError as error:
    print("Caught:", error)
    print("Original cause:", repr(error.__cause__))


# ==========================================================
# SECTION 8: COMMON BUILT-IN EXCEPTIONS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 8: COMMON BUILT-IN EXCEPTIONS")
print("=" * 65)

operations: List[Callable[[], None]] = [
    lambda: int("abc"),
    lambda: {"a": 1}["b"],
    lambda: [1, 2, 3][10],
    lambda: "text".missing_attribute,
    lambda: 10 / 0,
]

for operation in operations:
    try:
        operation()
    except Exception as error:
        print(f"{error.__class__.__name__}: {error}")


# ==========================================================
# SECTION 9: FILE ERRORS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 9: FILE ERRORS")
print("=" * 65)


def read_text(path: str) -> str:
    try:
        with open(path, "r", encoding="utf-8") as file:
            return file.read()
    except FileNotFoundError:
        print("File not found:", path)
        return ""
    except PermissionError:
        print("Permission denied:", path)
        return ""


print("Content:", repr(read_text("does_not_exist.csv")))


# ==========================================================
# SECTION 10: JSON ERRORS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 10: JSON ERRORS")
print("=" * 65)


def load_json(text: str):
    try:
        return json.loads(text)
    except json.JSONDecodeError as error:
        print("Invalid JSON at line", error.lineno)
        return None


print(load_json('{"name": "Ahmed"}'))
print(load_json('{"name": }'))


# ==========================================================
# SECTION 11: RETRY STRATEGIES
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 11: RETRY STRATEGIES")
print("=" * 65)


class FlakyService:
    """Fails twice, then succeeds. Used to demonstrate retries."""

    def __init__(self) -> None:
        self.calls = 0

    def fetch(self) -> str:
        self.calls += 1

        if self.calls < 3:
            raise ConnectionError(f"Attempt {self.calls} failed.")

        return "data received"


def retry(func: Callable[[], str], attempts: int = 3, delay: float = 0.01) -> str:
    for attempt in range(1, attempts + 1):
        try:
            return func()
        except ConnectionError as error:
            print(f"Attempt {attempt} failed: {error}")

            if attempt == attempts:
                raise

            time.sleep(delay * attempt)

    raise RuntimeError("Retry loop ended unexpectedly.")


flaky = FlakyService()

print("Result:", retry(flaky.fetch))


# ==========================================================
# SECTION 12: TIMEOUTS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 12: TIMEOUTS")
print("=" * 65)


def run_with_timeout(func: Callable[[], None], seconds: float) -> None:
    start = time.perf_counter()
    func()
    elapsed = time.perf_counter() - start

    if elapsed > seconds:
        raise TimeoutError(f"Operation took {elapsed:.3f}s (limit {seconds}s).")


def slow_operation() -> None:
    time.sleep(0.05)


try:
    run_with_timeout(slow_operation, 0.01)
except TimeoutError as error:
    print("Timeout:", error)


# ==========================================================
# SECTION 13: LOGGING EXCEPTIONS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 13: LOGGING EXCEPTIONS")
print("=" * 65)

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s %(name)s: %(message)s",
)

logger = logging.getLogger("day19")


def process_data() -> None:
    raise ValueError("Simulated processing failure.")


try:
    process_data()
except ValueError:
    logger.exception("Processing failed")


# ==========================================================
# SECTION 14: ASSERTIONS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 14: ASSERTIONS")
print("=" * 65)


def divide(a: float, b: float) -> float:
    assert b != 0, "Divisor must not be zero."
    return a / b


print("Divide:", divide(10, 2))

try:
    divide(10, 0)
except AssertionError as error:
    print("Assertion failed:", error)


# ==========================================================
# SECTION 15: READING TRACEBACKS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 15: READING TRACEBACKS")
print("=" * 65)

try:
    calculate_age(2030)
except ValueError:
    text = traceback.format_exc()
    lines = [line for line in text.strip().splitlines() if line.strip()]

    print("Last line (error type):", lines[-1])
    print("First line (header):", lines[0])


# ==========================================================
# SECTION 16: BASIC UNIT TESTS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 16: BASIC UNIT TESTS")
print("=" * 65)


def add(a: float, b: float) -> float:
    return a + b


class TestAdd(unittest.TestCase):
    def test_adds_positive_numbers(self) -> None:
        self.assertEqual(add(2, 3), 5)

    def test_adds_negative_numbers(self) -> None:
        self.assertEqual(add(-2, -3), -5)

    def test_result_is_integer(self) -> None:
        self.assertIsInstance(add(1, 1), int)


basic_result = unittest.TextTestRunner(verbosity=1).run(
    unittest.defaultTestLoader.loadTestsFromTestCase(TestAdd)
)

print("Tests run:", basic_result.testsRun)


# ==========================================================
# SECTION 17: SETUP AND TEARDOWN
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 17: SETUP AND TEARDOWN")
print("=" * 65)


@dataclass
class Student:
    student_id: int
    name: str
    course: str


class InMemoryStudentRepository:
    def __init__(self) -> None:
        self._students: List[Student] = []

    def add(self, student: Student) -> None:
        self._students.append(student)

    def list_all(self) -> List[Student]:
        return list(self._students)

    def clear(self) -> None:
        self._students.clear()


class TestRepository(unittest.TestCase):
    def setUp(self) -> None:
        self.repository = InMemoryStudentRepository()

    def tearDown(self) -> None:
        self.repository.clear()

    def test_starts_empty(self) -> None:
        self.assertEqual(self.repository.list_all(), [])

    def test_adds_student(self) -> None:
        self.repository.add(Student(1, "Ahmed", "AI"))

        self.assertEqual(len(self.repository.list_all()), 1)


setup_result = unittest.TextTestRunner(verbosity=1).run(
    unittest.defaultTestLoader.loadTestsFromTestCase(TestRepository)
)

print("Tests run:", setup_result.testsRun)


# ==========================================================
# SECTION 18: TESTING EXCEPTIONS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 18: TESTING EXCEPTIONS")
print("=" * 65)


class TestValidation(unittest.TestCase):
    def test_rejects_empty_name(self) -> None:
        with self.assertRaises(ValidationError):
            register_student("")

    def test_accepts_valid_name(self) -> None:
        self.assertEqual(register_student("Fatima"), "Fatima")


exception_result = unittest.TextTestRunner(verbosity=1).run(
    unittest.defaultTestLoader.loadTestsFromTestCase(TestValidation)
)

print("Tests run:", exception_result.testsRun)


# ==========================================================
# SECTION 19: TEST DOUBLES
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 19: TEST DOUBLES")
print("=" * 65)


class StubRepository:
    def list_all(self) -> List[str]:
        return ["sample", "sample"]


class CountService:
    def __init__(self, repository) -> None:
        self.repository = repository

    def count(self) -> int:
        return len(self.repository.list_all())


class TestCountService(unittest.TestCase):
    def test_counts_stub_records(self) -> None:
        service = CountService(StubRepository())

        self.assertEqual(service.count(), 2)


stub_result = unittest.TextTestRunner(verbosity=1).run(
    unittest.defaultTestLoader.loadTestsFromTestCase(TestCountService)
)

print("Tests run:", stub_result.testsRun)


# ==========================================================
# SECTION 20: TEST-DRIVEN DEVELOPMENT EXAMPLE
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 20: TEST-DRIVEN DEVELOPMENT")
print("=" * 65)


def average(numbers: List[float]) -> float:
    if not numbers:
        raise ValueError("Cannot average an empty list.")

    return sum(numbers) / len(numbers)


class TestAverage(unittest.TestCase):
    def test_average_of_numbers(self) -> None:
        self.assertEqual(average([10, 20, 30]), 20)

    def test_empty_list_raises(self) -> None:
        with self.assertRaises(ValueError):
            average([])


tdd_result = unittest.TextTestRunner(verbosity=1).run(
    unittest.defaultTestLoader.loadTestsFromTestCase(TestAverage)
)

print("Tests run:", tdd_result.testsRun)


# ==========================================================
# SECTION 21: PRACTICAL ROBUST STUDENT SERVICE
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 21: ROBUST STUDENT SERVICE")
print("=" * 65)


class StudentRepository(ABC):
    @abstractmethod
    def add(self, student: Student) -> None:
        pass

    @abstractmethod
    def list_all(self) -> List[Student]:
        pass

    @abstractmethod
    def find_by_id(self, student_id: int) -> Student:
        pass


class MemoryStudentRepository(StudentRepository):
    def __init__(self) -> None:
        self._students: List[Student] = []

    def add(self, student: Student) -> None:
        self._students.append(student)

    def list_all(self) -> List[Student]:
        return list(self._students)

    def find_by_id(self, student_id: int) -> Student:
        for student in self._students:
            if student.student_id == student_id:
                return student

        raise NotFoundError(f"No student with ID {student_id}.")


class StudentService:
    def __init__(self, repository: StudentRepository) -> None:
        self.repository = repository
        self.logger = logging.getLogger("day19.student")

    def register(self, name: str, course: str) -> Student:
        if not name.strip():
            raise ValidationError("Student name is required.")

        if not course.strip():
            raise ValidationError("Course is required.")

        student = Student(
            student_id=len(self.repository.list_all()) + 1,
            name=name.strip(),
            course=course.strip(),
        )

        self.repository.add(student)
        self.logger.info("Registered student %s", student.name)

        return student

    def get(self, student_id: int) -> Student:
        return self.repository.find_by_id(student_id)

    def list_all(self) -> List[Student]:
        return self.repository.list_all()


student_service = StudentService(MemoryStudentRepository())

student_service.register("Abdulsamad", "AI Systems Engineering")
student_service.register("Ahmed", "Python Engineering")

for student_record in student_service.list_all():
    print(student_record)

try:
    student_service.get(99)
except NotFoundError as error:
    print("Lookup failed:", error)


class TestStudentService(unittest.TestCase):
    def setUp(self) -> None:
        self.repository = MemoryStudentRepository()
        self.service = StudentService(self.repository)

    def test_register_student(self) -> None:
        student = self.service.register("Fatima", "Data Engineering")

        self.assertEqual(student.student_id, 1)
        self.assertEqual(student.name, "Fatima")

    def test_reject_empty_name(self) -> None:
        with self.assertRaises(ValidationError):
            self.service.register("", "Engineering")

    def test_reject_empty_course(self) -> None:
        with self.assertRaises(ValidationError):
            self.service.register("Ahmed", "")

    def test_lookup_missing_student(self) -> None:
        with self.assertRaises(NotFoundError):
            self.service.get(42)


service_result = unittest.TextTestRunner(verbosity=1).run(
    unittest.defaultTestLoader.loadTestsFromTestCase(TestStudentService)
)

print("Tests run:", service_result.testsRun)


# ==========================================================
# SECTION 22: KNOWLEDGE CHECK
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 22: KNOWLEDGE CHECK")
print("=" * 65)


questions = [
    (
        "What are the three types of errors?",
        "Syntax, runtime and logical errors."
    ),
    (
        "Why is catching Exception everywhere risky?",
        "It hides unrelated bugs and programming mistakes."
    ),
    (
        "What does else do in a try statement?",
        "It runs only when no exception occurred."
    ),
    (
        "What does finally guarantee?",
        "That cleanup code always runs."
    ),
    (
        "Why chain exceptions with raise ... from?",
        "To preserve the original cause for debugging."
    ),
    (
        "When should assertions not be used?",
        "For validating external or user input."
    ),
    (
        "Why do external calls need timeouts?",
        "To prevent the application from hanging forever."
    ),
    (
        "What is fail fast versus fail safe?",
        "Fail fast stops immediately; fail safe degrades gracefully."
    ),
    (
        "What makes a good unit test?",
        "It is fast, independent, deterministic and focused."
    ),
    (
        "How do we test that an error is raised?",
        "Using assertRaises in the test case."
    ),
    (
        "Why use test doubles?",
        "To replace slow or external dependencies with controlled ones."
    ),
    (
        "What is test-driven development?",
        "Writing a failing test before the implementation."
    ),
]

for number, (question, answer) in enumerate(questions, 1):
    print(f"\n{number}. {question}")
    print("Answer:", answer)


# ==========================================================
# SECTION 23: FINAL SUMMARY
# ==========================================================

print("\n" + "=" * 65)

print("DAY 19 — ERROR HANDLING AND TESTING COMPLETED")

print("=" * 65)

print("""
Today we studied:

1. Types of Errors
2. try / except
3. Multiple except Blocks
4. else and finally
5. Raising Exceptions
6. Exception Chaining
7. Custom Exception Hierarchies
8. Common Built-in Exceptions
9. File Errors
10. JSON Errors
11. Retry Strategies
12. Timeouts
13. Logging Exceptions
14. Assertions
15. Reading Tracebacks
16. Unit Testing
17. setUp and tearDown
18. Testing Exceptions
19. Test Doubles
20. Test-Driven Development
21. Robust Service Design

NEXT:
DAY 20 — PYTHON MODULES, PACKAGES
AND PROJECT ORGANISATION.
""")

print("=" * 65)
