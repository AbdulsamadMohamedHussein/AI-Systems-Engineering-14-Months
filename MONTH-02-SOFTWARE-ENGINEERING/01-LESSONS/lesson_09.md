<div align="center">

<img src="https://img.shields.io/badge/MONTH_02-SOFTWARE_ENGINEERING-2563EB?style=for-the-badge" />

# DAY 09 — ERROR HANDLING AT BOUNDARIES

### EXCEPTION TAXONOMY · TRANSLATION · FAIL-FAST

<img src="https://img.shields.io/badge/PYTHON-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white" />
<img src="https://img.shields.io/badge/WEEK-02_CLEAN_CODE-2563EB?style=for-the-badge" />
<img src="https://img.shields.io/badge/MONTH-02-DAY_09-16A34A?style=for-the-badge" />

<br>

**RAISE ONCE · TRANSLATE ONCE · EXIT HONESTLY**

*An error message is a sentence written for someone having a bad day.
Today you decide who that person is.*

</div>

---

# TABLE OF CONTENTS

1. Learning Objectives
2. Errors Are Part of the Interface
3. Three Sources of Failure
4. One Root, Few Branches
5. Naming and Payload
6. Raise With Context
7. Never `raise Exception`
8. Fail Fast or Recover
9. Catch Narrowly
10. The Bare Except Problem
11. Swallowing, Logging and Chaining
12. Translate at the Boundary
13. Don't Leak Internals
14. CLI Exit Codes
15. HTTP Status Mapping
16. Retries, Timeouts and Idempotency
17. Partial Failure
18. Validation vs Business Rules
19. Not Found vs Empty
20. Custom Exception Design
21. Logging: One Failure, One Log
22. Fail Fast at Startup
23. Testing Error Paths
24. Graceful Degradation
25. The Program and Scanner You Built
26. Anti-Patterns
27. Cheat Sheet
28. Exercises
29. Assessment
30. What Comes Next
31. Revision Notes
32. Completion Checklist

---

# 1. LEARNING OBJECTIVES

By the end of today you can:

- Classify any failure as user fault, infrastructure fault, or bug.
- Design a small exception hierarchy with a single root.
- Translate errors exactly once, at the boundary.
- Choose an exit code or HTTP status with a reason, not by habit.
- Decide what to retry, what to fail, and what to degrade.
- Test the failure paths, not just the happy one.

---

# 2. ERRORS ARE PART OF THE INTERFACE

Day 08 ended with "not found is not a value". Today extends that: **every failure mode is
part of the contract**, whether you documented it or not.

```python
def add_reading(text: str, repo) -> int: ...
```

Callers need to know: what if `text` is not a number? What if the database is down? What if
the row already exists? If the answer is "it raises something", the type says nothing and
the caller guesses.

A good failure contract is three questions answered in code:

| Question | Answered by |
|---|---|
| What can go wrong? | the exception hierarchy |
| Who is responsible? | which branch it belongs to |
| What should the caller do? | retry, fix input, or surface it |

---

# 3. THREE SOURCES OF FAILURE

Group by **who can fix it**, because that determines the response:

| Source | Example | Who fixes | Response |
|---|---|---|---|
| **User fault** | `"abc"` where a number is required | the caller | 4xx, immediate message, no retry |
| **Infrastructure** | database down, API timeout | us / the vendor | 5xx, retry or degrade |
| **Bug** | `KeyError`, `NoneType`, off-by-one | we do, in code | 5xx, log loudly, never retry blindly |

This classification is the whole lesson. A taxonomy that mixes them produces two failures:
a user typo that pages the on-call engineer, or a database outage reported to the user as
"invalid input".

---

# 4. ONE ROOT, FEW BRANCHES

```text
AppError                     exit 1   500
├── ValidationError          exit 2   422
├── NotFoundError            exit 4   404
└── ServiceError             exit 3   503
    ├── StorageError
    └── ExternalServiceError
```

Rules:

- **One root** per application, so a boundary can catch "our errors" in one clause.
- **Few branches** — four or five. If you have twelve, most are the same failure with a
  different noun; use the context field instead (section 5).
- **No orphans**: never raise a bare `Exception` from your own code (section 7).
- **Inherit by responsibility**, not by layer. `StorageError` is a `ServiceError` because
  both mean "not the caller's fault", not because both touch the database.

---

# 5. NAMING AND PAYLOAD

The class name is the category; the payload is the detail:

```python
raise ValidationError("quantity must be greater than zero", field="quantity", given=0)
```

| Part | Purpose | Audience |
|---|---|---|
| type | the category, catchable | code |
| message | a sentence a human can act on | user / log |
| context | structured facts (`field`, `given`, `id`) | log, monitoring |

Message rules:

- One sentence, no stack-trace vocabulary, no blame ("quantity must be greater than zero",
  not "you entered something invalid").
- Say **what is wrong and what is allowed**: `"quantity must be between 1 and 999"`.
- Never put secrets, file paths, or SQL in the message (section 13).

---

# 6. RAISE WITH CONTEXT

An exception without context costs a support ticket:

```python
# before: which row? which file?
raise StorageError("could not write")

# after
raise StorageError("could not write the reading", table="readings", record_id=record_id)
```

Also raise **where you know the fact**, not three frames up where you are guessing. The
place that opens the file knows the path; the CLI does not.

---

# 7. NEVER `raise Exception`

```python
raise Exception("failed")                   # uncatchable by category
raise AppError("failed")                    # still too vague
raise ValidationError("quantity is empty")  # catchable, actionable
```

Raising a bare `Exception` forces every caller to catch everything — which means they will
catch nothing — and it makes your taxonomy pointless. `E004` in today's scanner.

The one exception is `raise` (bare) inside an `except` block, which re-raises the original.
That is correct and idiomatic.

---

# 8. FAIL FAST OR RECOVER

Two honest strategies, chosen per situation:

**Fail fast** — refuse to continue in an unknown state:

- configuration missing at startup,
- a migration that cannot run,
- a payment that might have been double-charged.

**Recover** — continue with reduced capability:

- a recommendation panel that can render empty,
- a non-critical cache that can be bypassed,
- a report that can be generated without the optional chart.

The dangerous middle: continuing after an error with a half-initialised object, because
the next 200 lines will produce a confusing `AttributeError` instead of the real cause.

Rule: if you cannot describe what "degraded" means for this feature, fail fast.

---

# 9. CATCH NARROWLY

```python
# too broad
try:
    value = int(text)
except Exception:
    value = 0

# precise
try:
    value = int(text)
except ValueError:
    value = 0
```

Catching broadly has three costs: it hides bugs, it hides `KeyboardInterrupt` and
`SystemExit` (which are not `Exception` subclasses but are caught by a bare `except`), and
it makes the code path untestable because you cannot trigger the specific failure.

Catch the type you can name, and handle it for a reason you can state.

---

# 10. THE BARE EXCEPT PROBLEM

```python
try:
    risky()
except:            # E001
    pass
```

This catches **everything** — including `KeyboardInterrupt`, `SystemExit`, and the
`AttributeError` from your own typo three lines earlier. In a long-running process it
converts a loud failure into a silent one, and silent failures are eventually data loss.

If you genuinely need a catch-all, it belongs in exactly one place: the outer boundary
(section 12), and it must log.

---

# 11. SWALLOWING, LOGGING AND CHAINING

| Pattern | Verdict |
|---|---|
| `except X: pass` | almost always wrong (`E002`) |
| `except X: log.warning(...)` | acceptable if you truly continue |
| `except X as e: raise Y(...) from e` | correct translation, keeps the cause |
| `except X: raise` | correct re-raise, keeps the traceback |
| `except X: raise Y(...)` | loses the cause — add `from e` |

Chaining matters in production: `ValidationError: quantity is empty` is what the user sees;
the traceback should still contain the original `ValueError` that caused it.

---

# 12. TRANSLATE AT THE BOUNDARY

Translate **once**, where the layer changes vocabulary:

```text
domain        raises ValidationError("quantity is empty")
storage       raises StorageError("could not write the reading")
service       lets both through — it speaks the same language
cli / http    catches, formats, chooses an exit code or status
```

```python
try:
    total = add_reading(args[0], repository)
except ValidationError as error:
    print(f"invalid input: {error.message}")
    return error.exit_code
except ServiceError as error:
    print(f"temporarily unavailable: {error.message}")
    return error.exit_code
except Exception as error:
    print(f"unexpected failure ({type(error).__name__}); nothing was changed")
    return 1
```

What the boundary must **not** do: catch and re-raise the same type (pointless), catch three
types and return the same status (the taxonomy becomes decoration), or print a traceback to
a user.

---

# 13. DON'T LEAK INTERNALS

Internal detail in an error message is a security and UX problem:

| Leak | Risk |
|---|---|
| SQL text | schema disclosure, injection hints |
| file paths | server layout, username |
| stack trace to a user | implementation detail, no action |
| `KeyError: 'valu'` | tells the attacker your column names |

Boundary rule: **log the detail, show the category**. The user gets "temporarily
unavailable"; the log gets the exception, the request id, and the context dict.

---

# 14. CLI EXIT CODES

Exit codes are the CLI's status taxonomy — scripts depend on them:

| Code | Meaning | Example |
|---|---|---|
| 0 | success | reading stored |
| 1 | unexpected failure (bug) | `KeyError` |
| 2 | usage or validation error | `abc` where a number is required |
| 3 | dependency unavailable | database down |
| 4 | not found | requested report does not exist |

Rules:

- Keep them **stable** — someone's CI job will depend on them.
- One code per category, never "2 for validation, sometimes 3".
- `2` for usage errors is a near-universal convention; follow it.
- Print the message to **stderr**, keep stdout for data.

---

# 15. HTTP STATUS MAPPING

The same taxonomy, mapped:

| Failure | Status | Body |
|---|---|---|
| validation | 422 (or 400) | `{"field": "quantity", "message": "must be greater than zero"}` |
| not found | 404 | `{"message": "report not found"}` |
| dependency down | 503 | `{"message": "temporarily unavailable"}` + `Retry-After` |
| conflict (version) | 409 | `{"message": "modified since you loaded it"}` |
| bug | 500 | `{"message": "unexpected failure", "request_id": "..."}` |

Two mistakes worth naming: returning 200 with `{"error": ...}` (breaks every client), and
returning 500 for a validation error (pages the wrong person).

---

# 16. RETRIES, TIMEOUTS AND IDEMPOTENCY

Retry only **transient** failures, and only if the operation is **idempotent**:

| Situation | Retry? |
|---|---|
| timeout on a GET | yes, with backoff |
| 503 from a dependency | yes, with backoff + jitter |
| 422 validation | never — the input will not change |
| 500 from your own code | no — retrying a bug multiplies it |
| payment capture | only with an idempotency key |

Rules:

- Every external call gets a **timeout**. No timeout means a hung job and a stuck user.
- Exponential backoff with jitter; cap attempts (3 is typical).
- Log the attempt number; "retried 3 times" in the log is worth a lot at 3 a.m.
- An idempotency key makes a retried write safe — the server recognises the repeat.

---

# 17. PARTIAL FAILURE

Batch operations fail partially:

```text
imported 8 of 10 rows; 2 rejected:
  row 4: quantity must be greater than zero
  row 7: duplicate reading for 2026-12-24
```

Design decisions to make explicitly:

- **All or nothing** (transaction): simple, but one bad row blocks the batch.
- **Best effort** (collect errors): better UX, requires the caller to read the result.
- **Hybrid**: validate everything first, then write only if all rows pass.

Whichever you choose, return the failures as data — a list of `(row, reason)` — not as one
exception that hides the other nine.

---

# 18. VALIDATION VS BUSINESS RULES

Both can raise `ValidationError`, but they are different questions:

| Kind | Question | Example |
|---|---|---|
| Validation | is this well-formed? | "quantity" is not a number |
| Business rule | is this allowed? | cannot book 30 days in the past |

Keep them separate in code, even if the exception type is shared, because:

- validation is cheap, local, and testable without a database,
- business rules need state (existing bookings, permissions, limits).

A boundary that runs both in one 200-line function is untestable. Validate shape, then
apply rules.

---

# 19. NOT FOUND VS EMPTY

| Situation | Response |
|---|---|
| the collection is empty | `200`, `[]` — success |
| the specific resource does not exist | `404` |
| a search returns nothing | `200`, `[]` with a note |
| the resource was deleted by someone else | `409` or `404` per your contract |

Returning 404 for "no rows matched your filter" is a classic API bug: the endpoint exists,
the collection is simply empty. Day 08's `find_row` distinction applies to HTTP directly.

---

# 20. CUSTOM EXCEPTION DESIGN

```python
class AppError(Exception):
    """Base class for every error this application raises on purpose."""

    exit_code = 1
    http_status = 500

    def __init__(self, message: str, **context):
        super().__init__(message)
        self.message = message
        self.context = context
```

Why this shape:

- `exit_code` / `http_status` live with the class, so the boundary does not need a mapping
  table that drifts.
- `context` keeps structured facts without inventing a class per field.
- `super().__init__(message)` keeps `str(error)` and logging sane.
- A `as_dict()` method lets the boundary serialise without knowing the class.

Avoid: exceptions that carry database connections, exceptions with required positional
arguments (it makes re-raising awkward), and deep hierarchies nobody catches.

---

# 21. LOGGING: ONE FAILURE, ONE LOG

```python
except ServiceError as error:
    logger.warning("storage unavailable", extra=error.context)
    return error.exit_code
```

Rules:

- Log **once**, at the boundary, not in every layer. Five logs for one failure is noise.
- Log level follows the taxonomy: `warning` for expected failures, `error` for bugs.
- Include a request id or correlation id — the only way to connect a user report to a log.
- Never log the exception and also raise it (double logging); choose one place.

---

# 22. FAIL FAST AT STARTUP

Configuration errors should stop the process before it serves one request:

```python
def load_settings(env: dict) -> Settings:
    missing = [key for key in ("DATABASE_URL", "API_TOKEN") if not env.get(key)]
    if missing:
        raise AppError("missing configuration", keys=missing)
    return Settings(database_url=env["DATABASE_URL"], api_token=env["API_TOKEN"])
```

A process that starts with half a configuration fails later, in a request, at 2 a.m., with a
message that names a symptom instead of the cause.

---

# 23. TESTING ERROR PATHS

Happy-path tests are the easy half. For each failure branch:

```python
def test_quantity_must_be_a_number():
    with pytest.raises(ValidationError) as caught:
        parse_quantity("abc")
    assert caught.value.context["field"] == "quantity"
```

Checklist per failure:

- the **type** raised (so callers can rely on it),
- the **message** (so users can act),
- the **context** (so logs are useful),
- the **exit code / status** at the boundary,
- that internals did **not** leak.

Today's harness does exactly this for six scenarios, including a deliberate `KeyError`.

---

# 24. GRACEFUL DEGRADATION

When a dependency is down, decide in advance what the product does:

| Feature | If dependency fails |
|---|---|
| recommendations | hide the panel |
| exchange rate | use the last known rate, mark it stale |
| report totals | serve cached values with a timestamp |
| checkout | fail the request (never guess money) |

Implementation pieces: timeouts, a fallback value, a cache with an age, and a metric so you
notice you are degraded. A circuit breaker (stop calling a failing dependency for a while)
belongs here too once you have more than one caller.

---

# 25. THE PROGRAM AND SCANNER YOU BUILT

`lesson_09.py` contains a working three-layer program and a harness that proves each path:

```text
PASS  valid input        exit 0  total readings: 5
PASS  empty input        exit 2  invalid input: quantity is empty
PASS  not a number       exit 2  invalid input: quantity must be a whole number
PASS  zero               exit 2  invalid input: quantity must be greater than zero
PASS  storage failure    exit 3  temporarily unavailable: could not write the reading
PASS  programming bug    exit 1  unexpected failure (KeyError); nothing was changed
PASS  bug message hides internals
```

Note the last scenario: an accidental `KeyError` becomes exit 1 with a generic sentence —
the class name for the log, nothing internal for the user.

The scanner reports four exception smells:

| Code | Finding |
|---|---|
| `E001` | bare `except` catches everything, including Ctrl-C |
| `E002` | `except Exception: pass` swallows failures |
| `E003` | empty except block |
| `E004` | raises bare `Exception` instead of a named type |

```text
BEFORE · loader.py: 3 finding(s)
  E004  line 10  raises bare Exception; raise a named type
  E001  line 4   bare except catches everything, including Ctrl-C
  E002  line 8   swallows Exception with pass

AFTER · loader.py: 0 finding(s)
```

```bash
python lesson_09.py                # run the harness
python lesson_09.py --cli 5        # see the real CLI path
python lesson_09.py --path src/    # scan your own code
```

---

# 26. ANTI-PATTERNS

| Anti-pattern | Cost | Fix |
|---|---|---|
| Bare `except: pass` | silent data loss | catch narrowly, log, or fail |
| `raise Exception(...)` | uncatchable by category | named type |
| Catching then re-raising the same thing | noise, no value | delete the block |
| One 500 for every failure | wrong person paged | map by taxonomy |
| Traceback shown to a user | leaks internals | log detail, show category |
| Retrying a validation error | useless load, slow failure | retry only transient |
| No timeout on an HTTP call | hung worker | set a timeout everywhere |
| Logging in every layer | five logs per failure | log once at the boundary |
| `{}` as a cache of "not found" | ambiguity forever | `\| None` or raise (Day 08) |

---

# 27. CHEAT SHEET

```python
class AppError(Exception):
    exit_code, http_status = 1, 500
    def __init__(self, message, **context): ...

class ValidationError(AppError): exit_code, http_status = 2, 422
class NotFoundError(AppError):   exit_code, http_status = 4, 404
class ServiceError(AppError):    exit_code, http_status = 3, 503

# translate once
try:
    result = use_case(args)
except ValidationError as error:
    return respond(422, error)
except ServiceError as error:
    return respond(503, error)
except Exception:
    logger.exception("unexpected")
    return respond(500, AppError("unexpected failure"))
```

```bash
python lesson_09.py                # harness: six failure paths
python lesson_09.py --path src/    # exception smells
```

---

# 28. EXERCISES

1. **Classify.** Take five recent incidents or bugs and label each user fault,
   infrastructure, or bug. Note which ones produced the wrong response.
2. **Taxonomy.** Write a four-branch hierarchy for your capstone with `exit_code` and
   `http_status`, then use it in two call sites.
3. **Translate once.** Find a place where errors are caught twice; collapse it to the
   boundary.
4. **Leak audit.** Grep your error messages for paths, SQL, and class names shown to users.
5. **Timeout drill.** Add a timeout to an external call and simulate the failure; confirm
   the message and log are correct.
6. **Scan.** Run `lesson_09.py --path` on the Month 1 capstone and fix every `E001`/`E002`.

---

# 29. ASSESSMENT

1. Name the three sources of failure and the response each one deserves.
2. Why one root exception class, and why few branches?
3. What belongs in the exception message versus its context?
4. Why is `except:` in a long-running service dangerous?
5. Where should translation happen, and what must the boundary not do?
6. Which failures should never be retried, and why?
7. Give the exit code for validation, infrastructure and not-found in a CLI.
8. Which smell code catches `raise Exception("failed")`?

---

# 30. WHAT COMES NEXT

Day 10 — **Refactoring I: code smells, extract, inline, move.**
You will take a module that mixes parsing, validation, storage and printing, and move each
responsibility to where it belongs — with the taxonomy from today deciding what each layer
is allowed to raise.

---

# 31. REVISION NOTES

## The Rules in Nine Lines

```text
classify by who can fix it: user, infrastructure, bug
one root, four branches, no orphan exceptions
message for humans, context for logs
raise where the fact is known
catch narrowly; the boundary is the only catch-all
translate once, at the edge
log detail, show category
retry only transient and idempotent, always with a timeout
test the failure paths, not only the happy one
```

## The Two Questions Before Adding a `try`

1. Which specific failure am I handling, and who can fix it?
2. If I handle it here, will the next layer know what happened?

---

# 32. COMPLETION CHECKLIST

- [ ] My application has one root exception with a small set of branches.
- [ ] I never raise a bare `Exception` in my own code.
- [ ] No bare `except` or `except Exception: pass` remains in my code.
- [ ] Errors are translated exactly once, at the boundary.
- [ ] My CLI exit codes and HTTP statuses are documented and stable.
- [ ] Error messages contain no paths, SQL, or class names shown to users.
- [ ] Every external call has a timeout; retries are bounded and only for transient errors.
- [ ] I test at least one failure path per feature.
- [ ] `python lesson_09.py` exits 0 on my machine.
- [ ] The scanner reports zero `E00x` findings on my own code.

---

<div align="center">

# RAISE ONCE. TRANSLATE ONCE. EXIT HONESTLY.

### Day 09 — Error Handling at Boundaries

*The quality of a system is measured on its worst day,
which is exactly the day the error messages are read.*

</div>
