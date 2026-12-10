<div align="center">

<img src="https://img.shields.io/badge/AI_SYSTEMS_ENGINEERING-DAY_18-2563EB?style=for-the-badge&logo=python&logoColor=white" />

# 🧩 DAY 18 — ADVANCED OBJECT-ORIENTED PROGRAMMING

### SOFTWARE ENGINEERING · DESIGN PATTERNS · ARCHITECTURE · TESTING

<img src="https://img.shields.io/badge/PYTHON-ADVANCED_OOP-3776AB?style=for-the-badge&logo=python&logoColor=white" />
<img src="https://img.shields.io/badge/SOFTWARE_ENGINEERING-ARCHITECTURE-8B5CF6?style=for-the-badge" />
<img src="https://img.shields.io/badge/MONTH_01-DAY_18-16A34A?style=for-the-badge" />

<br>

**DESIGN WITH INTENT · BUILD WITH STRUCTURE · TEST WITH CONFIDENCE**

*Moving from understanding classes
to engineering maintainable software systems.*

</div>

---

# 📚 TABLE OF CONTENTS

1. Learning Objectives
2. Review — From OOP Basics to Software Engineering
3. What Makes Software "Advanced"
4. Type Hints and Annotations
5. Dataclasses Revisited
6. Field Options and `default_factory`
7. Frozen Dataclasses and Immutability
8. `__post_init__` Validation
9. Enumerations (`Enum`)
10. Properties and Defensive Validation
11. Advanced Special Methods
12. Container and Iteration Protocols
13. Context Managers
14. Iterators vs Generators
15. Abstract Base Classes and Interfaces
16. Structural Typing with `Protocol`
17. Mixins
18. Composition Over Inheritance
19. Multiple Inheritance and MRO
20. Custom Exceptions
21. Logging in Object-Oriented Applications
22. SOLID — Single Responsibility
23. SOLID — Open/Closed
24. SOLID — Liskov Substitution
25. SOLID — Interface Segregation
26. SOLID — Dependency Inversion
27. Design Pattern — Factory
28. Design Pattern — Strategy
29. Design Pattern — Observer
30. Design Pattern — Repository
31. Dependency Injection
32. Layered Architecture
33. Separation of Concerns
34. Package and Project Structure
35. Unit Testing with `unittest`
36. Test Doubles and Mocking
37. Code Quality — PEP 8, Type Checks, Linting
38. Documentation and Docstrings
39. Performance — `__slots__` and Caching
40. Security Considerations
41. Practical Project — Employee Management System
42. Exercises
43. Assessment
44. Revision Notes
45. Connection to AI Engineering
46. Completion Checklist

---

# 01. 🎯 LEARNING OBJECTIVES

Welcome to Day 18.

On Day 17 we learned how to create classes,
objects, inheritance, encapsulation, polymorphism
and abstraction.

Today we move one level higher.

We move from **writing classes** to
**engineering software systems**.

This is the difference between knowing the syntax
of a class and knowing how to design
software that other engineers can read,
test, extend and maintain.

## Learning Outcomes

By the end of this lesson, we should be able to:

- Use type hints to describe class contracts.
- Use dataclasses for clean data models.
- Control object state with validation.
- Use enums instead of loose string values.
- Implement context managers.
- Build iterators and generators.
- Define interfaces with abstract base classes.
- Apply structural typing with protocols.
- Use mixins for shared behaviour.
- Prefer composition over inheritance.
- Understand multiple inheritance and MRO.
- Design custom exception hierarchies.
- Add professional logging.
- Apply all five SOLID principles.
- Implement common design patterns.
- Structure code in layers.
- Write unit tests.
- Document and package a project.

## Engineering Objectives

The objective is not to memorise patterns.

The objective is to develop the judgement to decide
**where code belongs**, **what should be abstracted**,
and **how to keep a codebase changeable**.

A professional Python application should be:

- Readable.
- Testable.
- Extensible.
- Predictable.
- Documented.
- Safe to modify.

---

# 02. 🔁 REVIEW — FROM OOP BASICS TO SOFTWARE ENGINEERING

Day 17 gave us the building blocks.

| Day 17 Concept | What It Gives Us |
|---|---|
| Classes | Blueprints for objects |
| Objects | Instances holding state |
| `__init__` | Controlled initialisation |
| Attributes | Object data |
| Methods | Object behaviour |
| Encapsulation | Controlled access |
| Inheritance | Code reuse through hierarchy |
| Polymorphism | One interface, many forms |
| Abstraction | Hide implementation details |
| Composition | Objects built from objects |

Day 18 asks a different question.

Instead of:

"How do I write a class?"

We ask:

"Should this be a class at all?"

"Which module should own this behaviour?"

"How will this be tested?"

"What happens when requirements change?"

This shift — from syntax to design — is what makes
someone an engineer rather than only a programmer.

---

# 03. 🧠 WHAT MAKES SOFTWARE "ADVANCED"

Advanced software is not defined by how many
classes it contains.

It is defined by how well it handles change.

The following characteristics separate
a script from an engineered system.

| Characteristic | Meaning |
|---|---|
| Clarity | Code communicates intent |
| Low coupling | Components depend on abstractions |
| High cohesion | Related behaviour stays together |
| Testability | Behaviour can be verified in isolation |
| Reusability | Components serve more than one purpose |
| Extensibility | New features require few changes |
| Predictability | The same input produces the same result |
| Observability | Problems can be traced and logged |
| Safety | Invalid states are prevented early |

## The Cost of Bad Design

A poorly designed system is not one that fails today.

It is one that becomes expensive to change tomorrow.

Common warning signs:

- One function doing everything.
- Deep inheritance trees.
- Hidden global state.
- Copy-and-paste logic.
- No tests.
- No type hints.
- Everything depending on everything.

Advanced OOP is about eliminating these signs.

---

# 04. 🏷️ TYPE HINTS AND ANNOTATIONS

Type hints describe what values a function
or attribute is expected to hold.

Python does not enforce them at runtime,
but they act as documentation, support
editor tooling, and enable static analysis.

## Function Annotations

```python
def calculate_average(numbers: list[float]) -> float:
    return sum(numbers) / len(numbers)
```

The annotation says:

- `numbers` is a list of floats.
- The function returns a float.

## Attribute Annotations

```python
class Course:
    title: str
    duration_months: int

    def __init__(self, title: str, duration_months: int) -> None:
        self.title = title
        self.duration_months = duration_months
```

## Optional and Union

```python
from typing import Optional

def find_student(student_id: int) -> Optional[str]:
    ...
```

`Optional[str]` means "a string or `None`".

## Why Type Hints Matter for AI Systems

AI systems connect many components:

- Data loaders.
- Preprocessors.
- Models.
- Retrievers.
- API clients.
- Evaluators.

Type hints make the contract between these
components explicit, which reduces integration bugs.

---

# 05. 🧱 DATACLASSES REVISITED

A dataclass automatically generates
`__init__`, `__repr__` and `__eq__`
for data-focused classes.

```python
from dataclasses import dataclass

@dataclass
class Student:
    student_id: int
    name: str
    course: str
```

Usage:

```python
student = Student(1, "Ahmed", "Artificial Intelligence")

print(student)
```

Output:

```text
Student(student_id=1, name='Ahmed', course='Artificial Intelligence')
```

## When to Use a Dataclass

Use a dataclass when a class mainly stores data.

Examples:

- Records.
- Configuration objects.
- Request and response models.
- Dataset metadata.
- Evaluation results.

Do not force behaviour-heavy classes
into dataclasses.

---

# 06. ⚙️ FIELD OPTIONS AND `default_factory`

Mutable defaults are dangerous.

This is wrong:

```python
from dataclasses import dataclass

@dataclass
class Team:
    members: list[str] = []   # avoid this
```

All instances may share the same list.

The correct approach uses `field` and `default_factory`.

```python
from dataclasses import dataclass, field

@dataclass
class Team:
    name: str
    members: list[str] = field(default_factory=list)
```

Now every `Team` receives its own list.

## Useful Field Options

| Option | Purpose |
|---|---|
| `default` | Simple default value |
| `default_factory` | Factory for mutable defaults |
| `repr` | Include or hide in repr |
| `compare` | Include or exclude from equality |
| `init` | Include or exclude from constructor |

---

# 07. 🧊 FROZEN DATACLASSES AND IMMUTABILITY

A frozen dataclass cannot be modified after creation.

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class ModelConfig:
    model_name: str
    learning_rate: float
    batch_size: int
```

Attempting to change a value raises an error:

```python
config = ModelConfig("resnet", 0.001, 32)
config.learning_rate = 0.01  # raises FrozenInstanceError
```

## Why Immutability Helps

- Prevents accidental changes.
- Makes objects safe to share.
- Makes reasoning simpler.
- Works well for configuration.

---

# 08. ✅ `__post_init__` VALIDATION

`__post_init__` runs after the generated constructor.

It is the right place for validation.

```python
from dataclasses import dataclass

@dataclass
class Account:
    owner: str
    balance: float = 0.0

    def __post_init__(self) -> None:
        if not self.owner.strip():
            raise ValueError("Owner name is required.")

        if self.balance < 0:
            raise ValueError("Balance cannot be negative.")
```

This guarantees an object is never created
in an invalid state.

---

# 09. 🔢 ENUMERATIONS (`Enum`)

An enum defines a fixed set of named values.

Instead of loose strings:

```python
status = "active"
```

We use a controlled type:

```python
from enum import Enum

class OrderStatus(Enum):
    PENDING = "pending"
    PAID = "paid"
    SHIPPED = "shipped"
    CANCELLED = "cancelled"
```

## Benefits

- Prevents typos.
- Limits valid values.
- Improves readability.
- Works with type checkers.

## Using Enums

```python
order_status = OrderStatus.PAID

print(order_status.name)
print(order_status.value)
```

Enums are especially useful for things like
model states, task statuses and pipeline stages.

---

# 10. 🛡️ PROPERTIES AND DEFENSIVE VALIDATION

Properties let us intercept attribute access
with methods.

```python
class Temperature:
    def __init__(self, celsius: float) -> None:
        self.celsius = celsius

    @property
    def celsius(self) -> float:
        return self._celsius

    @celsius.setter
    def celsius(self, value: float) -> None:
        if value < -273.15:
            raise ValueError("Below absolute zero.")

        self._celsius = value
```

## Why Use Properties

- Validate incoming values.
- Compute values on demand.
- Keep a clean public interface.
- Change internals without breaking callers.

---

# 11. ✨ ADVANCED SPECIAL METHODS

Special methods let our objects integrate
with Python syntax.

| Method | Enables |
|---|---|
| `__len__` | `len(obj)` |
| `__getitem__` | `obj[index]` |
| `__iter__` | `for item in obj` |
| `__contains__` | `item in obj` |
| `__add__` | `obj + other` |
| `__eq__` | `obj == other` |
| `__str__` | readable text |
| `__repr__` | developer representation |

These methods make custom objects feel native.

---

# 12. 📦 CONTAINER AND ITERATION PROTOCOLS

A custom collection should behave like a collection.

```python
class Playlist:
    def __init__(self, songs: list[str]) -> None:
        self._songs = list(songs)

    def __len__(self) -> int:
        return len(self._songs)

    def __getitem__(self, index: int) -> str:
        return self._songs[index]

    def __iter__(self):
        return iter(self._songs)
```

Now the object supports:

```python
playlist = Playlist(["Song A", "Song B"])

print(len(playlist))

print(playlist[0])

for song in playlist:
    print(song)
```

This is protocol-based design.

---

# 13. 🚪 CONTEXT MANAGERS

A context manager manages setup and cleanup.

The classic example is a file:

```python
with open("data.txt", "r", encoding="utf-8") as file:
    content = file.read()
```

We can build our own using `__enter__` and `__exit__`.

```python
import time

class Timer:
    def __enter__(self):
        self.start = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.elapsed = time.perf_counter() - self.start
        print(f"Elapsed: {self.elapsed:.4f} seconds")
        return False
```

Usage:

```python
with Timer():
    process_data()
```

Context managers are used for:

- Files.
- Database connections.
- Locks.
- Temporary resources.
- Instrumentation.

---

# 14. 🔄 ITERATORS VS GENERATORS

## Iterator

An iterator implements `__iter__` and `__next__`.

```python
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
```

## Generator

A generator produces values lazily using `yield`.

```python
def countdown(start: int):
    while start > 0:
        yield start
        start -= 1
```

## Why Lazy Iteration Matters

Generators avoid building entire lists in memory.

This is essential when working with:

- Large datasets.
- Streaming data.
- Batches for machine learning.
- API pagination.

---

# 15. 🧭 ABSTRACT BASE CLASSES AND INTERFACES

An abstract base class defines a contract.

Subclasses must implement its abstract methods.

```python
from abc import ABC, abstractmethod

class PaymentProcessor(ABC):
    @abstractmethod
    def process(self, amount: float) -> bool:
        pass
```

## Implementing the Contract

```python
class CardProcessor(PaymentProcessor):
    def process(self, amount: float) -> bool:
        print(f"Processing card payment: {amount}")
        return True
```

Attempting to instantiate `PaymentProcessor`
directly raises an error.

Abstract classes are useful when several
implementations must share a guarantee.

---

# 16. 🦆 STRUCTURAL TYPING WITH `Protocol`

Python supports duck typing.

A `Protocol` formalises it.

```python
from typing import Protocol

class Drawable(Protocol):
    def draw(self) -> str:
        ...
```

Any object with a `draw` method satisfies it,
even without inheriting from `Drawable`.

This is useful when:

- Working with third-party objects.
- Avoiding tight inheritance.
- Designing flexible interfaces.

Protocols support type checking without
requiring inheritance.

---

# 17. 🧬 MIXINS

A mixin is a small class that adds a specific
behaviour to another class.

```python
class TimestampMixin:
    def created_at(self) -> str:
        from datetime import datetime
        return datetime.now().isoformat()
```

Usage:

```python
class Article(TimestampMixin):
    def __init__(self, title: str) -> None:
        self.title = title
```

Mixins should:

- Be small.
- Have a single purpose.
- Avoid requiring complex state.
- Not replace clear composition when composition is better.

---

# 18. 🧱 COMPOSITION OVER INHERITANCE

Inheritance answers "is a".

Composition answers "has a".

Often "has a" is the safer design.

## Inheritance Example

```python
class Engine:
    def start(self) -> None:
        print("Engine started.")

class Car(Engine):
    pass
```

But a car is not an engine.

## Composition Example

```python
class Car:
    def __init__(self, engine: Engine) -> None:
        self.engine = engine

    def start(self) -> None:
        self.engine.start()
```

Composition is preferred when:

- Behaviour is pluggable.
- Parts can be replaced.
- Inheritance would create deep trees.

---

# 19. 🌳 MULTIPLE INHERITANCE AND MRO

Python allows a class to inherit from several classes.

```python
class Camera:
    def capture(self) -> None:
        print("Photo captured.")

class Phone:
    def call(self) -> None:
        print("Calling...")

class Smartphone(Camera, Phone):
    pass
```

`Smartphone` gains both behaviours.

## Method Resolution Order

MRO defines the order Python searches for methods.

```python
print(Smartphone.mro())
```

Rules to remember:

- Python uses the C3 linearisation algorithm.
- The class itself is searched first.
- Then parents, following the declared order.
- `super()` follows the MRO, not just the direct parent.

Multiple inheritance should be used carefully.
Prefer mixins for small, focused behaviour.

---

# 20. 🚨 CUSTOM EXCEPTIONS

Custom exceptions make error handling meaningful.

```python
class ApplicationError(Exception):
    """Base class for application errors."""

class ValidationError(ApplicationError):
    """Raised when input is invalid."""

class NotFoundError(ApplicationError):
    """Raised when a record is missing."""
```

## Raising Them

```python
def get_student(student_id: int) -> str:
    if student_id <= 0:
        raise ValidationError("Student ID must be positive.")

    raise NotFoundError("Student not found.")
```

## Why a Hierarchy Helps

- Callers can catch specific errors.
- Shared behaviour lives in one base class.
- Logging can classify failures.
- APIs can map errors to status codes.

---

# 21. 📝 LOGGING IN OBJECT-ORIENTED APPLICATIONS

`print` is for learning.

`logging` is for engineering.

```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
)

logger = logging.getLogger(__name__)
```

## Using a Logger in a Class

```python
class PaymentService:
    def __init__(self) -> None:
        self.logger = logging.getLogger(__name__)

    def pay(self, amount: float) -> None:
        self.logger.info("Processing payment of %s", amount)
```

## Logging Levels

| Level | Purpose |
|---|---|
| DEBUG | Detailed diagnostics |
| INFO | Normal events |
| WARNING | Unexpected but recoverable |
| ERROR | Operation failed |
| CRITICAL | System-level failure |

Logging makes behaviour observable,
which is essential for production AI systems.

---

# 22. 🧱 SOLID — SINGLE RESPONSIBILITY PRINCIPLE

A class should have one reason to change.

## Violation

```python
class Report:
    def generate(self) -> str:
        return "report data"

    def save_to_file(self, path: str) -> None:
        with open(path, "w", encoding="utf-8") as file:
            file.write(self.generate())

    def send_email(self, address: str) -> None:
        print(f"Sending report to {address}")
```

This class does three jobs.

## Corrected

```python
class ReportGenerator:
    def generate(self) -> str:
        return "report data"

class FileSaver:
    def save(self, content: str, path: str) -> None:
        with open(path, "w", encoding="utf-8") as file:
            file.write(content)

class EmailSender:
    def send(self, address: str, content: str) -> None:
        print(f"Sending report to {address}")
```

Each class has a single responsibility.

---

# 23. 🧱 SOLID — OPEN/CLOSED PRINCIPLE

Software should be open for extension
but closed for modification.

## Violation

```python
def area(shape_type: str, size: float) -> float:
    if shape_type == "square":
        return size * size
    if shape_type == "circle":
        return 3.14159 * size * size
    raise ValueError("Unknown shape")
```

Adding a shape requires editing this function.

## Corrected

```python
from abc import ABC, abstractmethod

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
        return 3.14159 * self.radius * self.radius
```

New shapes are added by creating new classes,
not by modifying existing code.

---

# 24. 🧱 SOLID — LISKOV SUBSTITUTION PRINCIPLE

Subclasses must be usable wherever
their parent is expected, without breaking behaviour.

If code works with `Bird`, it should work
with any subclass of `Bird`.

## Violation

```python
class Bird:
    def fly(self) -> None:
        print("Flying")

class Penguin(Bird):
    def fly(self) -> None:
        raise NotImplementedError("Penguins cannot fly")
```

A caller expecting every `Bird` to fly breaks.

## Corrected

```python
class Bird(ABC):
    @abstractmethod
    def move(self) -> None:
        pass

class Sparrow(Bird):
    def move(self) -> None:
        print("Flying")

class Penguin(Bird):
    def move(self) -> None:
        print("Swimming")
```

The shared contract reflects real behaviour.

---

# 25. 🧱 SOLID — INTERFACE SEGREGATION PRINCIPLE

Clients should not depend on methods they do not use.

## Violation

```python
class Machine(ABC):
    @abstractmethod
    def print_document(self) -> None:
        pass

    @abstractmethod
    def scan_document(self) -> None:
        pass
```

A simple printer would be forced to implement `scan_document`.

## Corrected

```python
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
        print("Printing")
```

Small focused interfaces are easier to implement.

---

# 26. 🧱 SOLID — DEPENDENCY INVERSION PRINCIPLE

High-level modules should depend on abstractions,
not on concrete implementations.

## Violation

```python
class EmailNotifier:
    def send(self, message: str) -> None:
        print("EMAIL:", message)

class NotificationService:
    def __init__(self) -> None:
        self.notifier = EmailNotifier()
```

`NotificationService` is locked to email.

## Corrected

```python
class Notifier(ABC):
    @abstractmethod
    def send(self, message: str) -> None:
        pass

class EmailNotifier(Notifier):
    def send(self, message: str) -> None:
        print("EMAIL:", message)

class NotificationService:
    def __init__(self, notifier: Notifier) -> None:
        self.notifier = notifier
```

Now any notifier can be injected.

---

# 27. 🏭 DESIGN PATTERN — FACTORY

A factory creates objects without exposing
the creation logic to the caller.

```python
class ShapeFactory:
    @staticmethod
    def create(shape_type: str, size: float) -> Shape:
        if shape_type == "square":
            return Square(size)

        if shape_type == "circle":
            return Circle(size)

        raise ValueError(f"Unknown shape: {shape_type}")
```

Usage:

```python
shape = ShapeFactory.create("circle", 5)
print(shape.area())
```

Factories are useful when:

- Object creation is complex.
- The exact class is chosen at runtime.
- Creation should be centralised.

---

# 28. 🎯 DESIGN PATTERN — STRATEGY

Strategy makes algorithms interchangeable.

```python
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
```

Strategy is used when:

- Behaviour varies by context.
- We want to avoid long `if/elif` chains.
- Algorithms should be testable independently.

---

# 29. 👀 DESIGN PATTERN — OBSERVER

Observer notifies multiple objects when state changes.

```python
class Subject:
    def __init__(self) -> None:
        self._observers = []

    def subscribe(self, observer) -> None:
        self._observers.append(observer)

    def notify(self, value: float) -> None:
        for observer in self._observers:
            observer.update(value)

class Logger:
    def update(self, value: float) -> None:
        print("Logged value:", value)

class Alert:
    def update(self, value: float) -> None:
        if value > 100:
            print("Alert: value too high")
```

Observer is used in:

- Event systems.
- Monitoring.
- UI updates.
- Model training callbacks.

---

# 30. 🗄️ DESIGN PATTERN — REPOSITORY

A repository separates data access from business logic.

```python
class EmployeeRepository(ABC):
    @abstractmethod
    def add(self, employee: "Employee") -> None:
        pass

    @abstractmethod
    def list_all(self) -> list["Employee"]:
        pass
```

## In-Memory Implementation

```python
class InMemoryEmployeeRepository(EmployeeRepository):
    def __init__(self) -> None:
        self._employees = []

    def add(self, employee: "Employee") -> None:
        self._employees.append(employee)

    def list_all(self) -> list["Employee"]:
        return list(self._employees)
```

This makes it easy to swap in a database later.

---

# 31. 💉 DEPENDENCY INJECTION

Dependency injection means passing dependencies
in from outside instead of creating them inside.

## Without Injection

```python
class EmployeeService:
    def __init__(self) -> None:
        self.repository = InMemoryEmployeeRepository()
```

## With Injection

```python
class EmployeeService:
    def __init__(self, repository: EmployeeRepository) -> None:
        self.repository = repository
```

## Benefits

- Easier testing.
- Easier replacement.
- Clearer dependencies.
- Less hidden coupling.

---

# 32. 🏛️ LAYERED ARCHITECTURE

A maintainable application separates concerns into layers.

```text
┌──────────────────────────────┐
│        Presentation          │  CLI, API, UI
├──────────────────────────────┤
│         Application          │  Services, use cases
├──────────────────────────────┤
│           Domain             │  Models, business rules
├──────────────────────────────┤
│        Infrastructure        │  Database, APIs, files
└──────────────────────────────┘
```

## Layer Responsibilities

| Layer | Responsibility |
|---|---|
| Presentation | Receive input and display output |
| Application | Coordinate use cases |
| Domain | Represent core rules and data |
| Infrastructure | Communicate with external systems |

## Rules

- Presentation should not contain business rules.
- Domain should not know about HTTP or SQL.
- Infrastructure should be replaceable.
- Dependencies should point inward, not outward.

---

# 33. ✂️ SEPARATION OF CONCERNS

Each part of the system should handle one concern.

Concerns include:

- Input validation.
- Business rules.
- Data access.
- Logging.
- Error handling.
- Presentation.

Mixing these concerns makes code hard to test
and hard to change.

When concerns are separated:

- Bugs are easier to locate.
- Tests are simpler.
- Changes stay local.
- Reuse becomes possible.

---

# 34. 📁 PACKAGE AND PROJECT STRUCTURE

A clean structure makes a project understandable.

```text
employee_system/
│
├── app/
│   ├── __init__.py
│   ├── models.py
│   ├── repositories.py
│   ├── services.py
│   ├── exceptions.py
│   └── main.py
│
├── tests/
│   ├── __init__.py
│   └── test_services.py
│
├── requirements.txt
└── README.md
```

## Guidelines

- Group related modules.
- Keep names meaningful.
- Separate application code from tests.
- Provide a clear entry point.
- Document the structure.

---

# 35. 🧪 UNIT TESTING WITH `unittest`

A unit test checks one behaviour in isolation.

```python
import unittest

class TestEmployeeService(unittest.TestCase):
    def setUp(self) -> None:
        self.repository = InMemoryEmployeeRepository()
        self.service = EmployeeService(self.repository)

    def test_add_employee(self) -> None:
        self.service.add("Ahmed", "Engineering")
        self.assertEqual(len(self.repository.list_all()), 1)

    def test_reject_empty_name(self) -> None:
        with self.assertRaises(ValidationError):
            self.service.add("", "Engineering")
```

## Running Tests

```bash
python -m unittest discover -s tests
```

## Testing Principles

- One behaviour per test.
- Clear test names.
- Independent tests.
- Deterministic results.
- Fast execution.

---

# 36. 🎭 TEST DOUBLES AND MOCKING

Sometimes real dependencies are slow,
unavailable or unpredictable.

A test double replaces them during testing.

Common doubles:

| Double | Purpose |
|---|---|
| Stub | Returns fixed values |
| Fake | Simplified working implementation |
| Mock | Records calls for verification |
| Spy | Wraps a real object and records usage |

## Example Stub

```python
class StubRepository:
    def list_all(self):
        return ["sample"]
```

Using doubles keeps tests focused on
the behaviour under test.

---

# 37. 🧹 CODE QUALITY — PEP 8, TYPE CHECKS, LINTING

Professional code follows consistent standards.

## PEP 8 Highlights

- Four-space indentation.
- Meaningful variable names.
- Functions should do one thing.
- Keep lines reasonably short.
- Separate imports from logic.

## Recommended Tools

| Tool | Purpose |
|---|---|
| `black` | Automatic formatting |
| `flake8` | Style and error checks |
| `mypy` | Static type checking |
| `isort` | Import ordering |
| `pytest` | Advanced testing |

## Example Commands

```bash
black .
flake8 .
mypy app
pytest
```

Automated checks reduce review effort
and catch mistakes early.

---

# 38. 📖 DOCUMENTATION AND DOCSTRINGS

Code should explain itself where possible,
and be documented where necessary.

```python
class EmployeeService:
    """Coordinates employee-related use cases."""

    def add(self, name: str, department: str) -> None:
        """Add a new employee after validation.

        Args:
            name: Employee full name.
            department: Department name.

        Raises:
            ValidationError: If the name or department is empty.
        """
```

## Documentation Principles

- Document intent, not obvious syntax.
- Explain why a design exists.
- Keep docstrings accurate.
- Update documentation with code.
- Provide a README for every project.

---

# 39. ⚡ PERFORMANCE — `__slots__` AND CACHING

Performance should be measured before optimisation.

## `__slots__`

`__slots__` prevents arbitrary attribute creation
and can reduce memory usage.

```python
class Point:
    __slots__ = ("x", "y")

    def __init__(self, x: float, y: float) -> None:
        self.x = x
        self.y = y
```

Use when:

- Objects are created in large numbers.
- Attributes are fixed.
- Memory matters.

## Caching

```python
from functools import lru_cache

@lru_cache(maxsize=128)
def expensive_calculation(value: int) -> int:
    ...
```

Caching trades memory for speed.

---

# 40. 🔐 SECURITY CONSIDERATIONS

Security is an engineering responsibility.

## Principles

- Never hard-code secrets.
- Validate all external input.
- Use parameterised SQL queries.
- Avoid `eval` and `exec` on untrusted data.
- Apply least privilege.
- Log errors without leaking sensitive data.
- Keep dependencies updated.

## Example — Unsafe SQL

```python
query = f"SELECT * FROM users WHERE name = '{name}'"
```

## Example — Safe SQL

```python
cursor.execute(
    "SELECT * FROM users WHERE name = ?",
    (name,),
)
```

Security belongs in the design,
not only in review.

---

# 41. 🏗️ PRACTICAL PROJECT — EMPLOYEE MANAGEMENT SYSTEM

## Project Goal

Build a small but structured employee management
system that demonstrates advanced OOP and software
engineering principles.

## Features

1. Add employees.
2. List employees.
3. Validate input.
4. Use a repository layer.
5. Use a service layer.
6. Raise custom exceptions.
7. Log important events.
8. Include unit tests.

## Suggested Structure

```text
employee_system/
├── app/
│   ├── models.py
│   ├── exceptions.py
│   ├── repositories.py
│   ├── services.py
│   └── main.py
└── tests/
    └── test_services.py
```

## Engineering Requirements

- No business rules in the CLI.
- No SQL in the service layer.
- Dependencies injected through constructors.
- Tests for valid and invalid cases.
- Meaningful commit messages.

---

# 42. 🏋️ EXERCISES

## Exercise 1 — Type Hints

Add complete type hints to a class
from your Day 17 code.

## Exercise 2 — Dataclasses

Convert a plain data class into a dataclass
with validation in `__post_init__`.

## Exercise 3 — Enums

Replace string statuses with an enum
in an existing project.

## Exercise 4 — Context Manager

Write a context manager that measures
the time taken by a block of code.

## Exercise 5 — Generators

Write a generator that yields batches
of records from a list.

## Exercise 6 — Interfaces

Create an abstract base class and two
implementations for a notification system.

## Exercise 7 — SOLID

Refactor a class with multiple responsibilities
into several focused classes.

## Exercise 8 — Design Pattern

Implement a `Factory` for creating
different shape objects.

## Exercise 9 — Testing

Write unit tests for a service that
validates and stores records.

## Exercise 10 — Documentation

Document a module with docstrings
and a short README.

---

# 43. 📊 ASSESSMENT

Answer the following.

1. What problem do type hints solve?
2. Why are mutable default arguments dangerous?
3. When should a dataclass be frozen?
4. Why are enums better than loose strings?
5. What is the difference between an iterator and a generator?
6. What does a context manager guarantee?
7. Why are abstract base classes useful?
8. How does a protocol differ from an abstract class?
9. What is a mixin?
10. Why prefer composition over inheritance?
11. State all five SOLID principles.
12. What is the purpose of a repository?
13. What is dependency injection?
14. Why should tests be independent?
15. How does layered architecture improve maintainability?

## Self-Assessment

| Skill | Rating (1–10) |
|---|---|
| Type hints | |
| Dataclasses | |
| Enums | |
| Context managers | |
| Interfaces and protocols | |
| SOLID principles | |
| Design patterns | |
| Architecture | |
| Testing | |

---

# 44. 📝 REVISION NOTES

## Key Ideas

- Advanced OOP is about design, not syntax.
- Prefer clarity over cleverness.
- Depend on abstractions, not concrete classes.
- Validate early and fail clearly.
- Separate concerns into layers.
- Test behaviour, not implementation details.
- Document decisions.
- Keep components replaceable.

## Quick Reference

```text
Dataclass        → clean data model
Frozen dataclass → immutable record
Enum             → fixed set of values
Property         → controlled attribute access
ABC              → formal interface
Protocol         → structural interface
Mixin            → small reusable behaviour
Repository       → data access boundary
Factory          → centralised creation
Strategy         → interchangeable algorithms
Observer         → event notification
Injection        → external dependencies
```

---

# 45. 🤖 CONNECTION TO AI ENGINEERING

Advanced OOP is the foundation of AI system design.

| Engineering Concept | AI Application |
|---|---|
| Dataclasses | Dataset and evaluation records |
| Enums | Model states and task statuses |
| Context managers | Model loading and resource cleanup |
| Generators | Streaming and batching data |
| Interfaces | Model and retriever abstractions |
| Protocols | Swappable providers |
| Repository | Data access for training pipelines |
| Strategy | Different model configurations |
| Observer | Training callbacks and monitoring |
| Dependency injection | Swapping models, embeddings and clients |
| Layered architecture | Separation of data, model and API code |

A production AI system is not a single script.

It is a set of well-designed components
connected through clear contracts.

The principles in this lesson make those
components readable, testable and replaceable.

---

# 46. ✅ COMPLETION CHECKLIST

- [ ] I can add type hints to classes and functions.
- [ ] I can build dataclasses with validation.
- [ ] I understand frozen dataclasses and immutability.
- [ ] I can use enums for fixed value sets.
- [ ] I can write properties with validation.
- [ ] I can implement container special methods.
- [ ] I can write a context manager.
- [ ] I can write iterators and generators.
- [ ] I can define abstract base classes.
- [ ] I can use protocols for structural typing.
- [ ] I understand mixins.
- [ ] I prefer composition where appropriate.
- [ ] I understand MRO.
- [ ] I can design custom exceptions.
- [ ] I can add logging to a class.
- [ ] I can apply all five SOLID principles.
- [ ] I can implement factory, strategy, observer and repository patterns.
- [ ] I understand dependency injection.
- [ ] I can structure code in layers.
- [ ] I can write unit tests.
- [ ] I have built the practical project.

---

<div align="center">

# LEARN. DESIGN. BUILD. TEST. DOCUMENT. IMPROVE.

### Day 18 — Advanced Object-Oriented Programming

*Well-designed code is not written once.
It is written to be changed with confidence.*

</div>
