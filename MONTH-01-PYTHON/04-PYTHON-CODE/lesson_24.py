"""
============================================================
DAY 24 — DECORATORS, CLOSURES AND FUNCTIONAL TOOLING
14-MONTH AI SYSTEMS ENGINEERING PROGRAMME

Topics:
1. First-Class Functions
2. Functions as Arguments and Results
3. Closures and nonlocal
4. Writing Decorators
5. functools.wraps
6. Decorators with Arguments
7. Class-Based Decorators
8. Stacking Decorators
9. Timer, Logger, Retry, Cache, Validation
10. lru_cache
11. partial, reduce, singledispatch
12. Functional Pipelines
13. Testing Decorators

Author: Abdulsamad Mohamed Hussein
============================================================
"""

import functools
import logging
import time
import unittest
from functools import lru_cache, partial, reduce, singledispatch
from typing import Callable


# ==========================================================
# SECTION 1: FIRST-CLASS FUNCTIONS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 1: FIRST-CLASS FUNCTIONS")
print("=" * 65)


def greet(name: str) -> str:
    return f"Hello, {name}"


print("Object:", greet)
print("Call:", greet("Ahmed"))

reference = greet
print("Through a reference:", reference("Fatima"))


# ==========================================================
# SECTION 2: FUNCTIONS AS ARGUMENTS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 2: FUNCTIONS AS ARGUMENTS")
print("=" * 65)


def apply(func: Callable, value):
    return func(value)


print("apply(str.upper):", apply(str.upper, "engineering"))
print("apply(len):", apply(len, "engineering"))


# ==========================================================
# SECTION 3: FUNCTIONS RETURNING FUNCTIONS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 3: FUNCTIONS RETURNING FUNCTIONS")
print("=" * 65)


def make_multiplier(factor: int):
    def multiply(value: int) -> int:
        return value * factor

    return multiply


double = make_multiplier(2)
triple = make_multiplier(3)

print("double(10):", double(10))
print("triple(10):", triple(10))


# ==========================================================
# SECTION 4: CLOSURES
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 4: CLOSURES")
print("=" * 65)


def make_counter():
    count = 0

    def counter() -> int:
        nonlocal count
        count += 1
        return count

    return counter


next_count = make_counter()

print("Counter:", next_count(), next_count(), next_count())


# ==========================================================
# SECTION 5: NONLOCAL
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 5: NONLOCAL")
print("=" * 65)


def outer() -> int:
    value = 10

    def inner() -> None:
        nonlocal value
        value += 5

    inner()
    return value


print("outer():", outer())


# ==========================================================
# SECTION 6: CLOSURE PITFALL — LATE BINDING
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 6: LATE BINDING PITFALL")
print("=" * 65)

broken = [lambda: number for number in range(3)]
print("Broken (late binding):", [func() for func in broken])

fixed = [lambda number=number: number for number in range(3)]
print("Fixed (default argument):", [func() for func in fixed])


# ==========================================================
# SECTION 7: FUNCTION ATTRIBUTES
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 7: FUNCTION ATTRIBUTES")
print("=" * 65)


def process() -> None:
    pass


process.category = "data"
process.version = 1

print("Category:", process.category)
print("Version:", process.version)


# ==========================================================
# SECTION 8: MANUAL WRAPPER
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 8: MANUAL WRAPPER")
print("=" * 65)


def shout(func):
    def wrapper(*args, **kwargs):
        return str(func(*args, **kwargs)).upper()

    return wrapper


loud_greet = shout(greet)

print("Wrapped manually:", loud_greet("Ahmed"))


# ==========================================================
# SECTION 9: THE @ SYNTAX
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 9: THE @ SYNTAX")
print("=" * 65)


@shout
def greet_loud(name: str) -> str:
    return f"Hello, {name}"


print("Using @shout:", greet_loud("Fatima"))


# ==========================================================
# SECTION 10: FUNCTOOLS.WRAPS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 10: FUNCTOOLS.WRAPS")
print("=" * 65)


def logged(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"  [log] calling {func.__name__}")
        return func(*args, **kwargs)

    return wrapper


@logged
def add(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b


print("add(2, 3):", add(2, 3))
print("Preserved name:", add.__name__)
print("Preserved doc:", add.__doc__)


# ==========================================================
# SECTION 11: DECORATORS WITH ARGUMENTS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 11: DECORATORS WITH ARGUMENTS")
print("=" * 65)


def repeat(times: int):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            result = None

            for _ in range(times):
                result = func(*args, **kwargs)

            return result

        return wrapper

    return decorator


@repeat(times=3)
def announce(message: str) -> str:
    print("  ", message)
    return message


print("Last result:", announce("Building AI systems"))


# ==========================================================
# SECTION 12: RETRY DECORATOR
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 12: RETRY DECORATOR")
print("=" * 65)


def retry(attempts: int = 3, delay: float = 0.01):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, attempts + 1):
                try:
                    return func(*args, **kwargs)
                except ConnectionError as error:
                    print(f"  attempt {attempt} failed: {error}")

                    if attempt == attempts:
                        raise

                    time.sleep(delay * attempt)

            raise RuntimeError("Retry loop ended unexpectedly")

        return wrapper

    return decorator


call_state = {"count": 0}


@retry(attempts=3)
def flaky_service() -> str:
    call_state["count"] += 1

    if call_state["count"] < 3:
        raise ConnectionError("Service unavailable")

    return "data received"


print("Retry result:", flaky_service())


# ==========================================================
# SECTION 13: CLASS-BASED DECORATOR
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 13: CLASS-BASED DECORATOR")
print("=" * 65)


class CountCalls:
    def __init__(self, func) -> None:
        functools.update_wrapper(self, func)
        self.func = func
        self.count = 0

    def __call__(self, *args, **kwargs):
        self.count += 1
        return self.func(*args, **kwargs)


@CountCalls
def ping() -> str:
    return "pong"


print("ping:", ping())
print("ping:", ping())
print("Call count:", ping.count)


# ==========================================================
# SECTION 14: STACKING DECORATORS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 14: STACKING DECORATORS")
print("=" * 65)


def decorate_a(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print("  a before")
        result = func(*args, **kwargs)
        print("  a after")
        return result

    return wrapper


def decorate_b(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print("  b before")
        result = func(*args, **kwargs)
        print("  b after")
        return result

    return wrapper


@decorate_a
@decorate_b
def work() -> None:
    print("  working")


work()


# ==========================================================
# SECTION 15: TIMER DECORATOR
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 15: TIMER DECORATOR")
print("=" * 65)


def timed(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"  {func.__name__} took {elapsed:.4f}s")
        return result

    return wrapper


@timed
def slow_task() -> str:
    time.sleep(0.02)
    return "done"


print("Result:", slow_task())


# ==========================================================
# SECTION 16: LOGGER DECORATOR
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 16: LOGGER DECORATOR")
print("=" * 65)

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s %(name)s: %(message)s",
)

logger = logging.getLogger("day24")


def logged_errors(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        logger.info("Calling %s", func.__name__)

        try:
            return func(*args, **kwargs)
        except ValueError:
            logger.exception("Failed %s", func.__name__)
            raise

    return wrapper


@logged_errors
def parse_number(text: str) -> int:
    return int(text)


print("parse_number('42'):", parse_number("42"))

try:
    parse_number("abc")
except ValueError:
    print("Handled parse failure.")


# ==========================================================
# SECTION 17: CACHE DECORATOR
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 17: CACHE DECORATOR")
print("=" * 65)


def cache(func):
    stored = {}

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        key = (args, tuple(sorted(kwargs.items())))

        if key not in stored:
            print("  computing...")
            stored[key] = func(*args, **kwargs)

        return stored[key]

    return wrapper


@cache
def expensive_square(value: int) -> int:
    return value ** 2


print("First call:", expensive_square(12))
print("Second call:", expensive_square(12))


# ==========================================================
# SECTION 18: VALIDATION DECORATOR
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 18: VALIDATION DECORATOR")
print("=" * 65)


def require_positive(func):
    @functools.wraps(func)
    def wrapper(value, *args, **kwargs):
        if value <= 0:
            raise ValueError("Value must be positive")

        return func(value, *args, **kwargs)

    return wrapper


@require_positive
def square_root(value: float) -> float:
    return value ** 0.5


print("square_root(16):", square_root(16))

try:
    square_root(-4)
except ValueError as error:
    print("Rejected:", error)


# ==========================================================
# SECTION 19: LRU_CACHE
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 19: LRU_CACHE")
print("=" * 65)


@lru_cache(maxsize=128)
def fibonacci(n: int) -> int:
    if n < 2:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)


print("fibonacci(30):", fibonacci(30))
print("Cache info:", fibonacci.cache_info())


# ==========================================================
# SECTION 20: PARTIAL
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 20: PARTIAL")
print("=" * 65)


def power(base: int, exponent: int) -> int:
    return base ** exponent


square = partial(power, exponent=2)
cube = partial(power, exponent=3)

print("square(9):", square(9))
print("cube(3):", cube(3))


# ==========================================================
# SECTION 21: REDUCE
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 21: REDUCE")
print("=" * 65)

product_value = reduce(lambda a, b: a * b, [1, 2, 3, 4])

print("Product:", product_value)


# ==========================================================
# SECTION 22: SINGLEDISPATCH
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 22: SINGLEDISPATCH")
print("=" * 65)


@singledispatch
def describe(value) -> str:
    return "Unknown type"


@describe.register
def _(value: int) -> str:
    return f"Integer: {value}"


@describe.register
def _(value: str) -> str:
    return f"Text: {value}"


@describe.register
def _(value: float) -> str:
    return f"Decimal: {value}"


print(describe(42))
print(describe("AI"))
print(describe(3.14))
print(describe([1, 2, 3]))


# ==========================================================
# SECTION 23: FUNCTIONAL PIPELINE
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 23: FUNCTIONAL PIPELINE")
print("=" * 65)


def pipeline(*functions):
    def run(value):
        for function in functions:
            value = function(value)

        return value

    return run


process = pipeline(
    str.strip,
    str.lower,
    lambda value: value.replace(" ", "-"),
)

print("Pipeline:", process("  AI Systems Engineering  "))


# ==========================================================
# SECTION 24: UNIT TESTS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 24: UNIT TESTS")
print("=" * 65)


class TestDecorators(unittest.TestCase):
    def test_shout_changes_result(self) -> None:
        @shout
        def value() -> str:
            return "hello"

        self.assertEqual(value(), "HELLO")

    def test_wraps_preserves_name(self) -> None:
        self.assertEqual(add.__name__, "add")
        self.assertEqual(add.__doc__, "Add two numbers.")

    def test_repeat_calls_multiple_times(self) -> None:
        calls = []

        @repeat(times=4)
        def record() -> int:
            calls.append(1)
            return len(calls)

        self.assertEqual(record(), 4)
        self.assertEqual(len(calls), 4)

    def test_retry_eventually_succeeds(self) -> None:
        state = {"count": 0}

        @retry(attempts=3, delay=0)
        def unstable() -> str:
            state["count"] += 1

            if state["count"] < 2:
                raise ConnectionError("temporary")

            return "ok"

        self.assertEqual(unstable(), "ok")

    def test_cache_computes_once(self) -> None:
        calls = []

        @cache
        def compute(value: int) -> int:
            calls.append(value)
            return value * 2

        self.assertEqual(compute(5), 10)
        self.assertEqual(compute(5), 10)
        self.assertEqual(len(calls), 1)

    def test_require_positive_rejects_negative(self) -> None:
        with self.assertRaises(ValueError):
            square_root(-1)

    def test_count_calls_counts(self) -> None:
        @CountCalls
        def sample() -> str:
            return "value"

        sample()
        sample()

        self.assertEqual(sample.count, 2)

    def test_partial_square(self) -> None:
        self.assertEqual(square(7), 49)

    def test_singledispatch_selects_type(self) -> None:
        self.assertEqual(describe(1), "Integer: 1")
        self.assertEqual(describe("a"), "Text: a")
        self.assertEqual(describe(1.5), "Decimal: 1.5")

    def test_pipeline_composes(self) -> None:
        self.assertEqual(process("  Hello World  "), "hello-world")


result = unittest.TextTestRunner(verbosity=1).run(
    unittest.defaultTestLoader.loadTestsFromTestCase(TestDecorators)
)

print(f"TestDecorators: {result.testsRun} tests, "
      f"failures={len(result.failures)}, errors={len(result.errors)}")


# ==========================================================
# SECTION 25: KNOWLEDGE CHECK
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 25: KNOWLEDGE CHECK")
print("=" * 65)


questions = [
    (
        "Why are functions first-class objects?",
        "They can be stored, passed and returned like any value."
    ),
    (
        "What is a closure?",
        "A function that remembers variables from its enclosing scope."
    ),
    (
        "What does nonlocal change?",
        "It allows modifying a variable in an enclosing scope."
    ),
    (
        "What is a decorator?",
        "A function that takes a function and returns a wrapped function."
    ),
    (
        "Why use functools.wraps?",
        "To preserve the original name, docstring and annotations."
    ),
    (
        "Why do parameterised decorators have three levels?",
        "Factory -> decorator -> wrapper."
    ),
    (
        "How are stacked decorators applied?",
        "Bottom-up: the nearest decorator wraps first."
    ),
    (
        "What is lru_cache?",
        "A built-in memoisation decorator with least-recently-used eviction."
    ),
    (
        "What does partial do?",
        "It fixes some arguments of a function."
    ),
    (
        "What is singledispatch?",
        "Type-based dispatch for a single argument."
    ),
    (
        "When should decorators be avoided?",
        "When they hide logic or make debugging harder."
    ),
]

for number, (question, answer) in enumerate(questions, 1):
    print(f"\n{number}. {question}")
    print("Answer:", answer)


# ==========================================================
# SECTION 26: FINAL SUMMARY
# ==========================================================

print("\n" + "=" * 65)

print("DAY 24 — DECORATORS AND CLOSURES COMPLETED")

print("=" * 65)

print("""
Today we studied:

1. First-Class Functions
2. Functions as Arguments
3. Functions Returning Functions
4. Nested Functions
5. Closures
6. nonlocal
7. Late Binding Pitfalls
8. Function Attributes
9. Manual Wrappers
10. The @ Syntax
11. functools.wraps
12. Decorators with Arguments
13. Class-Based Decorators
14. Stacking Decorators
15. Timer Decorator
16. Logger Decorator
17. Cache Decorator
18. Validation Decorator
19. lru_cache
20. partial
21. reduce
22. singledispatch
23. Functional Pipelines
24. Testing Decorators

NEXT:
DAY 25 — CONCURRENCY, PARALLELISM
AND ASYNCHRONOUS PYTHON.
""")

print("=" * 65)
