"""
============================================================
DAY 23 — ITERATORS, GENERATORS AND EFFICIENT PROCESSING
14-MONTH AI SYSTEMS ENGINEERING PROGRAMME

Topics:
1. Iterables and Iterators
2. The Iteration Protocol
3. Custom Iterators
4. Generator Functions
5. Lazy Evaluation
6. Generator Expressions
7. Infinite Generators
8. yield from
9. send / close
10. Generator Pipelines
11. Batching
12. Streaming Files
13. itertools
14. functools
15. map / filter / zip
16. Testing

Author: Abdulsamad Mohamed Hussein
============================================================
"""

import sys
import tempfile
import time
import unittest
from functools import lru_cache, partial, reduce
from itertools import (
    accumulate,
    chain,
    combinations,
    count,
    dropwhile,
    groupby,
    islice,
    permutations,
    product,
    takewhile,
)
from pathlib import Path
from typing import Iterable, Iterator, List


# ==========================================================
# SECTION 1: ITERABLES AND ITERATORS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 1: ITERABLES AND ITERATORS")
print("=" * 65)

numbers = [10, 20, 30]

iterator = iter(numbers)

print("Iterable:", numbers)
print("Iterator:", iterator)
print("First value:", next(iterator))
print("Second value:", next(iterator))
print("Third value:", next(iterator))

try:
    next(iterator)
except StopIteration:
    print("Iteration finished (StopIteration).")


# ==========================================================
# SECTION 2: CUSTOM ITERATOR
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 2: CUSTOM ITERATOR")
print("=" * 65)


class Countdown:
    def __init__(self, start: int) -> None:
        self.current = start

    def __iter__(self) -> "Countdown":
        return self

    def __next__(self) -> int:
        if self.current <= 0:
            raise StopIteration

        value = self.current
        self.current -= 1
        return value


print("Countdown(5):", list(Countdown(5)))

consumed = Countdown(2)
print("First pass:", list(consumed))
print("Second pass:", list(consumed))


# ==========================================================
# SECTION 3: GENERATOR FUNCTIONS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 3: GENERATOR FUNCTIONS")
print("=" * 65)


def count_up_to(limit: int) -> Iterator[int]:
    for number in range(1, limit + 1):
        yield number


print("count_up_to(5):", list(count_up_to(5)))
print("Generator object:", count_up_to(3))


# ==========================================================
# SECTION 4: LAZY EVALUATION
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 4: LAZY EVALUATION")
print("=" * 65)


def noisy_generator() -> Iterator[int]:
    print("  [generator started]")

    for number in range(3):
        print(f"  [yielding {number}]")
        yield number


print("Creating generator...")
lazy = noisy_generator()
print("Generator created. No code has run yet.")

print("Requesting first value:")
print("Received:", next(lazy))

print("Requesting remaining values:")
print("Received:", list(lazy))


# ==========================================================
# SECTION 5: GENERATOR EXPRESSIONS AND MEMORY
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 5: GENERATOR EXPRESSIONS AND MEMORY")
print("=" * 65)

size = 100_000

list_values = [number for number in range(size)]
generator_values = (number for number in range(size))

print("List size in bytes:", sys.getsizeof(list_values))
print("Generator size in bytes:", sys.getsizeof(generator_values))
print("Memory ratio:", round(sys.getsizeof(list_values) / sys.getsizeof(generator_values), 1), "x")


# ==========================================================
# SECTION 6: INFINITE GENERATORS AND ISLICE
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 6: INFINITE GENERATORS")
print("=" * 65)


def naturals() -> Iterator[int]:
    number = 0

    while True:
        yield number
        number += 1


print("First 10 naturals:", list(islice(naturals(), 10)))
print("count(100, 10) first 5:", list(islice(count(100, 10), 5)))


# ==========================================================
# SECTION 7: YIELD FROM
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 7: YIELD FROM")
print("=" * 65)


def combined() -> Iterator[int]:
    yield from [1, 2]
    yield from (3, 4)
    yield from range(5, 7)


print("combined():", list(combined()))


def flatten(nested: Iterable[Iterable[int]]) -> Iterator[int]:
    for group in nested:
        yield from group


print("flatten():", list(flatten([[1, 2], [3], [4, 5]])))


# ==========================================================
# SECTION 8: SEND AND CLOSE
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 8: SEND AND CLOSE")
print("=" * 65)


def accumulator() -> Iterator[int]:
    total = 0

    while True:
        value = yield total

        if value is None:
            break

        total += value


coroutine = accumulator()
next(coroutine)

print("send(5):", coroutine.send(5))
print("send(10):", coroutine.send(10))
print("send(0):", coroutine.send(0))

coroutine.close()
print("Coroutine closed.")


def safe_generator() -> Iterator[int]:
    try:
        yield 1
        yield 2
    finally:
        print("  [cleanup ran]")


print("Closing a generator early:")
early = safe_generator()
print("Received:", next(early))
early.close()


# ==========================================================
# SECTION 9: GENERATOR PIPELINES
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 9: GENERATOR PIPELINES")
print("=" * 65)


def only_even(values: Iterable[int]) -> Iterator[int]:
    for value in values:
        if value % 2 == 0:
            yield value


def squared(values: Iterable[int]) -> Iterator[int]:
    for value in values:
        yield value ** 2


def batched(items: Iterable[int], size: int) -> Iterator[List[int]]:
    batch: List[int] = []

    for item in items:
        batch.append(item)

        if len(batch) == size:
            yield batch
            batch = []

    if batch:
        yield batch


pipeline = squared(only_even(range(10)))

print("Pipeline result:", list(pipeline))
print("Batched pipeline:", list(batched(squared(only_even(range(10))), 3)))


# ==========================================================
# SECTION 10: STREAMING FILES
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 10: STREAMING FILES")
print("=" * 65)


def read_numbers(path: Path) -> Iterator[int]:
    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()

            if not line:
                continue

            yield int(line)


work_dir = Path(tempfile.mkdtemp(prefix="day23_"))
numbers_file = work_dir / "numbers.txt"
numbers_file.write_text("10\n20\n30\n40\n", encoding="utf-8")

print("Streamed file values:", list(read_numbers(numbers_file)))
print("Sum of streamed values:", sum(read_numbers(numbers_file)))


# ==========================================================
# SECTION 11: ITERTOOLS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 11: ITERTOOLS")
print("=" * 65)

print("chain:", list(chain([1, 2], [3, 4], [5])))
print("accumulate:", list(accumulate([1, 2, 3, 4])))
print("takewhile:", list(takewhile(lambda value: value < 5, range(10))))
print("dropwhile:", list(dropwhile(lambda value: value < 5, range(10))))
print("combinations:", list(combinations([1, 2, 3], 2)))
print("permutations:", list(permutations([1, 2, 3], 2)))
print("product:", list(product([1, 2], ["a", "b"])))


records = [
    ("AI", "Ahmed"),
    ("AI", "Fatima"),
    ("Data", "Samad"),
]

records.sort(key=lambda item: item[0])

print("groupby:")

for course, group in groupby(records, key=lambda item: item[0]):
    print(" ", course, [name for _, name in group])


# ==========================================================
# SECTION 12: FUNCTOOLS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 12: FUNCTOOLS")
print("=" * 65)

product_value = reduce(lambda a, b: a * b, [1, 2, 3, 4])
print("reduce product:", product_value)


@lru_cache(maxsize=None)
def fibonacci(n: int) -> int:
    if n < 2:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)


print("fibonacci(20):", fibonacci(20))
print("cache info:", fibonacci.cache_info())


def power(base: int, exponent: int) -> int:
    return base ** exponent


square = partial(power, exponent=2)

print("partial square(7):", square(7))


# ==========================================================
# SECTION 13: MAP, FILTER AND ZIP
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 13: MAP, FILTER AND ZIP")
print("=" * 65)

print("map:", list(map(lambda value: value ** 2, [1, 2, 3])))
print("filter:", list(filter(lambda value: value % 2 == 0, range(6))))

names = ["Ahmed", "Fatima", "Samad"]
courses = ["AI", "Data", "Python"]

print("zip:", list(zip(names, courses)))


# ==========================================================
# SECTION 14: PERFORMANCE COMPARISON
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 14: PERFORMANCE COMPARISON")
print("=" * 65)

count_size = 1_000_000

start = time.perf_counter()
list_total = sum([number for number in range(count_size)])
list_time = time.perf_counter() - start

start = time.perf_counter()
generator_total = sum(number for number in range(count_size))
generator_time = time.perf_counter() - start

print("List total:", list_total, "time:", round(list_time, 4), "s")
print("Generator total:", generator_total, "time:", round(generator_time, 4), "s")
print("Results match:", list_total == generator_total)


# ==========================================================
# SECTION 15: UNIT TESTS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 15: UNIT TESTS")
print("=" * 65)


class TestIterators(unittest.TestCase):
    def test_countdown_values(self) -> None:
        self.assertEqual(list(Countdown(3)), [3, 2, 1])

    def test_countdown_empty(self) -> None:
        self.assertEqual(list(Countdown(0)), [])

    def test_iterator_is_consumed_once(self) -> None:
        countdown = Countdown(2)

        self.assertEqual(list(countdown), [2, 1])
        self.assertEqual(list(countdown), [])


class TestGenerators(unittest.TestCase):
    def test_count_up_to(self) -> None:
        self.assertEqual(list(count_up_to(4)), [1, 2, 3, 4])

    def test_count_up_to_zero(self) -> None:
        self.assertEqual(list(count_up_to(0)), [])

    def test_flatten(self) -> None:
        self.assertEqual(list(flatten([[1], [2, 3]])), [1, 2, 3])

    def test_naturals_is_lazy(self) -> None:
        self.assertEqual(list(islice(naturals(), 4)), [0, 1, 2, 3])


class TestPipelines(unittest.TestCase):
    def test_only_even(self) -> None:
        self.assertEqual(list(only_even(range(7))), [0, 2, 4, 6])

    def test_squared(self) -> None:
        self.assertEqual(list(squared([1, 2, 3])), [1, 4, 9])

    def test_combined_pipeline(self) -> None:
        self.assertEqual(list(squared(only_even(range(6)))), [0, 4, 16])

    def test_batched_complete_batches(self) -> None:
        self.assertEqual(list(batched(range(6), 3)), [[0, 1, 2], [3, 4, 5]])

    def test_batched_partial_batch(self) -> None:
        self.assertEqual(list(batched(range(7), 3)), [[0, 1, 2], [3, 4, 5], [6]])


class TestFunctionalHelpers(unittest.TestCase):
    def test_reduce_product(self) -> None:
        self.assertEqual(reduce(lambda a, b: a * b, [2, 3, 4]), 24)

    def test_fibonacci_cached(self) -> None:
        self.assertEqual(fibonacci(10), 55)

    def test_partial_square(self) -> None:
        self.assertEqual(square(6), 36)


for test_case in (
    TestIterators,
    TestGenerators,
    TestPipelines,
    TestFunctionalHelpers,
):
    result = unittest.TextTestRunner(verbosity=1).run(
        unittest.defaultTestLoader.loadTestsFromTestCase(test_case)
    )
    print(f"{test_case.__name__}: {result.testsRun} tests, "
          f"failures={len(result.failures)}, errors={len(result.errors)}")


# ==========================================================
# SECTION 16: KNOWLEDGE CHECK
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 16: KNOWLEDGE CHECK")
print("=" * 65)


questions = [
    (
        "What is the difference between an iterable and an iterator?",
        "An iterable can produce an iterator; an iterator yields values once."
    ),
    (
        "What does __next__ raise when finished?",
        "StopIteration."
    ),
    (
        "What does yield do?",
        "It pauses the function and produces a value lazily."
    ),
    (
        "Why are generators memory efficient?",
        "They hold state for one value instead of all values."
    ),
    (
        "What is lazy evaluation?",
        "Computing values only when they are requested."
    ),
    (
        "How do we bound an infinite generator?",
        "Use islice or another limiting consumer."
    ),
    (
        "What does yield from do?",
        "It delegates iteration to another iterable."
    ),
    (
        "Why must groupby input be sorted?",
        "It only groups consecutive items with the same key."
    ),
    (
        "When should we avoid generators?",
        "When we need indexing, length, sorting or multiple passes."
    ),
    (
        "How do we test a generator?",
        "Convert it to a list and compare with expected values."
    ),
]

for number, (question, answer) in enumerate(questions, 1):
    print(f"\n{number}. {question}")
    print("Answer:", answer)


# ==========================================================
# SECTION 17: FINAL SUMMARY
# ==========================================================

print("\n" + "=" * 65)

print("DAY 23 — ITERATORS AND GENERATORS COMPLETED")

print("=" * 65)

print("""
Today we studied:

1. Iterables and Iterators
2. The Iteration Protocol
3. Custom Iterators
4. Generator Functions
5. Lazy Evaluation
6. Generator Expressions
7. Memory Efficiency
8. Infinite Generators
9. islice
10. yield from
11. send and close
12. Generator Pipelines
13. Batching
14. Streaming Files
15. itertools
16. functools
17. map, filter and zip
18. Testing Generators

NEXT:
DAY 24 — PYTHON DECORATORS, CLOSURES
AND FUNCTIONAL TOOLING.
""")

print("=" * 65)

# Clean up the temporary working directory.
import shutil

shutil.rmtree(work_dir, ignore_errors=True)
print("Temporary working directory cleaned up.")
