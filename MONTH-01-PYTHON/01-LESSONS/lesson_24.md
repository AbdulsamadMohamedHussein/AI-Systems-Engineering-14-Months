<div align="center">

<img src="https://img.shields.io/badge/AI_SYSTEMS_ENGINEERING-DAY_24-2563EB?style=for-the-badge&logo=python&logoColor=white" />

# 🎁 DAY 24 — DECORATORS, CLOSURES AND FUNCTIONAL TOOLING

### FIRST-CLASS FUNCTIONS · CLOSURES · DECORATORS · HIGHER-ORDER FUNCTIONS

<img src="https://img.shields.io/badge/PYTHON-DECORATORS-3776AB?style=for-the-badge&logo=python&logoColor=white" />
<img src="https://img.shields.io/badge/SOFTWARE_ENGINEERING-FUNCTIONAL-8B5CF6?style=for-the-badge" />
<img src="https://img.shields.io/badge/MONTH_01-DAY_24-16A34A?style=for-the-badge" />

<br>

**WRAP · EXTEND · COMPOSE · REUSE WITHOUT REPETITION**

*Moving from repeating behaviour
to attaching behaviour cleanly.*

</div>

---

# 📚 TABLE OF CONTENTS

1. Learning Objectives
2. Why Functional Tooling Matters
3. First-Class Functions
4. Functions as Arguments
5. Functions Returning Functions
6. Nested Functions
7. Closures
8. The `nonlocal` Keyword
9. Closure Pitfalls
10. Function Attributes
11. What Is a Decorator
12. The Manual Wrapper
13. The `@` Syntax
14. Preserving Metadata with `functools.wraps`
15. Decorators with Arguments
16. The Decorator Factory Pattern
17. Class-Based Decorators
18. Stacking Decorators
19. Execution Order
20. Common Decorator — Timer
21. Common Decorator — Logger
22. Common Decorator — Retry
23. Common Decorator — Cache
24. Common Decorator — Validation
25. Common Decorator — Rate Limiting
26. `lru_cache` in Depth
27. `partial` and Currying
28. `reduce`
29. `singledispatch`
30. Higher-Order Functions
31. Pure Functions
32. Immutability and Side Effects
33. Functional Pipelines
34. Decorators vs Inheritance
35. When to Use Decorators
36. When Not to Use Decorators
37. Testing Decorators
38. Debugging Decorators
39. Common Mistakes
40. Practical Project — Decorator Toolkit
41. Exercises
42. Assessment
43. Revision Notes
44. Connection to AI Engineering
45. Completion Checklist

---

# 01. 🎯 LEARNING OBJECTIVES

Welcome to Day 24.

On Day 23 we learned to stream data lazily.

Today we learn to **wrap behaviour**.

Decorators let us add functionality to functions
without editing their bodies.

They power logging, timing, caching, retries,
authentication and validation across Python.

## Learning Outcomes

By the end of this lesson, we should be able to:

- Treat functions as values.
- Write nested functions.
- Explain and build closures.
- Use `nonlocal`.
- Write a basic decorator.
- Use `functools.wraps`.
- Write decorators with arguments.
- Build class-based decorators.
- Stack decorators correctly.
- Implement timer, logger, retry and cache decorators.
- Use `lru_cache`, `partial` and `singledispatch`.
- Test decorated functions.
- Know when not to use decorators.

## Engineering Objectives

The objective is not to be clever.

The objective is to remove repetition **cleanly**:

- One place for cross-cutting logic.
- Functions that stay readable.
- Behaviour that composes.
- Tests that still work.

Good decorators are invisible.

---

# 02. 🧠 WHY FUNCTIONAL TOOLING MATTERS

Many behaviours repeat across functions:

- Timing.
- Logging.
- Caching.
- Retrying.
- Validating input.
- Checking permissions.

## The Problem

```python
def process_a(data):
    start = time.perf_counter()
    result = heavy_work_a(data)
    print("took", time.perf_counter() - start)
    return result


def process_b(data):
    start = time.perf_counter()
    result = heavy_work_b(data)
    print("took", time.perf_counter() - start)
    return result
```

The timing code is duplicated everywhere.

## The Solution

Attach it once:

```python
@timed
def process_a(data):
    return heavy_work_a(data)
```

Decorators separate concerns.

---

# 03. 🧩 FIRST-CLASS FUNCTIONS

In Python, functions are objects.

```python
def greet(name: str) -> str:
    return f"Hello, {name}"


print(greet)
print(greet("Ahmed"))

reference = greet
print(reference("Fatima"))
```

## Consequences

Functions can be:

- Stored in variables.
- Passed as arguments.
- Returned from functions.
- Stored in data structures.

This property enables decorators.

---

# 04. 📥 FUNCTIONS AS ARGUMENTS

```python
def apply(func, value):
    return func(value)


print(apply(str.upper, "ahmed"))
print(apply(len, "engineering"))
```

## Why It Matters

Functions become reusable building blocks.

`map`, `filter` and `sorted(key=...)`
all accept functions as arguments.

---

# 05. 📤 FUNCTIONS RETURNING FUNCTIONS

```python
def make_multiplier(factor: int):
    def multiply(value: int) -> int:
        return value * factor

    return multiply


double = make_multiplier(2)
triple = make_multiplier(3)

print(double(10))
print(triple(10))
```

## Observation

`multiply` remembers `factor` after
`make_multiplier` has finished.

That memory is a closure.

---

# 06. 🪆 NESTED FUNCTIONS

A nested function is defined inside another.

```python
def outer():
    def inner():
        print("Inside inner")

    inner()
    print("Inside outer")
```

## Scope

- `inner` is visible only inside `outer`.
- `inner` can read `outer`'s variables.
- `inner` must be called explicitly.

Nesting is the foundation of closures.

---

# 07. 🔒 CLOSURES

A closure is a function that remembers
variables from its enclosing scope.

```python
def make_counter():
    count = 0

    def counter():
        nonlocal count
        count += 1
        return count

    return counter
```

Usage:

```python
next_count = make_counter()

print(next_count())
print(next_count())
print(next_count())
```

## Output

```text
1
2
3
```

The variable `count` survives between calls.

---

# 08. 🔁 THE `nonlocal` KEYWORD

`nonlocal` lets a nested function modify
a variable from its enclosing scope.

```python
def outer():
    value = 10

    def inner():
        nonlocal value
        value += 5

    inner()
    return value


print(outer())
```

## Output

```text
15
```

## Without `nonlocal`

Assignment would create a new local variable
and raise `UnboundLocalError`.

---

# 09. ⚠️ CLOSURE PITFALLS

## Late Binding

```python
functions = []

for number in range(3):
    functions.append(lambda: number)


print([func() for func in functions])
```

## Output

```text
[2, 2, 2]
```

## Why

The lambda captures the variable, not its value.

## Fix

```python
functions = [
    (lambda value: lambda: value)(number)
    for number in range(3)
]
```

Or use a default argument:

```python
functions.append(lambda number=number: number)
```

Understand closures before using them in loops.

---

# 10. 🏷️ FUNCTION ATTRIBUTES

Functions can carry custom attributes.

```python
def process():
    pass


process.category = "data"
process.version = 1

print(process.category)
```

## Use Cases

- Metadata.
- Registry keys.
- Framework configuration.

Many frameworks mark functions this way.

---

# 11. 🎁 WHAT IS A DECORATOR

A decorator is a function that takes a function
and returns a new function.

```text
decorator(function) → wrapped_function
```

## Purpose

Add behaviour without changing the original code.

```python
@decorator
def target():
    ...
```

is equivalent to:

```python
def target():
    ...

target = decorator(target)
```

Decorators are higher-order functions.

---

# 12. 🛠️ THE MANUAL WRAPPER

```python
def shout(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return str(result).upper()

    return wrapper


def greet(name: str) -> str:
    return f"Hello, {name}"


loud_greet = shout(greet)

print(loud_greet("Ahmed"))
```

## Output

```text
HELLO, AHMED
```

`shout` wraps `greet` without editing it.

---

# 13. 🍬 THE `@` SYNTAX

The `@` symbol applies a decorator.

```python
def shout(func):
    def wrapper(*args, **kwargs):
        return str(func(*args, **kwargs)).upper()

    return wrapper


@shout
def greet(name: str) -> str:
    return f"Hello, {name}"


print(greet("Ahmed"))
```

## Equivalent To

```python
greet = shout(greet)
```

The `@` form is clearer and standard.

---

# 14. 🏷️ PRESERVING METADATA WITH `functools.wraps`

Without `wraps`, the wrapper hides the original name.

```python
import functools


def logged(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print("Calling", func.__name__)
        return func(*args, **kwargs)

    return wrapper
```

## Why Use `wraps`

- Preserves `__name__`.
- Preserves `__doc__`.
- Preserves annotations.
- Helps debugging and documentation tools.

Always use `@functools.wraps(func)`.

---

# 15. 🎛️ DECORATORS WITH ARGUMENTS

A decorator can accept configuration.

```python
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
def say(message: str) -> None:
    print(message)
```

## Structure

```text
repeat(times) → decorator(func) → wrapper
```

Three levels are normal for parameterised decorators.

---

# 16. 🏭 THE DECORATOR FACTORY PATTERN

```python
def retry(attempts: int):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as error:
                    if attempt == attempts:
                        raise

                    print(f"Retry {attempt}: {error}")

        return wrapper

    return decorator
```

## Use Cases

- Network calls.
- Database operations.
- Flaky external services.

The factory configures behaviour once.

---

# 17. 🏛️ CLASS-BASED DECORATORS

A class can be a decorator if it implements `__call__`.

```python
class CountCalls:
    def __init__(self, func):
        functools.update_wrapper(self, func)
        self.func = func
        self.count = 0

    def __call__(self, *args, **kwargs):
        self.count += 1
        return self.func(*args, **kwargs)


@CountCalls
def greet(name: str) -> str:
    return f"Hello, {name}"
```

## When to Use

- The decorator needs state.
- You want methods and clarity.
- Configuration is complex.

---

# 18. 🥞 STACKING DECORATORS

Decorators can be applied in layers.

```python
@first
@second
def target():
    ...
```

## Equivalent To

```python
target = first(second(target))
```

## Order

The **bottom** decorator wraps first.

The **top** decorator wraps last.

```text
@first  → outermost wrapper
@second → innermost wrapper
```

---

# 19. 🔄 EXECUTION ORDER

```python
def decorate_a(func):
    def wrapper(*args, **kwargs):
        print("a before")
        result = func(*args, **kwargs)
        print("a after")
        return result

    return wrapper


def decorate_b(func):
    def wrapper(*args, **kwargs):
        print("b before")
        result = func(*args, **kwargs)
        print("b after")
        return result

    return wrapper


@decorate_a
@decorate_b
def work():
    print("working")


work()
```

## Output

```text
a before
b before
working
b after
a after
```

Stacking order is a common interview topic.

---

# 20. ⏱️ COMMON DECORATOR — TIMER

```python
import functools
import time


def timed(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"{func.__name__} took {elapsed:.4f}s")
        return result

    return wrapper
```

## Use Cases

- Profiling.
- Monitoring.
- Finding slow code.

---

# 21. 📝 COMMON DECORATOR — LOGGER

```python
import functools
import logging

logger = logging.getLogger(__name__)


def logged(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        logger.info("Calling %s", func.__name__)
        try:
            return func(*args, **kwargs)
        except Exception:
            logger.exception("Failed %s", func.__name__)
            raise

    return wrapper
```

## Benefits

- One logging policy.
- Consistent messages.
- No noise inside business logic.

---

# 22. 🔁 COMMON DECORATOR — RETRY

```python
def retry(attempts: int = 3, delay: float = 0.1):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    if attempt == attempts:
                        raise

                    time.sleep(delay * attempt)

            raise RuntimeError("Retry loop failed")

        return wrapper

    return decorator
```

## Use With Care

- Retry only transient failures.
- Avoid retrying validation errors.
- Always limit attempts.

---

# 23. 💾 COMMON DECORATOR — CACHE

```python
def cache(func):
    stored = {}

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        key = (args, tuple(sorted(kwargs.items())))

        if key not in stored:
            stored[key] = func(*args, **kwargs)

        return stored[key]

    return wrapper
```

## Caveats

- Arguments must be hashable.
- Memory grows without limits.
- Cached results can become stale.

`lru_cache` handles these better.

---

# 24. ✅ COMMON DECORATOR — VALIDATION

```python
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
```

## Why

- Validation in one place.
- Clean business logic.
- Consistent error messages.

---

# 25. 🚦 COMMON DECORATOR — RATE LIMITING

```python
def rate_limit(calls_per_second: int):
    minimum_interval = 1 / calls_per_second
    last_call = [0.0]

    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            now = time.perf_counter()
            elapsed = now - last_call[0]

            if elapsed < minimum_interval:
                time.sleep(minimum_interval - elapsed)

            last_call[0] = time.perf_counter()
            return func(*args, **kwargs)

        return wrapper

    return decorator
```

## Use Cases

- API clients.
- Scrapers.
- External services with quotas.

---

# 26. ⚡ `LRU_CACHE` IN DEPTH

```python
from functools import lru_cache


@lru_cache(maxsize=128)
def fibonacci(n: int) -> int:
    if n < 2:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)
```

## What It Does

- Caches results.
- Evicts least recently used items.
- Exposes `cache_info()` and `cache_clear()`.

```python
print(fibonacci(30))
print(fibonacci.cache_info())
```

## Requirements

Arguments must be hashable.

---

# 27. 🍛 `PARTIAL` AND CURRYING

`partial` fixes some arguments.

```python
from functools import partial


def power(base: int, exponent: int) -> int:
    return base ** exponent


square = partial(power, exponent=2)

print(square(9))
```

## Currying

Currying transforms a function into a chain
of single-argument functions.

```python
def add(a):
    def add_b(b):
        return a + b

    return add_b


print(add(2)(3))
```

`partial` is the practical alternative.

---

# 28. ➕ `REDUCE`

```python
from functools import reduce

total = reduce(lambda a, b: a + b, [1, 2, 3, 4])

print(total)
```

## Output

```text
10
```

## Guidance

Prefer `sum`, `min`, `max` when available.

Use `reduce` for genuine folds.

---

# 29. 🔀 `SINGLEDISPATCH`

`singledispatch` selects a function by argument type.

```python
from functools import singledispatch


@singledispatch
def describe(value):
    return "Unknown type"


@describe.register
def _(value: int):
    return f"Integer: {value}"


@describe.register
def _(value: str):
    return f"Text: {value}"
```

## Benefits

- Replaces long `isinstance` chains.
- Extensible without editing existing code.
- Clear type-based dispatch.

---

# 30. 🧠 HIGHER-ORDER FUNCTIONS

A higher-order function:

- Accepts a function, or
- Returns a function.

## Examples

| Function | Role |
|---|---|
| `map` | Applies a function |
| `filter` | Selects by predicate |
| `sorted(key=...)` | Extracts sort key |
| `decorator` | Wraps a function |
| `partial` | Specialises a function |

Higher-order functions enable composition.

---

# 31. 🧼 PURE FUNCTIONS

A pure function:

- Returns the same output for the same input.
- Has no side effects.
- Does not modify external state.

```python
def add(a: int, b: int) -> int:
    return a + b
```

## Benefits

- Easy to test.
- Easy to reason about.
- Safe to cache.
- Safe to parallelise.

Pure functions are the core of functional design.

---

# 32. 🧊 IMMUTABILITY AND SIDE EFFECTS

## Side Effect

Any observable change outside the function:

- Printing.
- Writing files.
- Modifying global state.
- Changing arguments.

## Immutable Style

```python
def add_item(items, item):
    return [*items, item]
```

Returns a new list instead of mutating.

## Trade-Off

Immutability improves safety
but can cost memory and speed.

Choose deliberately.

---

# 33. 🔗 FUNCTIONAL PIPELINES

```python
def pipeline(*functions):
    def run(value):
        for function in functions:
            value = function(value)

        return value

    return run
```

Usage:

```python
process = pipeline(
    str.strip,
    str.lower,
    lambda value: value.replace(" ", "-"),
)

print(process("  AI Systems Engineering  "))
```

## Benefits

- Small composable steps.
- Easy to test.
- Readable flow.

---

# 34. ⚖️ DECORATORS VS INHERITANCE

| Aspect | Decorator | Inheritance |
|---|---|---|
| Scope | Single function | Whole class |
| Flexibility | Compose freely | Fixed hierarchy |
| Boilerplate | Low | Higher |
| Best for | Cross-cutting concerns | Type relationships |

## Guidance

- Use decorators for behaviour around functions.
- Use inheritance for genuine "is-a" relationships.

Do not force either.

---

# 35. ✅ WHEN TO USE DECORATORS

Good uses:

- Logging.
- Timing.
- Caching.
- Retrying.
- Authentication.
- Validation.
- Rate limiting.
- Registering functions.

## Criteria

Use a decorator when:

- The behaviour is cross-cutting.
- It applies to many functions.
- The original function stays clean.

---

# 36. 🚫 WHEN NOT TO USE DECORATORS

Avoid when:

- Behaviour is specific to one function.
- The decorator hides important logic.
- Debugging becomes confusing.
- Stack traces become unreadable.
- The wrapper changes the function signature.

## Warning Signs

- Too many stacked decorators.
- Decorators that mutate global state.
- Decorators that swallow exceptions.

Clarity beats cleverness.

---

# 37. 🧪 TESTING DECORATORS

```python
import unittest


def test_decorator():
    @timed
    def add(a, b):
        return a + b

    assert add(2, 3) == 5
    assert add.__name__ == "add"
```

## Test

- The wrapped result is correct.
- Metadata is preserved.
- Errors propagate.
- Arguments pass through.
- Caching behaves correctly.

Decorators must not change observable behaviour
except the intended one.

---

# 38. 🐞 DEBUGGING DECORATORS

## Problems

- Errors appear inside the wrapper.
- Original names disappear without `wraps`.
- Arguments are hard to inspect.

## Techniques

- Always use `functools.wraps`.
- Print `*args` and `**kwargs` temporarily.
- Inspect `__wrapped__`.
- Test the decorator in isolation.

```python
print(add.__wrapped__)
```

---

# 39. ⚠️ COMMON MISTAKES

| Mistake | Consequence |
|---|---|
| Forgetting `functools.wraps` | Lost metadata |
| Forgetting to return the wrapper | `None` replaces the function |
| Calling the function instead of wrapping | Runs immediately |
| Wrong decorator levels | `TypeError` |
| Unhashable cache keys | `TypeError` |
| Swallowing exceptions | Silent bugs |
| Retrying permanent errors | Wasted time |

Most decorator bugs are structural.

---

# 40. 🏗️ PRACTICAL PROJECT — DECORATOR TOOLKIT

## Goal

Build a reusable toolkit of decorators.

## Requirements

1. `timed` — measure execution time.
2. `logged` — log calls and errors.
3. `retry` — retry transient failures.
4. `require_positive` — validate input.
5. `memoize` — cache results.
6. `count_calls` — track usage.
7. All preserve metadata with `wraps`.
8. All are unit tested.

## Acceptance Criteria

- Decorators compose.
- Errors propagate correctly.
- Metadata is preserved.
- Tests cover success and failure.

---

# 41. 🏋️ EXERCISES

## Exercise 1

Write a `shout` decorator.

## Exercise 2

Add `functools.wraps` to a decorator.

## Exercise 3

Write `repeat(times)`.

## Exercise 4

Write `retry(attempts)`.

## Exercise 5

Write a class-based call counter.

## Exercise 6

Stack two decorators and explain the order.

## Exercise 7

Cache a slow function with `lru_cache`.

## Exercise 8

Use `partial` to specialise a function.

## Exercise 9

Use `singledispatch` for type-based behaviour.

## Exercise 10

Build a validation decorator.

---

# 42. 📊 ASSESSMENT

Answer the following.

1. Why are functions first-class objects?
2. What is a closure?
3. What does `nonlocal` change?
4. What is a decorator?
5. What does `@decorator` do?
6. Why use `functools.wraps`?
7. Why do parameterised decorators have three levels?
8. How are stacked decorators applied?
9. What is `lru_cache`?
10. What does `partial` do?
11. What is `singledispatch`?
12. When should decorators be avoided?

## Self-Assessment

| Skill | Rating (1–10) |
|---|---|
| First-class functions | |
| Closures | |
| Basic decorators | |
| Parameterised decorators | |
| `functools` | |
| Composition | |
| Testing | |

---

# 43. 📝 REVISION NOTES

## Key Ideas

- Functions are objects.
- Closures remember enclosing variables.
- Decorators wrap functions.
- `wraps` preserves metadata.
- Parameterised decorators use a factory.
- Stacking order is bottom-up.
- `lru_cache` and `partial` are essential tools.
- Prefer clarity over cleverness.

## Quick Reference

```text
@decorator        → function wrapping
functools.wraps   → metadata preservation
nonlocal          → modify enclosing variable
lru_cache         → memoisation
partial           → fix arguments
singledispatch    → type-based dispatch
reduce            → fold a sequence
```

---

# 44. 🤖 CONNECTION TO AI ENGINEERING

Decorators appear throughout AI engineering.

| Decorator | AI Use |
|---|---|
| `@tool` | Register agent tools |
| `@app.get` | Define API endpoints |
| `@lru_cache` | Cache embeddings or lookups |
| `@retry` | Handle API rate limits |
| `@timed` | Profile inference |
| `@torch.no_grad` | Disable gradients |
| `@tf.function` | Compile TensorFlow graphs |
| `@dataclass` | Generate model containers |

## Key Insight

Frameworks use decorators to attach behaviour
without polluting model logic.

Understanding decorators makes
FastAPI, LangChain and PyTorch readable.

---

# 45. ✅ COMPLETION CHECKLIST

- [ ] I can treat functions as values.
- [ ] I can write nested functions.
- [ ] I can explain closures.
- [ ] I can use `nonlocal`.
- [ ] I can write a basic decorator.
- [ ] I use `functools.wraps`.
- [ ] I can write decorators with arguments.
- [ ] I can write class-based decorators.
- [ ] I can stack decorators correctly.
- [ ] I can implement timer and logger decorators.
- [ ] I can implement retry and cache decorators.
- [ ] I can use `lru_cache`.
- [ ] I can use `partial` and `singledispatch`.
- [ ] I can test decorated functions.
- [ ] I know when to avoid decorators.

---

<div align="center">

# WRAP. EXTEND. COMPOSE. REUSE.

### Day 24 — Decorators, Closures and Functional Tooling

*The best decorator is the one
you never notice working.*

</div>
