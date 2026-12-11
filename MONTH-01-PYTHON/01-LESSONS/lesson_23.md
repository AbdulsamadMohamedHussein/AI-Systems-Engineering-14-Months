<div align="center">

<img src="https://img.shields.io/badge/AI_SYSTEMS_ENGINEERING-DAY_23-2563EB?style=for-the-badge&logo=python&logoColor=white" />

# 🔁 DAY 23 — ITERATORS, GENERATORS AND EFFICIENT PROCESSING

### ITERATION · LAZINESS · PIPELINES · STREAMING · ITERTOOLS

<img src="https://img.shields.io/badge/PYTHON-ITERATORS-3776AB?style=for-the-badge&logo=python&logoColor=white" />
<img src="https://img.shields.io/badge/SOFTWARE_ENGINEERING-EFFICIENCY-8B5CF6?style=for-the-badge" />
<img src="https://img.shields.io/badge/MONTH_01-DAY_23-16A34A?style=for-the-badge" />

<br>

**PRODUCE ON DEMAND · PROCESS IN STREAMS · NEVER WASTE MEMORY**

*Moving from lists that hold everything
to pipelines that compute only what is needed.*

</div>

---

# 📚 TABLE OF CONTENTS

1. Learning Objectives
2. Why Efficient Processing Matters
3. Iterables vs Iterators
4. The Iteration Protocol
5. `iter()` and `next()`
6. `StopIteration`
7. How `for` Loops Work
8. Building a Custom Iterator
9. Iterator State
10. Why Iterators Matter
11. Generator Functions
12. `yield` vs `return`
13. Lazy Evaluation
14. Generator Execution Flow
15. Generator Expressions
16. Memory Efficiency
17. Infinite Generators
18. Bounding with `islice`
19. `yield from`
20. Delegating Generators
21. `send()` and Coroutines
22. `throw()` and `close()`
23. Generator Pipelines
24. Chaining Stages
25. Batching Data
26. Streaming Files
27. `map`, `filter` and `zip`
28. Comprehensions vs Generators
29. `itertools` — Infinite Iterators
30. `itertools` — Finite Iterators
31. `itertools` — Combinatoric Iterators
32. Grouping with `groupby`
33. `functools.reduce`
34. `functools.lru_cache`
35. `functools.partial`
36. Performance Comparison
37. When Not to Use Generators
38. Debugging Generators
39. Testing Generators
40. Error Handling in Generators
41. Data Pipeline Architecture
42. Practical Project — Streaming Student Pipeline
43. Exercises
44. Assessment
45. Revision Notes
46. Connection to AI Engineering
47. Completion Checklist

---

# 01. 🎯 LEARNING OBJECTIVES

Welcome to Day 23.

On Day 22 we learned to store data in files.

Today we learn to process data **efficiently**.

Real datasets are often too large to fit in memory.

Generators let us process data one item at a time,
streaming instead of storing.

## Learning Outcomes

By the end of this lesson, we should be able to:

- Explain the iteration protocol.
- Distinguish iterables from iterators.
- Build custom iterator classes.
- Write generator functions.
- Use generator expressions.
- Explain lazy evaluation.
- Process data with constant memory.
- Create infinite generators safely.
- Delegate with `yield from`.
- Send values into generators.
- Build multi-stage pipelines.
- Stream large files.
- Use `itertools` effectively.
- Use `functools` helpers.
- Test generators and pipelines.

## Engineering Objectives

The objective is not to replace every list.

The objective is to choose the right tool:

- Lists when we need random access.
- Generators when we need streaming.
- Pipelines when data moves through stages.

Efficiency is a design decision.

---

# 02. 🧠 WHY EFFICIENT PROCESSING MATTERS

Imagine processing a 10 GB log file.

## The Naive Approach

```python
with open("huge.log", "r", encoding="utf-8") as file:
    lines = file.readlines()
```

This loads the entire file into memory.

On a small machine, it crashes.

## The Streaming Approach

```python
with open("huge.log", "r", encoding="utf-8") as file:
    for line in file:
        process(line)
```

This uses almost constant memory.

## The Principle

Do not hold data longer than necessary.

Compute values when they are needed.

---

# 03. 🧩 ITERABLES VS ITERATORS

These terms are related but different.

## Iterable

An object that can produce an iterator.

Examples:

- Lists.
- Tuples.
- Strings.
- Dictionaries.
- Sets.
- Files.

```python
numbers = [1, 2, 3]
```

## Iterator

An object that produces the next value on demand.

```python
iterator = iter([1, 2, 3])
```

## Relationship

An iterable creates an iterator.

An iterator is consumed once.

---

# 04. 🔌 THE ITERATION PROTOCOL

Python defines iteration with two methods.

| Method | Purpose |
|---|---|
| `__iter__()` | Return an iterator |
| `__next__()` | Return the next value |

## Protocol

```python
class Example:
    def __iter__(self):
        return self

    def __next__(self):
        ...
```

When no more values remain, `__next__` raises `StopIteration`.

---

# 05. ▶️ `iter()` AND `next()`

```python
numbers = [10, 20, 30]

iterator = iter(numbers)

print(next(iterator))
print(next(iterator))
print(next(iterator))
```

## Output

```text
10
20
30
```

A fourth call raises `StopIteration`.

## Note

Lists are iterable but not iterators.

`iter()` converts one into the other.

---

# 06. 🛑 `STOPITERATION`

`StopIteration` signals that iteration is complete.

```python
iterator = iter([1])

print(next(iterator))

try:
    next(iterator)
except StopIteration:
    print("Iteration finished.")
```

## Important

`for` loops handle `StopIteration` automatically.

We rarely catch it manually.

Never raise it accidentally inside a generator
unless iteration truly should end.

---

# 07. 🔄 HOW `FOR` LOOPS WORK

A `for` loop is built on the iteration protocol.

```python
for value in [1, 2, 3]:
    print(value)
```

behaves roughly like:

```python
iterator = iter([1, 2, 3])

while True:
    try:
        value = next(iterator)
    except StopIteration:
        break

    print(value)
```

Understanding this explains generators.

---

# 08. 🏗️ BUILDING A CUSTOM ITERATOR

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

Usage:

```python
for number in Countdown(3):
    print(number)
```

## Output

```text
3
2
1
```

---

# 09. 🧠 ITERATOR STATE

An iterator remembers where it is.

```python
countdown = Countdown(3)

print(next(countdown))
print(next(countdown))
```

## Consequences

- Iterators are stateful.
- They are consumed once.
- Reusing them after exhaustion yields nothing.

```python
numbers = iter([1, 2])
print(list(numbers))
print(list(numbers))
```

Output:

```text
[1, 2]
[]
```

---

# 10. 💡 WHY ITERATORS MATTER

Iterators provide:

- Memory efficiency.
- Lazy computation.
- Uniform interfaces.
- Composable processing.

They are the foundation of:

- Files.
- Generators.
- Databases cursors.
- Data loaders in machine learning.

Iteration is a core Python concept.

---

# 11. ⚙️ GENERATOR FUNCTIONS

A generator function uses `yield` instead of `return`.

```python
def count_up_to(limit: int):
    for number in range(1, limit + 1):
        yield number
```

Usage:

```python
for number in count_up_to(3):
    print(number)
```

## What Happens

- Calling the function returns a generator object.
- No code runs until we iterate.
- Each `yield` pauses the function.
- State is preserved between resumes.

Generators create iterators automatically.

---

# 12. 🔀 `YIELD` VS `RETURN`

| Aspect | `return` | `yield` |
|---|---|---|
| Ends function | Yes | No (pauses) |
| Produces | One value | Many values |
| Memory | Builds result | Streams values |
| Reusable | Yes | Consumed once |

## Example

```python
def squares_return(values):
    return [value ** 2 for value in values]


def squares_yield(values):
    for value in values:
        yield value ** 2
```

Both produce squares; only one is lazy.

---

# 13. 🦥 LAZY EVALUATION

Generators compute values only when requested.

```python
def noisy_generator():
    print("Starting")

    for number in range(3):
        print("Yielding", number)
        yield number
```

```python
print("Before creating")
generator = noisy_generator()
print("After creating")

print(next(generator))
```

## Observation

"Starting" prints only on the first `next()`.

Laziness defers work until it is needed.

---

# 14. 🌊 GENERATOR EXECUTION FLOW

```text
call → create generator → next()
     → run until yield → pause
     → next() → resume → run until yield → pause
     → next() → ... → StopIteration
```

## Key Points

- Code runs incrementally.
- Local variables persist.
- Exceptions propagate at the resume point.
- The generator closes when exhausted.

---

# 15. 🧮 GENERATOR EXPRESSIONS

A generator expression looks like a comprehension
but uses parentheses.

```python
squares = (number ** 2 for number in range(10))

print(next(squares))
```

## Comparison

```python
list_comprehension = [n ** 2 for n in range(10)]
generator_expression = (n ** 2 for n in range(10))
```

| Form | Memory |
|---|---|
| List comprehension | Stores all values |
| Generator expression | Stores one value |

Use generator expressions when iterating once.

---

# 16. 💾 MEMORY EFFICIENCY

```python
import sys

list_values = [number for number in range(100000)]
generator_values = (number for number in range(100000))

print(sys.getsizeof(list_values))
print(sys.getsizeof(generator_values))
```

## Typical Result

The list is hundreds of kilobytes.

The generator is under 200 bytes.

## Why

The list stores every object.

The generator stores only its state.

---

# 17. ♾️ INFINITE GENERATORS

Generators can be infinite because they are lazy.

```python
def naturals():
    number = 0

    while True:
        yield number
        number += 1
```

## Caution

Never convert an infinite generator to a list.

```python
list(naturals())  # never finishes
```

Always bound infinite generators.

---

# 18. ✂️ BOUNDING WITH `ISLICE`

`islice` takes a limited slice from any iterator.

```python
from itertools import islice

first_five = list(islice(naturals(), 5))

print(first_five)
```

## Output

```text
[0, 1, 2, 3, 4]
```

## Why It Works

`islice` stops pulling values after the limit,
so the infinite generator never runs forever.

---

# 19. 🔗 `YIELD FROM`

`yield from` delegates to another iterable.

```python
def combined():
    yield from [1, 2]
    yield from (3, 4)
    yield from range(5, 7)


print(list(combined()))
```

## Output

```text
[1, 2, 3, 4, 5, 6]
```

## Benefits

- Less boilerplate.
- Flattens nested generators.
- Preserves laziness.

---

# 20. 🪆 DELEGATING GENERATORS

```python
def inner():
    yield "a"
    yield "b"


def outer():
    yield "start"
    yield from inner()
    yield "end"
```

## Use Cases

- Concatenating streams.
- Flattening nested structures.
- Composing pipeline stages.

Delegation keeps pipelines modular.

---

# 21. 📨 `SEND()` AND COROUTINES

Generators can receive values.

```python
def accumulator():
    total = 0

    while True:
        value = yield total

        if value is None:
            break

        total += value
```

Usage:

```python
coroutine = accumulator()
next(coroutine)          # start it

print(coroutine.send(5))    # 5
print(coroutine.send(10))   # 15
```

## Note

The first `next()` primes the generator.

Then `send()` resumes it with a value.

---

# 22. 🛑 `THROW()` AND `CLOSE()`

## `throw()`

Injects an exception at the pause point.

```python
generator.throw(ValueError("Problem"))
```

## `close()`

Stops the generator and runs cleanup.

```python
def safe_generator():
    try:
        yield 1
        yield 2
    finally:
        print("Cleanup ran.")


generator = safe_generator()
next(generator)
generator.close()
```

## Why It Matters

Cleanup is guaranteed with `try` / `finally`.

---

# 23. 🏭 GENERATOR PIPELINES

Pipelines connect generators into stages.

```python
def read_numbers(values):
    for value in values:
        yield value


def only_even(numbers):
    for number in numbers:
        if number % 2 == 0:
            yield number


def squared(numbers):
    for number in numbers:
        yield number ** 2
```

## Compose

```python
pipeline = squared(only_even(read_numbers(range(10))))

print(list(pipeline))
```

Each stage streams into the next.

---

# 24. 🔗 CHAINING STAGES

## Benefits

- Each stage has one job.
- Stages are independently testable.
- Memory stays low.
- New stages are easy to add.

## Mental Model

```text
source → filter → transform → aggregate
```

This mirrors real data engineering
and machine learning data loaders.

---

# 25. 📦 BATCHING DATA

Machine learning often processes data in batches.

```python
def batched(items, size: int):
    batch = []

    for item in items:
        batch.append(item)

        if len(batch) == size:
            yield batch
            batch = []

    if batch:
        yield batch
```

Usage:

```python
for batch in batched(range(7), 3):
    print(batch)
```

## Output

```text
[0, 1, 2]
[3, 4, 5]
[6]
```

Batching is essential for training loops.

---

# 26. 📄 STREAMING FILES

Files are iterators already.

```python
def read_lines(path):
    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            yield line.strip()
```

## Why

- One line in memory at a time.
- Works for enormous files.
- Simple and readable.

Streaming is the default for file processing.

---

# 27. 🗺️ `MAP`, `FILTER` AND `ZIP`

## `map`

```python
squares = map(lambda value: value ** 2, [1, 2, 3])
print(list(squares))
```

## `filter`

```python
evens = filter(lambda value: value % 2 == 0, range(6))
print(list(evens))
```

## `zip`

```python
names = ["Ahmed", "Fatima"]
courses = ["AI", "Data"]

print(list(zip(names, courses)))
```

## Note

`map` and `filter` return lazy iterators in Python 3.

---

# 28. ⚖️ COMPREHENSIONS VS GENERATORS

| Form | Syntax | Memory |
|---|---|---|
| List comprehension | `[x for x in data]` | All values |
| Set comprehension | `{x for x in data}` | All values |
| Dict comprehension | `{k: v for k, v in data}` | All values |
| Generator expression | `(x for x in data)` | One value |

## Guidance

- Need to reuse results: use a list.
- Need to stream once: use a generator.
- Need uniqueness: use a set.
- Need mapping: use a dict.

---

# 29. ♾️ `ITERTOOLS` — INFINITE ITERATORS

```python
from itertools import count, cycle, repeat
```

| Function | Behaviour |
|---|---|
| `count(start, step)` | Endless counter |
| `cycle(iterable)` | Repeats forever |
| `repeat(value, times)` | Repeats a value |

## Example

```python
from itertools import islice, count

print(list(islice(count(10, 5), 4)))
```

Output:

```text
[10, 15, 20, 25]
```

Always bound infinite iterators.

---

# 30. ✅ `ITERTOOLS` — FINITE ITERATORS

```python
from itertools import (
    chain,
    accumulate,
    takewhile,
    dropwhile,
    zip_longest,
)
```

| Function | Behaviour |
|---|---|
| `chain(a, b)` | Concatenate iterables |
| `accumulate(values)` | Running totals |
| `takewhile(pred, it)` | Take until false |
| `dropwhile(pred, it)` | Skip until false |
| `zip_longest(a, b)` | Zip to the longest |

## Example

```python
from itertools import accumulate

print(list(accumulate([1, 2, 3, 4])))
```

Output:

```text
[1, 3, 6, 10]
```

---

# 31. 🎲 `ITERTOOLS` — COMBINATORIC ITERATORS

```python
from itertools import product, permutations, combinations
```

| Function | Produces |
|---|---|
| `product(a, b)` | Cartesian product |
| `permutations(items, r)` | Ordered arrangements |
| `combinations(items, r)` | Unordered selections |

## Example

```python
from itertools import combinations

print(list(combinations([1, 2, 3], 2)))
```

Output:

```text
[(1, 2), (1, 3), (2, 3)]
```

Useful for search spaces and experiments.

---

# 32. 🗂️ GROUPING WITH `GROUPBY`

```python
from itertools import groupby

students = [
    ("AI", "Ahmed"),
    ("AI", "Fatima"),
    ("Data", "Samad"),
]

students.sort(key=lambda item: item[0])

for course, group in groupby(students, key=lambda item: item[0]):
    print(course, [name for _, name in group])
```

## Important

`groupby` requires sorted input.

It groups consecutive items only.

---

# 33. ➕ `FUNCTOOLS.REDUCE`

```python
from functools import reduce

product_value = reduce(
    lambda a, b: a * b,
    [1, 2, 3, 4],
)

print(product_value)
```

## Output

```text
24
```

## Caution

`reduce` can hurt readability.

Prefer `sum`, `min`, `max` when they fit.

---

# 34. ⚡ `FUNCTOOLS.LRU_CACHE`

Cache expensive results.

```python
from functools import lru_cache

@lru_cache(maxsize=None)
def fibonacci(n: int) -> int:
    if n < 2:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)
```

## Benefits

- Huge speedups for repeated calls.
- Simple memoisation.

## Caution

- Arguments must be hashable.
- Memory grows with cache size.

---

# 35. 🧩 `FUNCTOOLS.PARTIAL`

Fix some arguments of a function.

```python
from functools import partial

def power(base: int, exponent: int) -> int:
    return base ** exponent


square = partial(power, exponent=2)

print(square(5))
```

## Use Cases

- Configuration.
- Callbacks.
- Reusable specialised functions.

---

# 36. ⏱️ PERFORMANCE COMPARISON

## List Building

```python
values = [compute(n) for n in range(100000)]
```

- Allocates memory for every value.
- Fast random access.
- Large memory footprint.

## Generator Streaming

```python
values = (compute(n) for n in range(100000))
```

- Allocates memory for one value.
- Slower per-item access.
- Tiny memory footprint.

## Rule

Choose based on access patterns, not habit.

---

# 37. 🚫 WHEN NOT TO USE GENERATORS

Generators are not always best.

## Avoid Generators When

- You need random access.
- You need `len()`.
- You need to iterate multiple times.
- You need to sort or reverse.
- You need indexing.

## Example

```python
numbers = (n for n in range(10))

numbers[3]  # TypeError
```

Generators are single-pass streams.

---

# 38. 🐞 DEBUGGING GENERATORS

## Difficulty

Generators run lazily, so errors appear later.

## Techniques

- Convert to a list temporarily: `list(generator)`.
- Add temporary prints inside the generator.
- Inspect intermediate pipeline stages.
- Test each stage separately.

## Tip

Test generators stage by stage
instead of debugging the whole pipeline.

---

# 39. 🧪 TESTING GENERATORS

```python
import unittest

class TestGenerators(unittest.TestCase):
    def test_count_up_to(self) -> None:
        self.assertEqual(list(count_up_to(3)), [1, 2, 3])

    def test_pipeline(self) -> None:
        pipeline = squared(only_even(range(6)))

        self.assertEqual(list(pipeline), [0, 4, 16])
```

## Guidance

- Convert to a list in tests.
- Test the empty case.
- Test boundaries.
- Test each stage independently.

---

# 40. 🚨 ERROR HANDLING IN GENERATORS

Exceptions inside generators propagate to the consumer.

```python
def safe_divide(values):
    for value in values:
        try:
            yield 100 / value
        except ZeroDivisionError:
            yield None
```

## Rules

- Raise meaningful errors.
- Clean up with `finally`.
- Do not swallow exceptions silently.
- Close generators when finished.

---

# 41. 🏛️ DATA PIPELINE ARCHITECTURE

```text
Source
  ↓
Filter
  ↓
Transform
  ↓
Batch
  ↓
Consumer
```

## Properties

- Lazy.
- Composable.
- Memory efficient.
- Easy to test.

This architecture appears in:

- ETL systems.
- Machine learning data loaders.
- Log processing.
- RAG ingestion.

---

# 42. 🏗️ PRACTICAL PROJECT — STREAMING STUDENT PIPELINE

## Goal

Process a stream of student records efficiently.

## Requirements

1. Read records from a generator.
2. Filter valid students.
3. Convert names to title case.
4. Compute a simple score.
5. Batch results.
6. Handle invalid records.
7. Test each stage.

## Acceptance Criteria

- No full dataset is stored.
- Invalid records are skipped.
- Each stage is separately testable.
- Batches are produced lazily.

---

# 43. 🏋️ EXERCISES

## Exercise 1

Build a `Countdown` iterator.

## Exercise 2

Write a generator that yields even numbers.

## Exercise 3

Convert a list comprehension into a generator expression.

## Exercise 4

Create an infinite generator and bound it with `islice`.

## Exercise 5

Flatten a nested list with `yield from`.

## Exercise 6

Build a three-stage pipeline.

## Exercise 7

Implement batching for a data stream.

## Exercise 8

Stream a large file line by line.

## Exercise 9

Use `groupby` on sorted records.

## Exercise 10

Cache a recursive function with `lru_cache`.

---

# 44. 📊 ASSESSMENT

Answer the following.

1. What is the difference between an iterable and an iterator?
2. What does `__next__` raise when finished?
3. How does a `for` loop work internally?
4. What does `yield` do?
5. Why are generators memory efficient?
6. What is lazy evaluation?
7. How do we bound an infinite generator?
8. What does `yield from` do?
9. What does `send()` do?
10. Why must `groupby` input be sorted?
11. When should we avoid generators?
12. How do we test a generator?

## Self-Assessment

| Skill | Rating (1–10) |
|---|---|
| Iteration protocol | |
| Custom iterators | |
| Generator functions | |
| Generator expressions | |
| Laziness | |
| Pipelines | |
| `itertools` | |
| `functools` | |
| Testing | |

---

# 45. 📝 REVISION NOTES

## Key Ideas

- Iterables produce iterators.
- Iterators are single-use.
- Generators are lazy iterators.
- Lazy evaluation saves memory.
- Pipelines compose generators.
- Batch data for model training.
- Stream files instead of loading them.
- Use `itertools` before writing loops.

## Quick Reference

```text
__iter__ / __next__   → iteration protocol
yield                 → produce lazily
yield from            → delegate
send()                → inject a value
islice                → bound an iterator
chain                 → concatenate
groupby               → group adjacent items
lru_cache             → memoise
partial               → fix arguments
```

---

# 46. 🤖 CONNECTION TO AI ENGINEERING

Generators power modern AI pipelines.

| Use Case | Why Generators |
|---|---|
| Dataset loading | Stream terabytes |
| Data augmentation | Generate variants on demand |
| Batching | Feed model batches |
| Token streaming | Emit tokens progressively |
| RAG ingestion | Process documents incrementally |
| Log processing | Handle huge logs |
| Evaluation | Iterate predictions lazily |

## Key Insight

Framework data loaders such as PyTorch's
`DataLoader` are built on iteration and batching.

Understanding generators makes those tools obvious.

---

# 47. ✅ COMPLETION CHECKLIST

- [ ] I can explain iterables and iterators.
- [ ] I can use `iter()` and `next()`.
- [ ] I can build a custom iterator.
- [ ] I can write generator functions.
- [ ] I can use generator expressions.
- [ ] I understand lazy evaluation.
- [ ] I can stream data with constant memory.
- [ ] I can bound infinite generators.
- [ ] I can use `yield from`.
- [ ] I can send values into generators.
- [ ] I can build multi-stage pipelines.
- [ ] I can batch data.
- [ ] I can stream files.
- [ ] I can use `itertools`.
- [ ] I can use `functools` helpers.
- [ ] I can test generators.

---

<div align="center">

# PRODUCE ON DEMAND. PROCESS IN STREAMS. WASTE NOTHING.

### Day 23 — Iterators, Generators and Efficient Processing

*A list says "here is everything."
A generator says "ask me when you need it."*

</div>
