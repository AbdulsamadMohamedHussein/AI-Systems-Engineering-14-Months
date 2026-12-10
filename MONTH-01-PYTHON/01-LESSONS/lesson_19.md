<div align="center">

<img src="https://img.shields.io/badge/AI_SYSTEMS_ENGINEERING-DAY_19-2563EB?style=for-the-badge&logo=python&logoColor=white" />

# 🛡️ DAY 19 — ERROR HANDLING, DEBUGGING AND TESTING

### EXCEPTIONS · DEBUGGING · UNIT TESTS · RELIABILITY

<img src="https://img.shields.io/badge/PYTHON-ERROR_HANDLING-3776AB?style=for-the-badge&logo=python&logoColor=white" />
<img src="https://img.shields.io/badge/SOFTWARE_ENGINEERING-RELIABILITY-8B5CF6?style=for-the-badge" />
<img src="https://img.shields.io/badge/MONTH_01-DAY_19-16A34A?style=for-the-badge" />

<br>

**EXPECT FAILURES · HANDLE THEM · FIND CAUSES · PROVE CORRECTNESS**

*Moving from code that works once
to code that keeps working.*

</div>

---

# 📚 TABLE OF CONTENTS

1. Learning Objectives
2. Why Error Handling Matters
3. Types of Errors
4. Syntax Errors
5. Runtime Errors
6. Logical Errors
7. What Is an Exception
8. The `try` / `except` Structure
9. Catching Specific Exceptions
10. Multiple `except` Blocks
11. The `else` Clause
12. The `finally` Clause
13. Raising Exceptions
14. The `raise ... from` Chain
15. Custom Exception Hierarchies
16. Assertions
17. Common Built-in Exceptions
18. Handling File Errors
19. Handling JSON Errors
20. Handling Network and API Errors
21. Handling Database Errors
22. Retry Strategies
23. Timeouts
24. Fail Fast vs Fail Safe
25. Error Messages That Help
26. Logging Exceptions
27. Debugging Fundamentals
28. Reading Tracebacks
29. Print Debugging
30. Logging for Debugging
31. The Python Debugger (`pdb`)
32. Debugging in VS Code
33. Reproducing Bugs
34. Hypotheses and Binary Search Debugging
35. Testing Fundamentals
36. The Test Pyramid
37. Unit Testing with `unittest`
38. Common Test Assertions
39. `setUp` and `tearDown`
40. Testing Exceptions
41. Test Doubles and Mocking
42. Test Coverage
43. Test-Driven Development
44. Automation and Code Quality
45. Practical Project — Robust Student Service
46. Exercises
47. Assessment
48. Revision Notes
49. Connection to AI Engineering
50. Completion Checklist

---

# 01. 🎯 LEARNING OBJECTIVES

Welcome to Day 19.

On Day 18 we learned how to design
advanced object-oriented software.

Today we learn something equally important:

How to keep that software **correct** when things go wrong.

Real software receives bad input,
loses network connections, runs out of memory,
reads corrupted files and encounters unexpected states.

Errors are not an exception to normal operation.
Errors are part of normal operation.

## Learning Outcomes

By the end of this lesson, we should be able to:

- Distinguish syntax, runtime and logical errors.
- Read and understand tracebacks.
- Use `try`, `except`, `else` and `finally`.
- Catch specific exceptions.
- Raise exceptions deliberately.
- Build custom exception hierarchies.
- Chain exceptions for context.
- Handle file, JSON, network and database errors.
- Implement retry strategies.
- Add timeouts to external calls.
- Fail fast or degrade gracefully by design.
- Log errors professionally.
- Debug with `print`, logging and `pdb`.
- Debug inside VS Code.
- Write unit tests with `unittest`.
- Test exceptions and edge cases.
- Use test doubles.
- Apply test-driven development.
- Automate quality checks.

## Engineering Objectives

The objective is not to hide errors.

The objective is to:

- Detect errors early.
- Understand errors quickly.
- Respond to errors predictably.
- Prevent errors from reaching users silently.

Reliable software makes failures visible,
controlled and recoverable.

---

# 02. 🧠 WHY ERROR HANDLING MATTERS

Imagine a student management application.

It reads a CSV file of students.

What happens if:

- The file does not exist?
- A row is missing a column?
- A number is written as text?
- Two students share an ID?
- The disk is full during saving?

Without error handling, the program crashes
with a confusing message.

With error handling, the program:

1. Reports a clear message.
2. Skips or fixes the bad record.
3. Continues processing valid records.
4. Logs the problem for investigation.

## The Cost of Poor Error Handling

| Problem | Consequence |
|---|---|
| No error handling | Crash and data loss |
| Catching everything blindly | Hidden bugs |
| Vague messages | Slow debugging |
| No logging | Impossible to investigate |
| No tests | Regressions unnoticed |

Good error handling is a sign of maturity,
not a sign of weakness.

---

# 03. 🧩 TYPES OF ERRORS

Python errors fall into three broad categories.

| Type | When It Happens | Example |
|---|---|---|
| Syntax error | Before running | Missing colon |
| Runtime error | While running | Division by zero |
| Logical error | Code runs but is wrong | Wrong formula |

Understanding the category tells us
where to look for the fix.

---

# 04. ✍️ SYNTAX ERRORS

A syntax error means the code cannot be parsed.

```python
def greet(name)
    print("Hello", name)
```

The missing colon raises a `SyntaxError`
before the program starts.

## Characteristics

- Detected at parse time.
- Prevents the program from running.
- Easy to locate: Python reports the line.

## Fix

```python
def greet(name):
    print("Hello", name)
```

Editors highlight syntax errors immediately.

---

# 05. 💥 RUNTIME ERRORS

A runtime error occurs while the program is running.

```python
number = 10
divisor = 0

result = number / divisor
```

This raises `ZeroDivisionError`.

## Characteristics

- Detected during execution.
- May happen only for certain inputs.
- Often requires `try` / `except`.

## Common Runtime Errors

| Error | Cause |
|---|---|
| `ZeroDivisionError` | Dividing by zero |
| `TypeError` | Wrong type used |
| `ValueError` | Correct type, wrong value |
| `IndexError` | List index out of range |
| `KeyError` | Missing dictionary key |
| `FileNotFoundError` | File does not exist |

---

# 06. 🧠 LOGICAL ERRORS

A logical error means the program runs
without crashing but produces the wrong result.

```python
def average(numbers):
    return sum(numbers) / (len(numbers) + 1)
```

The extra `+ 1` makes the average wrong.

## Characteristics

- No exception is raised.
- Output is silently incorrect.
- Found through testing and inspection.

## How to Find Logical Errors

- Compare results with expected values.
- Write unit tests.
- Trace the algorithm by hand.
- Use breakpoints and inspect variables.

Logical errors are the most dangerous
because nothing tells us they exist.

---

# 07. 🚨 WHAT IS AN EXCEPTION

An exception is an object representing an error
that interrupts normal execution.

When Python encounters a problem, it "raises"
an exception.

If nothing handles it, the program stops
and prints a traceback.

## Example

```python
age = int("not a number")
```

This raises:

```text
ValueError: invalid literal for int() with base 10: 'not a number'
```

Handling it lets us respond instead of crashing.

---

# 08. 🧯 THE `try` / `except` STRUCTURE

`try` contains code that might fail.

`except` defines what to do when it fails.

```python
try:
    age = int("not a number")
except ValueError:
    print("That was not a valid number.")
```

## Flow

1. Python runs the `try` block.
2. If no error occurs, `except` is skipped.
3. If a matching error occurs, control jumps to `except`.
4. If no `except` matches, the error propagates.

---

# 09. 🎯 CATCHING SPECIFIC EXCEPTIONS

Catch the most specific exception you expect.

```python
try:
    with open("students.csv", "r", encoding="utf-8") as file:
        content = file.read()
except FileNotFoundError:
    print("The file does not exist.")
```

## Why Not Catch Everything?

```python
try:
    process_data()
except Exception:
    pass
```

This hides unrelated bugs, including typos
and programming mistakes.

Catch narrowly, and let unexpected errors surface.

---

# 10. 🧱 MULTIPLE `except` BLOCKS

Different errors may need different responses.

```python
try:
    value = int(user_input)
    result = 100 / value
except ValueError:
    print("Input must be a number.")
except ZeroDivisionError:
    print("Cannot divide by zero.")
```

## Order Matters

Place more specific exceptions before general ones.

```python
except ValueError:
    ...
except Exception:
    ...
```

---

# 11. ✅ THE `else` CLAUSE

`else` runs only if no exception occurred.

```python
try:
    value = int("42")
except ValueError:
    print("Invalid input.")
else:
    print("Conversion succeeded:", value)
```

## Why Use `else`

It separates risky code from code
that should run only on success.

This keeps the `try` block small and focused.

---

# 12. 🧹 THE `finally` CLAUSE

`finally` always runs, whether or not an error occurred.

```python
try:
    process_data()
except Exception as error:
    print("Failed:", error)
finally:
    print("Cleanup complete.")
```

## Typical Uses

- Closing files.
- Closing database connections.
- Releasing locks.
- Writing final logs.

`finally` guarantees cleanup.

---

# 13. ⬆️ RAISING EXCEPTIONS

Sometimes we detect a problem ourselves.

```python
def calculate_age(year_of_birth):
    if year_of_birth > 2026:
        raise ValueError("Year of birth cannot be in the future.")

    return 2026 - year_of_birth
```

## When to Raise

- Input violates a rule.
- A required resource is missing.
- An operation is not permitted.
- An invariant is broken.

Raising clearly is better than returning
a mysterious wrong value.

---

# 14. 🔗 THE `raise ... from` CHAIN

When converting one error into another,
keep the original cause.

```python
try:
    with open("config.json", "r", encoding="utf-8") as file:
        data = file.read()
except FileNotFoundError as error:
    raise RuntimeError("Configuration file is missing.") from error
```

## Why Chain Exceptions

- Preserves the root cause.
- Produces a clearer traceback.
- Helps debugging without losing information.

---

# 15. 🏗️ CUSTOM EXCEPTION HIERARCHIES

Define a base error for your application.

```python
class ApplicationError(Exception):
    """Base class for application errors."""

class ValidationError(ApplicationError):
    """Invalid input."""

class NotFoundError(ApplicationError):
    """Requested record is missing."""
```

## Benefits

- Callers can catch the whole family.
- Specific errors remain distinguishable.
- Error handling becomes expressive.

```python
try:
    register_student("")
except ValidationError as error:
    print("Validation problem:", error)
```

---

# 16. 🧪 ASSERTIONS

An assertion checks an internal condition
that should always be true.

```python
def divide(a, b):
    assert b != 0, "Divisor must not be zero."
    return a / b
```

## Important Caveat

Assertions can be disabled with the `-O` flag.

Never use assertions for validating user input.

Use assertions for developer assumptions,
and use exceptions for runtime rules.

---

# 17. 📚 COMMON BUILT-IN EXCEPTIONS

| Exception | Typical Cause |
|---|---|
| `ValueError` | Wrong value for a type |
| `TypeError` | Wrong type |
| `KeyError` | Missing key |
| `IndexError` | Index out of range |
| `AttributeError` | Missing attribute |
| `FileNotFoundError` | Missing file |
| `PermissionError` | Access denied |
| `ZeroDivisionError` | Division by zero |
| `TimeoutError` | Operation took too long |
| `ConnectionError` | Network problem |

Knowing these names helps us read tracebacks
and choose precise handling.

---

# 18. 📂 HANDLING FILE ERRORS

```python
def read_text(path):
    try:
        with open(path, "r", encoding="utf-8") as file:
            return file.read()
    except FileNotFoundError:
        print("File not found:", path)
        return ""
    except PermissionError:
        print("Permission denied:", path)
        return ""
```

## Best Practices

- Always specify encoding.
- Use `with` for automatic closing.
- Handle missing and unreadable files separately.
- Never assume a file exists.

---

# 19. 🧾 HANDLING JSON ERRORS

```python
import json

def load_json(text):
    try:
        return json.loads(text)
    except json.JSONDecodeError as error:
        print("Invalid JSON at line", error.lineno)
        return None
```

## Common Problems

- Trailing commas.
- Single quotes instead of double quotes.
- Empty file.
- Unexpected structure.

Always validate the structure after parsing.

---

# 20. 🌐 HANDLING NETWORK AND API ERRORS

Network calls fail for many reasons.

```python
try:
    response = api_client.fetch_students()
except ConnectionError:
    print("Network unavailable.")
except TimeoutError:
    print("The request timed out.")
```

## API-Specific Concerns

- HTTP 4xx = client problem.
- HTTP 5xx = server problem.
- Rate limits require backoff.
- Response may not match the expected schema.

Treat external systems as unreliable.

---

# 21. 🗄️ HANDLING DATABASE ERRORS

```python
import sqlite3

try:
    with sqlite3.connect("app.db") as connection:
        connection.execute(
            "INSERT INTO students (name) VALUES (?)",
            ("Ahmed",),
        )
except sqlite3.IntegrityError:
    print("Duplicate or invalid record.")
except sqlite3.OperationalError:
    print("Database operation failed.")
```

## Best Practices

- Use parameterised queries.
- Use transactions.
- Roll back on failure.
- Close connections reliably.

---

# 22. 🔁 RETRY STRATEGIES

Some failures are temporary.

A retry can succeed where the first attempt failed.

```python
import time

def retry(func, attempts=3, delay=0.5):
    for attempt in range(1, attempts + 1):
        try:
            return func()
        except ConnectionError:
            if attempt == attempts:
                raise

            time.sleep(delay * attempt)
```

## Retry Guidelines

- Retry only transient failures.
- Use increasing delays (backoff).
- Limit the number of attempts.
- Do not retry validation errors.

Retrying the wrong errors hides real problems.

---

# 23. ⏱️ TIMEOUTS

Never wait forever.

A timeout defines the maximum acceptable wait.

```python
import socket

socket.setdefaulttimeout(5.0)
```

## Why Timeouts Matter

- Prevent hanging applications.
- Protect shared resources.
- Improve user experience.
- Make failures predictable.

Every external call should have a timeout.

---

# 24. ⚖️ FAIL FAST VS FAIL SAFE

Two strategies for handling failure.

## Fail Fast

Stop immediately when something is wrong.

Best when:

- Data integrity is critical.
- Continuing would cause worse damage.

## Fail Safe

Degrade gracefully and keep running.

Best when:

- Partial service is still useful.
- The failure is recoverable.

## Choosing

The choice is a design decision,
not a default. Document it clearly.

---

# 25. 💬 ERROR MESSAGES THAT HELP

A good error message explains:

1. What happened.
2. Where it happened.
3. What to do next.

## Poor Message

```text
Error.
```

## Better Message

```text
Could not load students.csv: file not found.
Check that the file exists in the data folder.
```

Good messages reduce debugging time dramatically.

---

# 26. 📝 LOGGING EXCEPTIONS

Logging is better than printing for real applications.

```python
import logging

logger = logging.getLogger(__name__)

try:
    process_data()
except Exception:
    logger.exception("Processing failed")
```

`logger.exception` records the full traceback
automatically.

## Logging Rules

- Log at the right level.
- Include context, not secrets.
- Do not log the same error twice.
- Use structured messages.

---

# 27. 🐞 DEBUGGING FUNDAMENTALS

Debugging is a systematic investigation.

The goal is to find the root cause,
not just make the symptom disappear.

## A Reliable Process

1. Reproduce the problem.
2. Observe the actual behaviour.
3. Form a hypothesis.
4. Test the hypothesis.
5. Fix the cause.
6. Verify the fix.
7. Add a test to prevent regression.

Skilled debugging is disciplined, not lucky.

---

# 28. 🧾 READING TRACEBACKS

A traceback shows the path to the error.

```text
Traceback (most recent call last):
  File "main.py", line 12, in <module>
    process()
  File "main.py", line 8, in process
    result = divide(10, 0)
ZeroDivisionError: division by zero
```

## How to Read It

- Read from the bottom up: the error type.
- Find the deepest line in your code.
- Check the values involved.
- Follow the call chain upward.

The last line usually names the error.
The frames above show how we got there.

---

# 29. 🖨️ PRINT DEBUGGING

Simple and effective for small problems.

```python
print("DEBUG value:", value)
print("DEBUG type:", type(value))
```

## Tips

- Print variable names, not just values.
- Print at key checkpoints.
- Remove debug prints before committing.
- Prefer logging for anything lasting.

---

# 30. 📊 LOGGING FOR DEBUGGING

Logging can replace scattered prints.

```python
import logging

logging.basicConfig(level=logging.DEBUG)

logger = logging.getLogger(__name__)

logger.debug("Processing record %s", record_id)
```

## Advantages

- Configurable verbosity.
- Timestamps.
- Module names.
- Easy to disable in production.

---

# 31. 🛠️ THE PYTHON DEBUGGER (`pdb`)

`pdb` lets us pause and inspect a running program.

```python
import pdb

def calculate(values):
    pdb.set_trace()
    return sum(values) / len(values)
```

Or simply:

```python
breakpoint()
```

## Useful Commands

| Command | Action |
|---|---|
| `n` | Next line |
| `s` | Step into |
| `c` | Continue |
| `p expr` | Print expression |
| `l` | List source |
| `q` | Quit |

The debugger reveals state that prints cannot.

---

# 32. 🧭 DEBUGGING IN VS CODE

VS Code provides a visual debugger.

## Basic Workflow

1. Open the Run and Debug panel.
2. Create a launch configuration.
3. Set breakpoints by clicking the gutter.
4. Start debugging.
5. Inspect variables in the sidebar.
6. Step through code.

## Advantages

- Visual call stack.
- Watch expressions.
- Conditional breakpoints.
- Integrated terminal.

This is usually the fastest way
to understand complex bugs.

---

# 33. 🔁 REPRODUCING BUGS

A bug is not fixed until it can be reproduced.

## Reproduction Means

- The same input.
- The same environment.
- The same steps.
- The same result.

Once reproducible, the bug can be investigated
and a regression test can be written.

---

# 34. 🔍 HYPOTHESES AND BINARY SEARCH DEBUGGING

Good debugging is scientific.

## Form a Hypothesis

"The error happens because the list is empty."

## Test It

Add a check or a breakpoint and observe.

## Binary Search Debugging

When unsure where a problem begins:

1. Check the middle of the process.
2. Is the state correct there?
3. If yes, the bug is later.
4. If no, the bug is earlier.
5. Repeat until the cause is found.

This quickly narrows large code paths.

---

# 35. 🧪 TESTING FUNDAMENTALS

A test is an automated check of behaviour.

## Why Tests Matter

- Catch regressions.
- Document expected behaviour.
- Enable safe refactoring.
- Increase confidence.
- Reduce manual checking.

## What Makes a Good Test

- Fast.
- Independent.
- Deterministic.
- Focused on one behaviour.
- Readable.

---

# 36. 🔺 THE TEST PYRAMID

```text
        ▲
       / \
      /   \      End-to-end tests (few)
     /─────\
    /       \    Integration tests (some)
   /─────────\
  /           \  Unit tests (many)
 /─────────────\
```

## Layers

| Layer | Scope | Speed |
|---|---|---|
| Unit | One function or class | Fast |
| Integration | Multiple components | Medium |
| End-to-end | Whole system | Slow |

Most tests should be unit tests.

---

# 37. 🧱 UNIT TESTING WITH `unittest`

```python
import unittest

def add(a, b):
    return a + b

class TestAdd(unittest.TestCase):
    def test_adds_positive_numbers(self):
        self.assertEqual(add(2, 3), 5)

    def test_adds_negative_numbers(self):
        self.assertEqual(add(-2, -3), -5)
```

Run:

```bash
python -m unittest
```

## Structure

- Arrange: prepare inputs.
- Act: call the code.
- Assert: check the result.

---

# 38. ✅ COMMON TEST ASSERTIONS

| Assertion | Checks |
|---|---|
| `assertEqual(a, b)` | a equals b |
| `assertNotEqual(a, b)` | a differs from b |
| `assertTrue(x)` | x is truthy |
| `assertFalse(x)` | x is falsy |
| `assertIsNone(x)` | x is None |
| `assertIn(a, b)` | a is in b |
| `assertRaises(Error)` | error is raised |

Choose the most specific assertion available.

---

# 39. 🔧 `setUp` AND `tearDown`

`setUp` runs before each test.

`tearDown` runs after each test.

```python
class TestService(unittest.TestCase):
    def setUp(self):
        self.service = StudentService()

    def tearDown(self):
        self.service.clear()
```

## Why Use Them

- Build fresh state per test.
- Avoid shared mutable state.
- Keep tests independent.

---

# 40. 🚨 TESTING EXCEPTIONS

Verify that invalid input raises the right error.

```python
class TestValidation(unittest.TestCase):
    def test_rejects_empty_name(self):
        with self.assertRaises(ValidationError):
            register_student("")
```

## Test Both Paths

- Valid input produces the expected result.
- Invalid input raises the expected error.

Testing errors is as important
as testing success.

---

# 41. 🎭 TEST DOUBLES AND MOCKING

Replace slow or external dependencies in tests.

```python
class StubRepository:
    def list_all(self):
        return ["sample", "sample"]
```

## Using a Stub

```python
service = StudentService(StubRepository())

self.assertEqual(len(service.list_all()), 2)
```

## When to Use Doubles

- Avoid network calls.
- Avoid databases.
- Control randomness.
- Simulate failures.

---

# 42. 📏 TEST COVERAGE

Coverage measures how much code tests execute.

```bash
python -m coverage run -m unittest
python -m coverage report
```

## Interpreting Coverage

- 100% coverage does not mean perfect tests.
- Low coverage reveals untested areas.
- Focus on important logic, not just numbers.

Coverage is a guide, not a goal.

---

# 43. 🔄 TEST-DRIVEN DEVELOPMENT

TDD writes tests before implementation.

## The Cycle

1. Red: write a failing test.
2. Green: write the minimum code to pass.
3. Refactor: improve the code.

## Benefits

- Clear requirements.
- Smaller, focused code.
- Built-in regression safety.
- Better design.

## Example

Write a test for `calculate_average([])` first.
Then implement the behaviour.

---

# 44. ⚙️ AUTOMATION AND CODE QUALITY

Automate checks so mistakes are caught early.

## Recommended Tools

| Tool | Purpose |
|---|---|
| `unittest` / `pytest` | Testing |
| `mypy` | Static type checks |
| `flake8` | Style and errors |
| `black` | Formatting |
| `coverage` | Test coverage |
| GitHub Actions | Continuous integration |

## Continuous Integration

Every push can run tests automatically.

This prevents broken code from being merged
without notice.

---

# 45. 🏗️ PRACTICAL PROJECT — ROBUST STUDENT SERVICE

## Goal

Build a student service that behaves reliably
under invalid input and failure.

## Requirements

1. Custom exception hierarchy.
2. Input validation.
3. Repository abstraction.
4. Retry for a simulated external check.
5. Logging of failures.
6. Unit tests for success and failure.
7. Clear error messages.

## Suggested Structure

```text
student_service/
├── app/
│   ├── exceptions.py
│   ├── models.py
│   ├── repositories.py
│   ├── services.py
│   └── main.py
└── tests/
    └── test_services.py
```

## Acceptance Criteria

- Invalid input never crashes the program.
- Every failure is logged.
- Every rule has at least one test.
- The code explains failures clearly.

---

# 46. 🏋️ EXERCISES

## Exercise 1 — Traceback Reading

Run a program that raises an error
and explain each line of the traceback.

## Exercise 2 — Specific Handling

Rewrite a broad `except Exception`
into specific handlers.

## Exercise 3 — Custom Exceptions

Create a hierarchy for a library system.

## Exercise 4 — `finally`

Ensure a file is always closed
even when an error occurs.

## Exercise 5 — Retry

Write a retry helper with a maximum attempt count.

## Exercise 6 — Timeout

Add a timeout to a simulated external call.

## Exercise 7 — Logging

Replace `print` debugging with `logging`.

## Exercise 8 — Unit Tests

Write five tests for a calculator.

## Exercise 9 — Exception Tests

Write tests that verify validation errors.

## Exercise 10 — TDD

Write a failing test first,
then implement the feature.

---

# 47. 📊 ASSESSMENT

Answer the following.

1. What are the three types of errors?
2. Why is catching `Exception` everywhere risky?
3. What does `else` do in a `try` statement?
4. What does `finally` guarantee?
5. Why chain exceptions?
6. When should we not use assertions?
7. Why do external calls need timeouts?
8. What is the difference between fail fast and fail safe?
9. How do we read a traceback?
10. What is the scientific debugging process?
11. What makes a good unit test?
12. What are `setUp` and `tearDown` used for?
13. How do we test that an error is raised?
14. Why use test doubles?
15. What is test-driven development?

## Self-Assessment

| Skill | Rating (1–10) |
|---|---|
| Reading tracebacks | |
| Exception handling | |
| Custom exceptions | |
| Logging | |
| Debugging | |
| Unit testing | |
| Testing errors | |
| Test coverage | |
| TDD | |

---

# 48. 📝 REVISION NOTES

## Key Ideas

- Errors are normal, not exceptional.
- Catch narrowly and specifically.
- Raise errors early with clear messages.
- Always clean up with `finally` or context managers.
- Log failures with context.
- Debug systematically, not randomly.
- Test behaviour, including failures.
- Keep tests fast and independent.

## Quick Reference

```text
try / except   → handle errors
else           → run when no error
finally        → always run cleanup
raise          → signal a problem
raise ... from → preserve the cause
assert         → internal assumption
logger.exception → log traceback
unittest       → automated tests
assertRaises   → verify an error
setUp/tearDown → fresh test state
```

---

# 49. 🤖 CONNECTION TO AI ENGINEERING

AI systems fail in many ways.

| Failure | Handling Strategy |
|---|---|
| Missing dataset file | Validate paths and raise clear errors |
| Corrupted JSON/CSV | Parse defensively and report line numbers |
| API rate limit | Retry with exponential backoff |
| Model timeout | Enforce timeouts |
| Invalid model output | Validate schema before use |
| GPU out of memory | Catch and reduce batch size |
| Vector database outage | Degrade gracefully |
| Prompt injection | Validate and sanitise input |

A production AI pipeline must:

- Log every failure.
- Retry transient errors.
- Reject invalid data early.
- Keep partial results when safe.
- Be covered by tests.

Reliability is what turns a notebook
into a usable AI product.

---

# 50. ✅ COMPLETION CHECKLIST

- [ ] I can distinguish syntax, runtime and logical errors.
- [ ] I can read a traceback from top to bottom.
- [ ] I can use `try`, `except`, `else` and `finally`.
- [ ] I catch specific exceptions.
- [ ] I can raise exceptions with clear messages.
- [ ] I can chain exceptions.
- [ ] I can design a custom exception hierarchy.
- [ ] I know when not to use assertions.
- [ ] I can handle file, JSON, network and database errors.
- [ ] I can implement retries with backoff.
- [ ] I add timeouts to external calls.
- [ ] I choose between fail fast and fail safe.
- [ ] I log exceptions with context.
- [ ] I can debug with `print`, logging and `pdb`.
- [ ] I can debug inside VS Code.
- [ ] I can write unit tests with `unittest`.
- [ ] I can test exceptions.
- [ ] I can use test doubles.
- [ ] I understand the test pyramid.
- [ ] I can apply test-driven development.

---

<div align="center">

# EXPECT FAILURES. HANDLE THEM. PROVE CORRECTNESS.

### Day 19 — Error Handling, Debugging and Testing

*Software that never fails does not exist.
Software that fails clearly, safely
and sensibly does.*

</div>
