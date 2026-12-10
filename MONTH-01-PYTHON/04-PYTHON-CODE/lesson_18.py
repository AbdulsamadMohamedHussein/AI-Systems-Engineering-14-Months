"""
============================================================
DAY 18 — ADVANCED OBJECT-ORIENTED PROGRAMMING
14-MONTH AI SYSTEMS ENGINEERING PROGRAMME

Topics:
1. Type Hints
2. Advanced Dataclasses
3. Enumerations
4. Properties and Validation
5. Special Methods
6. Context Managers
7. Iterators and Generators
8. Abstract Base Classes
9. Protocols
10. Mixins
11. Composition
12. MRO
13. Custom Exceptions
14. Logging
15. SOLID Principles
16. Design Patterns
17. Dependency Injection
18. Unit Testing
19. Performance
20. Practical Employee Management System

Author: Abdulsamad Mohamed Hussein
============================================================
"""

import logging
import time
import unittest
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from enum import Enum
from functools import lru_cache
from typing import Callable, List, Optional, Protocol


# ==========================================================
# SECTION 1: TYPE HINTS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 1: TYPE HINTS")
print("=" * 65)


def calculate_average(numbers: List[float]) -> float:
    """Return the average of a list of numbers."""

    if not numbers:
        raise ValueError("Cannot average an empty list.")

    return sum(numbers) / len(numbers)


def find_name(name: str, names: List[str]) -> Optional[int]:
    """Return the index of a name, or None if not found."""

    if name in names:
        return names.index(name)

    return None


numbers: List[float] = [10.0, 20.0, 30.0, 40.0]

print("Average:", calculate_average(numbers))
print("Index of 'Ahmed':", find_name("Ahmed", ["Ahmed", "Fatima"]))


# ==========================================================
# SECTION 2: ADVANCED DATACLASSES
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 2: ADVANCED DATACLASSES")
print("=" * 65)


@dataclass
class Student:
    student_id: int
    name: str
    course: str


@dataclass
class Team:
    name: str
    members: List[str] = field(default_factory=list)


@dataclass(frozen=True)
class ModelConfig:
    model_name: str
    learning_rate: float
    batch_size: int


@dataclass
class Account:
    owner: str
    balance: float = 0.0

    def __post_init__(self) -> None:
        if not self.owner.strip():
            raise ValueError("Owner name is required.")

        if self.balance < 0:
            raise ValueError("Balance cannot be negative.")


student = Student(1, "Ahmed", "Artificial Intelligence")

print(student)

team = Team("AI Engineers")
team.members.append("Ahmed")
team.members.append("Fatima")

print(team)

config = ModelConfig("resnet", 0.001, 32)

print(config)

try:
    invalid_account = Account("", 1000)
except ValueError as error:
    print("Validation rejected:", error)


# ==========================================================
# SECTION 3: ENUMERATIONS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 3: ENUMERATIONS")
print("=" * 65)


class OrderStatus(Enum):
    PENDING = "pending"
    PAID = "paid"
    SHIPPED = "shipped"
    CANCELLED = "cancelled"


status = OrderStatus.PAID

print("Status name:", status.name)
print("Status value:", status.value)

for item in OrderStatus:
    print("-", item.name, "=", item.value)


# ==========================================================
# SECTION 4: PROPERTIES AND VALIDATION
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 4: PROPERTIES AND VALIDATION")
print("=" * 65)


class Temperature:
    def __init__(self, celsius: float) -> None:
        self.celsius = celsius

    @property
    def celsius(self) -> float:
        return self._celsius

    @celsius.setter
    def celsius(self, value: float) -> None:
        if value < -273.15:
            raise ValueError("Temperature is below absolute zero.")

        self._celsius = value


temperature = Temperature(25.0)

print("Celsius:", temperature.celsius)

temperature.celsius = 30.0

print("Updated:", temperature.celsius)

try:
    temperature.celsius = -300
except ValueError as error:
    print("Rejected:", error)


# ==========================================================
# SECTION 5: SPECIAL METHODS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 5: SPECIAL METHODS")
print("=" * 65)


class Playlist:
    def __init__(self, songs: List[str]) -> None:
        self._songs = list(songs)

    def __len__(self) -> int:
        return len(self._songs)

    def __getitem__(self, index: int) -> str:
        return self._songs[index]

    def __contains__(self, song: str) -> bool:
        return song in self._songs

    def __iter__(self):
        return iter(self._songs)

    def __str__(self) -> str:
        return f"Playlist with {len(self._songs)} songs"


playlist = Playlist(["Song A", "Song B", "Song C"])

print(playlist)
print("Length:", len(playlist))
print("First song:", playlist[0])
print("Contains 'Song B':", "Song B" in playlist)

for song in playlist:
    print("-", song)


# ==========================================================
# SECTION 6: CONTEXT MANAGERS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 6: CONTEXT MANAGERS")
print("=" * 65)


class Timer:
    def __enter__(self):
        self.start = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc_value, traceback) -> bool:
        self.elapsed = time.perf_counter() - self.start
        print(f"Elapsed time: {self.elapsed:.6f} seconds")
        return False


with Timer():
    total = sum(range(1_000_000))

print("Sum:", total)


# ==========================================================
# SECTION 7: ITERATORS AND GENERATORS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 7: ITERATORS AND GENERATORS")
print("=" * 65)


class Countdown:
    def __init__(self, start: int) -> None:
        self.current = start

    def __iter__(self):
        return self

    def __next__(self) -> int:
        if self.current <= 0:
            raise StopIteration

        value = self.current
        self.current -= 1
        return value


def batch_records(records: List[str], size: int):
    """Yield records in batches."""

    for index in range(0, len(records), size):
        yield records[index:index + size]


print("Countdown:")
for number in Countdown(3):
    print(number)

records = ["r1", "r2", "r3", "r4", "r5"]

print("Batches:")
for batch in batch_records(records, 2):
    print(batch)


# ==========================================================
# SECTION 8: ABSTRACT BASE CLASSES
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 8: ABSTRACT BASE CLASSES")
print("=" * 65)


class Shape(ABC):
    @abstractmethod
    def area(self) -> float:
        pass


class Square(Shape):
    def __init__(self, size: float) -> None:
        self.size = size

    def area(self) -> float:
        return self.size * self.size


class Circle(Shape):
    def __init__(self, radius: float) -> None:
        self.radius = radius

    def area(self) -> float:
        return 3.141592653589793 * self.radius ** 2


shapes: List[Shape] = [Square(4), Circle(3)]

for shape in shapes:
    print(f"{shape.__class__.__name__} area = {shape.area():.2f}")

try:
    Shape()
except TypeError as error:
    print("Cannot instantiate abstract class:", error)


# ==========================================================
# SECTION 9: PROTOCOLS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 9: PROTOCOLS")
print("=" * 65)


class Drawable(Protocol):
    def draw(self) -> str:
        ...


class TextBox:
    def draw(self) -> str:
        return "Drawing a text box."


class Button:
    def draw(self) -> str:
        return "Drawing a button."


def render(item: Drawable) -> None:
    print(item.draw())


render(TextBox())
render(Button())


# ==========================================================
# SECTION 10: MIXINS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 10: MIXINS")
print("=" * 65)


class TimestampMixin:
    def created_at(self) -> str:
        from datetime import datetime

        return datetime.now().isoformat(timespec="seconds")


class Article(TimestampMixin):
    def __init__(self, title: str) -> None:
        self.title = title


article = Article("Advanced OOP")

print(article.title)
print("Created at:", article.created_at())


# ==========================================================
# SECTION 11: COMPOSITION OVER INHERITANCE
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 11: COMPOSITION OVER INHERITANCE")
print("=" * 65)


class Engine:
    def start(self) -> None:
        print("Engine started.")


class Car:
    def __init__(self, engine: Engine) -> None:
        self.engine = engine

    def start(self) -> None:
        self.engine.start()
        print("Car is ready to drive.")


car = Car(Engine())
car.start()


# ==========================================================
# SECTION 12: METHOD RESOLUTION ORDER
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 12: METHOD RESOLUTION ORDER")
print("=" * 65)


class A:
    def show(self) -> None:
        print("Class A")


class B(A):
    def show(self) -> None:
        print("Class B")


class C(A):
    def show(self) -> None:
        print("Class C")


class D(B, C):
    pass


obj = D()
obj.show()

print("MRO:", [cls.__name__ for cls in D.mro()])


# ==========================================================
# SECTION 13: CUSTOM EXCEPTIONS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 13: CUSTOM EXCEPTIONS")
print("=" * 65)


class ApplicationError(Exception):
    """Base class for application errors."""


class ValidationError(ApplicationError):
    """Raised when input is invalid."""


class NotFoundError(ApplicationError):
    """Raised when a record is missing."""


def get_student_name(student_id: int) -> str:
    if student_id <= 0:
        raise ValidationError("Student ID must be positive.")

    raise NotFoundError(f"No student with ID {student_id}.")


for value in (0, 5):
    try:
        get_student_name(value)
    except ValidationError as error:
        print("Validation error:", error)
    except NotFoundError as error:
        print("Not found:", error)


# ==========================================================
# SECTION 14: LOGGING
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 14: LOGGING")
print("=" * 65)

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s %(name)s: %(message)s",
)

logger = logging.getLogger("day18")


class PaymentLogger:
    def __init__(self) -> None:
        self.logger = logging.getLogger("day18.payment")

    def pay(self, amount: float) -> None:
        self.logger.info("Processing payment of %s", amount)


PaymentLogger().pay(250.0)


# ==========================================================
# SECTION 15: SINGLE RESPONSIBILITY PRINCIPLE
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 15: SINGLE RESPONSIBILITY")
print("=" * 65)


class ReportGenerator:
    def generate(self) -> str:
        return "Monthly report data"


class FileSaver:
    def save(self, content: str, path: str) -> None:
        print(f"Saving {len(content)} characters to {path}")


class ReportEmailSender:
    def send(self, address: str, content: str) -> None:
        print(f"Sending report to {address}")


report = ReportGenerator().generate()

FileSaver().save(report, "report.txt")

ReportEmailSender().send("admin@example.com", report)


# ==========================================================
# SECTION 16: OPEN/CLOSED PRINCIPLE
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 16: OPEN/CLOSED PRINCIPLE")
print("=" * 65)


def total_area(items: List[Shape]) -> float:
    return sum(item.area() for item in items)


print("Total area:", round(total_area([Square(2), Circle(1)]), 2))


# ==========================================================
# SECTION 17: LISKOV SUBSTITUTION PRINCIPLE
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 17: LISKOV SUBSTITUTION")
print("=" * 65)


class Bird(ABC):
    @abstractmethod
    def move(self) -> None:
        pass


class Sparrow(Bird):
    def move(self) -> None:
        print("Sparrow flies.")


class Penguin(Bird):
    def move(self) -> None:
        print("Penguin swims.")


for bird in (Sparrow(), Penguin()):
    bird.move()


# ==========================================================
# SECTION 18: INTERFACE SEGREGATION PRINCIPLE
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 18: INTERFACE SEGREGATION")
print("=" * 65)


class Printer(ABC):
    @abstractmethod
    def print_document(self) -> None:
        pass


class Scanner(ABC):
    @abstractmethod
    def scan_document(self) -> None:
        pass


class SimplePrinter(Printer):
    def print_document(self) -> None:
        print("Printing document...")


SimplePrinter().print_document()


# ==========================================================
# SECTION 19: DEPENDENCY INVERSION PRINCIPLE
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 19: DEPENDENCY INVERSION")
print("=" * 65)


class Notifier(ABC):
    @abstractmethod
    def send(self, message: str) -> None:
        pass


class EmailNotifier(Notifier):
    def send(self, message: str) -> None:
        print("EMAIL:", message)


class SmsNotifier(Notifier):
    def send(self, message: str) -> None:
        print("SMS:", message)


class NotificationService:
    def __init__(self, notifier: Notifier) -> None:
        self.notifier = notifier

    def notify(self, message: str) -> None:
        self.notifier.send(message)


NotificationService(EmailNotifier()).notify("Welcome to Day 18.")
NotificationService(SmsNotifier()).notify("Day 18 completed.")


# ==========================================================
# SECTION 20: FACTORY PATTERN
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 20: FACTORY PATTERN")
print("=" * 65)


class ShapeFactory:
    @staticmethod
    def create(shape_type: str, size: float) -> Shape:
        if shape_type == "square":
            return Square(size)

        if shape_type == "circle":
            return Circle(size)

        raise ValueError(f"Unknown shape: {shape_type}")


factory_shape = ShapeFactory.create("circle", 5)

print("Factory circle area:", round(factory_shape.area(), 2))


# ==========================================================
# SECTION 21: STRATEGY PATTERN
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 21: STRATEGY PATTERN")
print("=" * 65)


class PricingStrategy(ABC):
    @abstractmethod
    def calculate(self, amount: float) -> float:
        pass


class RegularPricing(PricingStrategy):
    def calculate(self, amount: float) -> float:
        return amount


class DiscountPricing(PricingStrategy):
    def calculate(self, amount: float) -> float:
        return amount * 0.9


class Order:
    def __init__(self, amount: float, strategy: PricingStrategy) -> None:
        self.amount = amount
        self.strategy = strategy

    def total(self) -> float:
        return self.strategy.calculate(self.amount)


print("Regular total:", Order(100, RegularPricing()).total())
print("Discounted total:", Order(100, DiscountPricing()).total())


# ==========================================================
# SECTION 22: OBSERVER PATTERN
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 22: OBSERVER PATTERN")
print("=" * 65)


class Subject:
    def __init__(self) -> None:
        self._observers: List[Callable[[float], None]] = []

    def subscribe(self, observer: Callable[[float], None]) -> None:
        self._observers.append(observer)

    def notify(self, value: float) -> None:
        for observer in self._observers:
            observer(value)


def logger_observer(value: float) -> None:
    print("Logged value:", value)


def alert_observer(value: float) -> None:
    if value > 100:
        print("Alert: value too high")


stock = Subject()
stock.subscribe(logger_observer)
stock.subscribe(alert_observer)

stock.notify(80)
stock.notify(150)


# ==========================================================
# SECTION 23: REPOSITORY PATTERN
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 23: REPOSITORY PATTERN")
print("=" * 65)


class EmployeeRepository(ABC):
    @abstractmethod
    def add(self, employee: "Employee") -> None:
        pass

    @abstractmethod
    def list_all(self) -> List["Employee"]:
        pass


class InMemoryEmployeeRepository(EmployeeRepository):
    def __init__(self) -> None:
        self._employees: List["Employee"] = []

    def add(self, employee: "Employee") -> None:
        self._employees.append(employee)

    def list_all(self) -> List["Employee"]:
        return list(self._employees)


# ==========================================================
# SECTION 24: DOMAIN MODEL, SERVICE AND DEPENDENCY INJECTION
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 24: SERVICE AND DEPENDENCY INJECTION")
print("=" * 65)


@dataclass
class Employee:
    employee_id: int
    name: str
    department: str


class EmployeeService:
    def __init__(self, repository: EmployeeRepository) -> None:
        self.repository = repository
        self.logger = logging.getLogger("day18.employee")

    def add(self, name: str, department: str) -> Employee:
        if not name.strip():
            raise ValidationError("Employee name is required.")

        if not department.strip():
            raise ValidationError("Department is required.")

        employee = Employee(
            employee_id=len(self.repository.list_all()) + 1,
            name=name.strip(),
            department=department.strip(),
        )

        self.repository.add(employee)
        self.logger.info("Added employee %s", employee.name)

        return employee

    def list_all(self) -> List[Employee]:
        return self.repository.list_all()


repository = InMemoryEmployeeRepository()
service = EmployeeService(repository)

service.add("Abdulsamad", "AI Engineering")
service.add("Ahmed", "Python Engineering")

for employee in service.list_all():
    print(employee)

try:
    service.add("", "Engineering")
except ValidationError as error:
    print("Rejected:", error)


# ==========================================================
# SECTION 25: UNIT TESTING
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 25: UNIT TESTING")
print("=" * 65)


class TestEmployeeService(unittest.TestCase):
    def setUp(self) -> None:
        self.repository = InMemoryEmployeeRepository()
        self.service = EmployeeService(self.repository)

    def test_add_employee(self) -> None:
        self.service.add("Fatima", "Data Engineering")

        self.assertEqual(len(self.service.list_all()), 1)

    def test_reject_empty_name(self) -> None:
        with self.assertRaises(ValidationError):
            self.service.add("", "Engineering")

    def test_reject_empty_department(self) -> None:
        with self.assertRaises(ValidationError):
            self.service.add("Ahmed", "")


test_result = unittest.TextTestRunner(verbosity=1).run(
    unittest.defaultTestLoader.loadTestsFromTestCase(TestEmployeeService)
)

print("Tests run:", test_result.testsRun)


# ==========================================================
# SECTION 26: PERFORMANCE
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 26: PERFORMANCE")
print("=" * 65)


class Point:
    __slots__ = ("x", "y")

    def __init__(self, x: float, y: float) -> None:
        self.x = x
        self.y = y


@lru_cache(maxsize=128)
def expensive_square(value: int) -> int:
    return value * value


point = Point(2.0, 3.0)

print("Point:", point.x, point.y)
print("Cached square:", expensive_square(12))
print("Cached square again:", expensive_square(12))


# ==========================================================
# SECTION 27: OOP KNOWLEDGE CHECK
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 27: KNOWLEDGE CHECK")
print("=" * 65)


questions = [
    (
        "Why use type hints?",
        "They document contracts and enable static analysis."
    ),
    (
        "Why use default_factory instead of a mutable default?",
        "It gives each instance its own independent value."
    ),
    (
        "When should a dataclass be frozen?",
        "When the object should never change after creation."
    ),
    (
        "What is the purpose of an enum?",
        "To restrict a value to a fixed, named set."
    ),
    (
        "What does a context manager guarantee?",
        "That cleanup runs after the block, even on error."
    ),
    (
        "What is the difference between an iterator and a generator?",
        "A generator produces an iterator using yield."
    ),
    (
        "What is an abstract base class?",
        "A class that defines a contract subclasses must implement."
    ),
    (
        "What is a protocol?",
        "A structural interface based on method shape, not inheritance."
    ),
    (
        "Why prefer composition over inheritance?",
        "It reduces coupling and keeps hierarchies shallow."
    ),
    (
        "What does the Single Responsibility Principle mean?",
        "A class should have one reason to change."
    ),
    (
        "What does dependency injection improve?",
        "Testability, flexibility and explicit dependencies."
    ),
    (
        "Why separate code into layers?",
        "To isolate concerns and make changes local."
    ),
]

for number, (question, answer) in enumerate(questions, 1):
    print(f"\n{number}. {question}")
    print("Answer:", answer)


# ==========================================================
# SECTION 28: FINAL SUMMARY
# ==========================================================

print("\n" + "=" * 65)

print("DAY 18 — ADVANCED OOP LESSON COMPLETED")

print("=" * 65)

print("""
Today we studied:

1. Type Hints
2. Advanced Dataclasses
3. Frozen Dataclasses
4. Enumerations
5. Properties and Validation
6. Special Methods
7. Context Managers
8. Iterators and Generators
9. Abstract Base Classes
10. Protocols
11. Mixins
12. Composition
13. Method Resolution Order
14. Custom Exceptions
15. Logging
16. SOLID Principles
17. Factory Pattern
18. Strategy Pattern
19. Observer Pattern
20. Repository Pattern
21. Dependency Injection
22. Layered Architecture
23. Unit Testing
24. Performance with __slots__ and Caching

NEXT:
DAY 19 — ERROR HANDLING, DEBUGGING
AND ENGINEERING TESTING.
""")

print("=" * 65)
