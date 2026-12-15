<div align="center">

<img src="https://img.shields.io/badge/AI_SYSTEMS_ENGINEERING-DAY_30-2563EB?style=for-the-badge&logo=python&logoColor=white" />

# 🏁 DAY 30 — MONTH 01 CAPSTONE AND FINAL ASSESSMENT

### ARCHITECTURE · API · DATABASE · TESTS · CLI · ASSESSMENT

<img src="https://img.shields.io/badge/MONTH_01-CAPSTONE-16A34A?style=for-the-badge" />
<img src="https://img.shields.io/badge/LEVEL-ENGINEERING-8B5CF6?style=for-the-badge" />
<img src="https://img.shields.io/badge/STATUS-FINAL-2563EB?style=for-the-badge" />

<br>

**DESIGN · BUILD · TEST · DOCUMENT · ASSESS · ADVANCE**

*Thirty days ago this was syntax.
Today it is a system.*

</div>

---

# 📚 TABLE OF CONTENTS

1. Learning Objectives
2. Month 01 in Review
3. What a Capstone Proves
4. The Capstone Brief
5. Functional Requirements
6. Non-Functional Requirements
7. Architecture
8. Data Model
9. API Contract
10. Layer Responsibilities
11. Validation Rules
12. Error Model
13. Configuration
14. Persistence Strategy
15. Concurrency Considerations
16. Logging and Observability
17. The CLI Companion
18. Testing Strategy
19. What the Tests Must Cover
20. Implementation Order
21. Anti-Patterns to Avoid
22. Deliverables
23. Grading Rubric
24. Submission Checklist
25. Final Assessment — Part A: Python Fundamentals
26. Part B: Object-Oriented Programming
27. Part C: Functional Python
28. Part D: Files and Databases
29. Part E: Concurrency
30. Part F: HTTP and Web
31. Part G: Engineering Practice
32. Answer Key
33. Self-Evaluation
34. Reflection Questions
35. Common Gaps and How to Close Them
36. Revision Map
37. What Comes Next — Month 02
38. Connection to AI Engineering
39. Completion Checklist
40. Closing

---

# 01. 🎯 LEARNING OBJECTIVES

Day 30 has two jobs.

**First:** prove that Month 01's skills combine into one system.

**Second:** measure honestly what is solid and what is not.

## Capstone Outcomes

By the end of this lesson, we should be able to:

- Design a layered Python service.
- Model data with SQLite and constraints.
- Expose a versioned JSON API with Flask.
- Validate input at the boundary.
- Map domain errors to HTTP codes.
- Persist data across restarts.
- Test every endpoint without a browser.
- Provide a CLI reporting tool.
- Document an API contract.
- Evaluate our own work against a rubric.

## Assessment Outcomes

- Identify weak areas with evidence.
- Convert weaknesses into a Month 02 study plan.
- Distinguish "I can copy it" from "I can build it".

## The Honest Standard

A capstone is not complete when it runs.

It is complete when:

- Someone else can run it.
- It behaves correctly under bad input.
- It survives a restart.
- You can explain every layer.

---

# 02. 📅 MONTH 01 IN REVIEW

## Days 01–10 — Foundations

Syntax · strings · collections · conditionals · loops · functions.

## Days 11–17 — Structure

Modules · packages · project layout · file I/O · exceptions · debugging · testing.

## Days 18–20 — Depth

OOP · dataclasses · SOLID · generators · decorators · packages.

## Days 21–24 — Engineering

Project structure · persistence · iterators · functional tooling.

## Days 25–29 — Systems

Concurrency · HTTP clients · databases · automation · web services.

## The Pattern

Each day added a layer.

The capstone stacks all of them at once.

---

# 03. 🧭 WHAT A CAPSTONE PROVES

## A Tutorial Proves

You can follow instructions.

## A Capstone Proves

You can make decisions.

| Decision | Example |
|---|---|
| Structure | Which layers exist |
| Data | Which constraints matter |
| Interface | Which endpoints and codes |
| Failure | What happens on bad input |
| Test | What "correct" means |
| Trade-off | SQLite now, PostgreSQL later |

## Signal to Employers

A small, correct, tested, documented service
beats a large, broken, unexplained one.

Every time.

---

# 04. 🏗️ THE CAPSTONE BRIEF

## The Product

**Study Tracker API** — a service that records study sessions
and reports progress.

It is small enough to finish and rich enough
to require every skill from Month 01.

## Why This Domain

| Reason | Benefit |
|---|---|
| Real data | You will actually use it |
| Simple schema | Focus stays on engineering |
| Aggregates | Requires SQL grouping |
| Time fields | Requires validation |
| Growth path | Weeks, goals, streaks later |

## The User Story

> As a learner, I want to log what I studied,
> for how long, and when, so that I can see
> where my time actually goes.

## Scope Rule

If a feature does not serve that sentence, it is out of scope.

---

# 05. ✅ FUNCTIONAL REQUIREMENTS

| ID | Requirement |
|---|---|
| F1 | Create a study session |
| F2 | Read one session by ID |
| F3 | List sessions with optional topic filter and limit |
| F4 | Update a session's minutes or notes |
| F5 | Delete a session |
| F6 | Report aggregate statistics |
| F7 | Report minutes per topic |
| F8 | Health endpoint |
| F9 | CLI report generator |
| F10 | Data persists across restarts |

## Out of Scope

- Users and authentication.
- Multi-device sync.
- Charts in the API.
- Mobile clients.

Naming what you will **not** build is part of design.

---

# 06. 📐 NON-FUNCTIONAL REQUIREMENTS

| Area | Requirement |
|---|---|
| Correctness | Invalid input never reaches storage |
| Consistency | Errors always return the same JSON shape |
| Performance | List queries bounded by `limit` |
| Durability | Data survives process restart |
| Observability | Requests logged with status and duration |
| Testability | Full endpoint coverage offline |
| Portability | Only standard library + Flask |
| Security | Parameterised SQL, no secrets in code |
| Documentation | API contract in this file |
| Maintainability | Layers separated, no SQL in routes |

## Why Write These Down

Non-functional requirements are the difference
between code that works and code that is trusted.

---

# 07. 🏛️ ARCHITECTURE

```text
┌──────────────────────────────────────────────┐
│ Client: curl / tests / future UI             │
└───────────────────┬──────────────────────────┘
                    │ HTTP + JSON
┌───────────────────▼──────────────────────────┐
│ Presentation: Flask blueprint (routes)        │
│  - parse request, call service, shape output  │
└───────────────────┬──────────────────────────┘
                    │ Python calls
┌───────────────────▼──────────────────────────┐
│ Service: StudyService                         │
│  - validation, business rules, orchestration  │
└───────────────────┬──────────────────────────┘
                    │
┌───────────────────▼──────────────────────────┐
│ Repository: SessionRepository                 │
│  - parameterised SQL, row mapping             │
└───────────────────┬──────────────────────────┘
                    │
┌───────────────────▼──────────────────────────┐
│ Storage: SQLite (constraints enforce truth)   │
└──────────────────────────────────────────────┘
```

## The Rule

Each layer may call the layer below it.

None may skip downward or reach upward.

Routes know nothing about SQL.
Repositories know nothing about HTTP.

---

# 08. 🗃️ DATA MODEL

```sql
CREATE TABLE sessions (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    topic      TEXT    NOT NULL,
    minutes    INTEGER NOT NULL CHECK (minutes BETWEEN 1 AND 600),
    studied_on TEXT    NOT NULL,
    notes      TEXT    NOT NULL DEFAULT '',
    created_at TEXT    NOT NULL
);

CREATE INDEX idx_sessions_topic ON sessions(topic);
CREATE INDEX idx_sessions_date  ON sessions(studied_on);
```

## Field Decisions

| Field | Type | Why |
|---|---|---|
| `id` | INTEGER PK | Stable identity |
| `topic` | TEXT NOT NULL | Required grouping key |
| `minutes` | INTEGER + CHECK | Range enforced in storage |
| `studied_on` | TEXT (ISO date) | Sortable, portable |
| `notes` | TEXT default `''` | Optional, never null |
| `created_at` | TEXT (ISO datetime) | Audit trail |

## Why Constraints in the Database

Application bugs happen.

Constraints still hold when the app is wrong.

---

# 09. 🔌 API CONTRACT

Base path: `/api/v1`

| Method | Path | Body | Success | Errors |
|---|---|---|---|---|
| GET | `/health` | — | 200 | — |
| GET | `/sessions` | — | 200 | 400 |
| GET | `/sessions/<id>` | — | 200 | 404 |
| POST | `/sessions` | session | 201 | 400, 422 |
| PATCH | `/sessions/<id>` | partial | 200 | 404, 422 |
| DELETE | `/sessions/<id>` | — | 204 | 404 |
| GET | `/stats` | — | 200 | — |
| GET | `/topics` | — | 200 | — |

## Session Shape

```json
{
  "id": 1,
  "topic": "Python",
  "minutes": 90,
  "studied_on": "2026-12-15",
  "notes": "Decorators and closures",
  "created_at": "2026-12-15T09:14:22"
}
```

## Error Shape

```json
{ "error": "minutes must be between 1 and 600" }
```

## Contract Rules

1. One error shape everywhere.
2. Status codes carry meaning.
3. `204` has no body.
4. Versioned base path.
5. No internal details in messages.

---

# 10. 🧱 LAYER RESPONSIBILITIES

## Route Layer

- Read query parameters and JSON.
- Call one service method.
- Return JSON with a status code.
- **Never** contains business rules.

## Service Layer

- Validate payloads.
- Apply domain rules.
- Raise typed errors.
- Combine repository calls.

## Repository Layer

- Build SQL.
- Bind parameters.
- Map rows to dictionaries.
- **Never** raises HTTP concepts.

## Storage

- Enforces constraints.
- Guarantees durability.

## Test

If a rule lives in two layers, it is in the wrong place.

---

# 11. 🔍 VALIDATION RULES

| Field | Rule | Failure |
|---|---|---|
| `topic` | Required, string, 1–60 chars | 422 |
| `minutes` | Required, integer, 1–600 | 422 |
| `studied_on` | Required, ISO `YYYY-MM-DD`, not future | 422 |
| `notes` | Optional, string, ≤ 1000 chars | 422 |
| `limit` | Optional, integer, 1–200 | 400 |
| Body | Must be a JSON object | 400 |

## Principles

- Validate **once**, at the boundary.
- Normalise before storing (strip whitespace, uppercase nothing).
- Reject rather than coerce silently.
- Return the first clear error, or all errors.

## Why 400 vs 422

| Code | Meaning |
|---|---|
| 400 | The request itself is malformed |
| 422 | The request parsed, but the data is invalid |

---

# 12. 🚨 ERROR MODEL

```python
class AppError(Exception):
    status = 400

    def __init__(self, message):
        super().__init__(message)
        self.message = message


class NotFound(AppError):
    status = 404


class ValidationError(AppError):
    status = 422
```

## Handler

```python
@app.errorhandler(AppError)
def handle_app_error(error):
    return jsonify({"error": error.message}), error.status
```

## Why a Custom Hierarchy

- Routes stop writing `if ... return 400` everywhere.
- One place decides the JSON shape.
- The service stays free of HTTP details.

Typed errors are the contract's type system.

---

# 13. ⚙️ CONFIGURATION

```python
app.config.update(
    DATABASE=os.environ.get("STUDY_DB", "study.db"),
    MAX_CONTENT_LENGTH=1_000_000,
    JSON_SORT_KEYS=False,
)
```

## Environments

| Environment | Database |
|---|---|
| Development | `study.db` |
| Test | Temporary file |
| Production | Absolute path from secret config |

## Rules

- No database path hard-coded in functions.
- Tests never touch the real database.
- Configuration arrives through the factory.

---

# 14. 💾 PERSISTENCE STRATEGY

## Connection Lifecycle

```python
def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(current_app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")
        g.db.execute("PRAGMA journal_mode = WAL")

    return g.db


@app.teardown_appcontext
def close_db(error=None):
    db = g.pop("db", None)

    if db is not None:
        db.close()
```

## Why This Shape

| Choice | Reason |
|---|---|
| One connection per request | Isolation |
| `row_factory` | Named columns |
| `WAL` | Concurrent readers |
| Teardown close | No leaks |

## Init

Create the schema on first startup with `CREATE TABLE IF NOT EXISTS`.

Idempotent setup, always.

---

# 15. 🔀 CONCURRENCY CONSIDERATIONS

## Risks

- Two writers at once.
- Partial writes.
- Long transactions blocking readers.

## Mitigations

| Mitigation | Effect |
|---|---|
| WAL mode | Readers do not block writers |
| Short transactions | Less lock time |
| Parameterised SQL | No injection |
| Bounded limits | Predictable memory |

## Honest Limitation

SQLite is a single-writer database.

When requirements exceed that, migrate to PostgreSQL.
That is a deliberate architectural step, not a failure.

---

# 16. 🪵 LOGGING AND OBSERVABILITY

```python
@app.before_request
def start_timer():
    g.started = time.perf_counter()


@app.after_request
def log_request(response):
    elapsed = (time.perf_counter() - g.started) * 1000

    logger.info(
        "%s %s -> %s (%.1f ms)",
        request.method,
        request.path,
        response.status_code,
        elapsed,
    )

    response.headers["X-Elapsed-Ms"] = f"{elapsed:.1f}"
    return response
```

## What to Log

- Method, path, status, duration.
- Validation failures (without the payload).
- Unexpected exceptions with traceback.

## What Never to Log

- Request bodies containing personal data.
- Tokens.
- Full file paths of secrets.

If you cannot debug it from logs, it is not observable.

---

# 17. ⌨️ THE CLI COMPANION

The API writes. The CLI reads.

```bash
python lesson_30.py report --database study.db --format md
```

## Report Contents

| Section | Value |
|---|---|
| Total sessions | Count |
| Total minutes | Sum |
| Average minutes | Mean |
| Topics | Per-topic minutes |
| Last 7 days | Recent activity |

## Why a CLI Too

- Proves the repository is reusable outside Flask.
- Demonstrates Day 28 automation skills.
- Gives a fast daily feedback loop.

One storage layer. Two interfaces.

---

# 18. 🧪 TESTING STRATEGY

## Levels

| Level | What It Covers |
|---|---|
| Unit | Validation rules |
| Repository | SQL correctness |
| API | Status codes and shapes |

## Fixtures

```python
def create_test_app(tmp_path):
    return create_app({
        "TESTING": True,
        "DATABASE": str(tmp_path / "test.db"),
    })
```

## Principles

- Each test gets a fresh database.
- Tests never depend on order.
- Assert status code **and** body.
- Cover failure paths deliberately.

---

# 19. ✅ WHAT THE TESTS MUST COVER

## Happy Paths

- Health returns `200`.
- Create returns `201` and an ID.
- List returns created records.
- Get returns the right record.
- Patch changes only given fields.
- Delete returns `204`.
- Stats match inserted data.

## Failure Paths

- Missing topic → `422`.
- Minutes out of range → `422`.
- Future date → `422`.
- Bad limit → `400`.
- Unknown ID → `404`.
- Malformed JSON → `400`.
- Unknown route → `404` JSON.

## Behavioural Paths

- Data persists after app recreation.
- Topic filter is exact.
- SQL injection attempt returns nothing.

If it is not tested, it is not a requirement.
It is a hope.

---

# 20. 🪜 IMPLEMENTATION ORDER

1. Schema and repository.
2. Repository tests.
3. Service with validation.
4. Service tests.
5. App factory and health route.
6. CRUD routes.
7. Error handlers.
8. API tests.
9. Stats and topics endpoints.
10. CLI report.
11. Logging middleware.
12. Documentation.

## Why This Order

Each step is testable before the next begins.

Never build three layers before testing one.

---

# 21. 🚫 ANTI-PATTERNS TO AVOID

| Anti-pattern | Why it hurts |
|---|---|
| SQL inside routes | Untestable, duplicated |
| Returning `200` for errors | Clients cannot branch |
| `SELECT *` in responses | Leaks future columns |
| Catching all exceptions silently | Hides corruption |
| Global database connection | Cross-request bugs |
| Validation in the database only | Poor error messages |
| Tests sharing one database | Order-dependent failures |
| No `limit` on lists | Memory blowups |

Each one feels fast today and costs a day later.

---

# 22. 📦 DELIVERABLES

## Code

- `lesson_30.py` with all layers.
- Schema creation on startup.
- CLI report command.

## Tests

- 18+ tests.
- Unit, repository and API coverage.
- All passing offline.

## Documentation

- This brief.
- API contract table.
- Run instructions.
- Known limitations.

## Evidence

- Screenshot or transcript of passing tests.
- Link to the committed files.

---

# 23. 📊 GRADING RUBRIC

| Criterion | Weight | Excellent |
|---|---:|---|
| Correctness | 25% | All endpoints and rules behave |
| Architecture | 20% | Clean layer separation |
| Validation | 15% | Every field validated, typed errors |
| Testing | 20% | Happy + failure + persistence paths |
| Persistence | 10% | Constraints, restart survival |
| Documentation | 5% | Contract and limitations clear |
| Code quality | 5% | Readable, typed, no duplication |

## Passing Bar

- 80% or above.
- All tests passing.
- No unparameterised SQL.

## Failing Signals

- Routes containing SQL.
- Errors returning `200`.
- Tests requiring a running server.
- No failure-path tests.

---

# 24. 📋 SUBMISSION CHECKLIST

- [ ] `python lesson_30.py` runs clean.
- [ ] All tests pass.
- [ ] Create → list → get → patch → delete works.
- [ ] Invalid input returns `400`/`422` with a clear message.
- [ ] Unknown IDs return `404`.
- [ ] Data survives app recreation.
- [ ] `stats` and `topics` return correct aggregates.
- [ ] CLI report generates markdown.
- [ ] No credentials or absolute paths in code.
- [ ] Files committed and pushed.

---

# 25. 🧪 FINAL ASSESSMENT — PART A: PYTHON FUNDAMENTALS

Answer without notes first.

1. What is the difference between a list and a tuple?
2. When is a `dict` the right structure?
3. What does a `set` optimise for?
4. Explain mutable vs immutable defaults in functions.
5. What does `is` compare compared to `==`?
6. Why does `range` not create a list?
7. What is the difference between `append` and `extend`?
8. How do you copy a nested list safely?
9. What is truthiness in Python?
10. What does `enumerate` solve?

## Scoring

1 point each. 8+ is solid.

---

# 26. 🧱 PART B: OBJECT-ORIENTED PROGRAMMING

11. What is a class attribute versus an instance attribute?
12. What does `@property` enable?
13. What is the purpose of `__init__`?
14. What is a dataclass and what does it generate?
15. What is the difference between inheritance and composition?
16. Why prefer composition most of the time?
17. What does `super()` do?
18. What is a mixin?
19. What does the Single Responsibility Principle mean practically?
20. How do you design an exception hierarchy?

## Scoring

1 point each. 8+ is solid.

---

# 27. 🔧 PART C: FUNCTIONAL PYTHON

21. What is a closure?
22. What does `nonlocal` allow?
23. What problem do decorators solve?
24. Why is `functools.wraps` required?
25. Why do parameterised decorators have three levels?
26. What does `yield` do to a function?
27. When do generators reduce memory drastically?
28. What does `lru_cache` require of its arguments?
29. What does `partial` do?
30. What is a pure function?

## Scoring

1 point each. 8+ is solid.

---

# 28. 💾 PART D: FILES AND DATABASES

31. Why pass `encoding="utf-8"` explicitly?
32. Why are atomic writes important?
33. What is the difference between `WHERE` and `HAVING`?
34. Why must SQL parameters never be string-formatted?
35. What does a transaction guarantee?
36. What does an index cost?
37. Why do constraints belong in the database?
38. What is a foreign key protecting?
39. When should you move from SQLite to PostgreSQL?
40. Why use a repository instead of raw queries in routes?

## Scoring

1 point each. 8+ is solid.

---

# 29. 🔀 PART E: CONCURRENCY

41. What is the difference between concurrency and parallelism?
42. What does the GIL prevent?
43. When are threads appropriate?
44. When are processes appropriate?
45. What is a race condition?
46. How does a lock fix one?
47. Why is a queue safer than shared variables?
48. What happens if you block the event loop?
49. What does `asyncio.gather` do?
50. Why do timeouts matter in concurrent code?

## Scoring

1 point each. 8+ is solid.

---

# 30. 🌐 PART F: HTTP AND WEB

51. What are the parts of an HTTP request?
52. What does `404` mean?
53. Which status codes justify a retry?
54. Why is a timeout mandatory on outbound calls?
55. What does `raise_for_status()` do?
56. Why use a session for repeated calls?
57. What is idempotency?
58. What does a Flask blueprint group?
59. Why use an application factory?
60. Why is `debug=True` dangerous in production?

## Scoring

1 point each. 8+ is solid.

---

# 31. 🏗️ PART G: ENGINEERING PRACTICE

61. What makes a script different from an application?
62. Why pass subprocess arguments as a list?
63. What do exit codes communicate?
64. What is a dry-run and when is it required?
65. What makes automation idempotent?
66. Why must secrets live in environment variables?
67. What belongs in a run report?
68. Why test with temporary directories?
69. What is the difference between unit and integration tests?
70. What does "definition of done" include?

## Scoring

1 point each. 8+ is solid.

---

# 32. ✅ ANSWER KEY

## Part A

1. List is mutable; tuple is immutable and hashable.
2. When keyed lookup and named access are needed.
3. Fast membership testing and deduplication.
4. Mutable defaults are created once and shared across calls.
5. `is` compares identity; `==` compares value.
6. It is lazy and constant-memory.
7. `append` adds one item; `extend` adds each item of an iterable.
8. With `copy.deepcopy`, or by rebuilding each level.
9. Empty collections, `0`, `None` and `""` are falsy.
10. Index and value in one loop without manual counters.

## Part B

11. Class attributes are shared; instance attributes are per object.
12. Computed attributes with validation on access.
13. Initialising a new instance's state.
14. Auto-generated `__init__`, `__repr__`, `__eq__`.
15. Inheritance is "is-a"; composition is "has-a".
16. It avoids fragile hierarchies and enables swapping parts.
17. Calls the next method in the MRO.
18. A small class adding behaviour to be combined, not inherited from standalone.
19. One class, one reason to change.
20. Base exception per domain, subclasses for specific failures, carrying context.

## Part C

21. A function retaining variables from its enclosing scope.
22. Modifying an enclosing-scope variable from a nested function.
23. Adding behaviour to functions without editing them.
24. Preserves name, docstring and annotations on the wrapper.
25. Factory → decorator → wrapper.
26. Turns it into a generator that pauses and resumes.
27. Streaming large data or infinite sequences.
28. Arguments must be hashable.
29. Fixes some arguments, producing a specialised function.
30. Same output for same input, no side effects.

## Part D

31. To avoid platform-dependent encoding corruption.
32. Prevents half-written files on crash.
33. `WHERE` filters rows; `HAVING` filters groups.
34. String formatting enables SQL injection.
35. All operations succeed or none are applied.
36. Slower writes and extra storage.
37. They hold even when application code is buggy.
38. Orphaned or invalid references between tables.
39. When you need concurrent writers, network access or scale.
40. To isolate storage from business logic and enable testing and swapping.

## Part E

41. Concurrency interleaves; parallelism runs simultaneously.
42. Parallel execution of Python bytecode across threads.
43. I/O-bound waiting.
44. CPU-bound computation.
45. A bug whose result depends on timing.
46. It serialises access to shared mutable state.
47. It provides built-in synchronisation for passing data.
48. Every async task stalls.
49. Runs coroutines concurrently and collects results.
50. They prevent indefinite hangs and resource exhaustion.

## Part F

51. Method, URL, headers and optional body.
52. The requested resource does not exist.
53. `5xx`, `429` and transient network errors.
54. Without one, a call can hang forever.
55. Raises an exception for `4xx`/`5xx` responses.
56. Connection reuse and shared headers.
57. Repeating an operation yields the same result.
58. A set of related routes with a shared prefix.
59. Isolated configuration and testable app instances.
60. The interactive debugger enables remote code execution.

## Part G

61. Scripts are short-lived and single-run; applications persist and serve.
62. To avoid shell interpretation and injection.
63. Success or a specific failure reason to callers.
64. A preview mode that performs no changes; required for destructive work.
65. Running twice produces the same state as running once.
66. To keep credentials out of source control.
67. Timestamp, scope, and counts of processed, skipped and failed items.
68. To guarantee isolation and automatic cleanup.
69. Unit tests isolate logic; integration tests exercise real boundaries.
70. Code, tests, docs, and evidence that all of them work together.

---

# 33. 📈 SELF-EVALUATION

Score each area from 1 to 5 **with evidence**.

| Area | 1–5 | Evidence I can point to |
|---|---:|---|
| Python fundamentals | | |
| OOP and dataclasses | | |
| Generators and decorators | | |
| Files and persistence | | |
| SQL and data modelling | | |
| Concurrency | | |
| HTTP clients | | |
| Flask APIs | | |
| Testing | | |
| Documentation | | |
| Automation | | |

## Interpretation

| Score | Meaning | Action |
|---|---|---|
| 1–2 | Cannot build without guidance | Re-do the day's code from memory |
| 3 | Can build with reference | Rebuild without looking once |
| 4 | Can build and explain | Teach it in writing |
| 5 | Can design alternatives | Compare approaches and justify |

Anything below 3 becomes a Month 02 warm-up task.

---

# 34. 🪞 REFLECTION QUESTIONS

Write short answers. Keep them honest.

1. Which day was hardest, and why?
2. Which concept did you copy without understanding?
3. Which bug took longest to find?
4. What did you build that you would show someone?
5. Where does your code duplicate itself?
6. Which layer of the capstone is weakest?
7. What would break first under real users?
8. What would you delete if you had to cut 30%?
9. What did you automate that you still do by hand?
10. What will you do differently in Month 02?

## Why Reflect

Reflection converts experience into judgement.

Without it, thirty days produce thirty memories
and no transferable skill.

---

# 35. 🕳️ COMMON GAPS AND HOW TO CLOSE THEM

| Gap | Symptom | Fix |
|---|---|---|
| Weak OOP | Classes that are just dictionaries | Rebuild Day 18 project |
| Shallow testing | Only happy paths | Add one failure test per function |
| SQL discomfort | Copying queries without reading | Write 10 queries by hand |
| Async confusion | `await` used as decoration | Re-do Day 25 examples |
| API sloppiness | Everything returns `200` | Map your endpoints to a status table |
| No automation | Manual repetition remains | Automate one weekly task |

## Rule

One gap per week. Depth beats coverage.

---

# 36. 🗺️ REVISION MAP

```text
Foundations   → Days 01–10   → rebuild a small CLI tool
Structure     → Days 11–17   → rebuild a package with tests
Depth         → Days 18–20   → rebuild the OOP project
Engineering   → Days 21–24   → rebuild persistence layer
Systems       → Days 25–29   → rebuild the API
Capstone      → Day 30       → ship it
```

## Revision Principle

Rebuild, do not reread.

Reading feels productive. Rebuilding proves skill.

---

# 37. ➡️ WHAT COMES NEXT — MONTH 02

## Month 02 — Software Engineering

| Topic | Why It Follows |
|---|---|
| Git workflows | Branching, reviews, history |
| Clean code | Naming, functions, boundaries |
| Testing strategy | Unit vs integration vs e2e |
| Documentation | READMEs, ADRs, contracts |
| Linux fundamentals | Shell, permissions, processes |
| SQL depth | Joins, transactions, design |
| Application design | Layers, boundaries, failure |

## Carried Forward

The capstone becomes a Month 02 refactoring exercise:

- Extract modules from the single file.
- Add CI to run tests on push.
- Write an architecture decision record.
- Add a real README with setup steps.

Day 30's output is Month 02's input.

---

# 38. 🤖 CONNECTION TO AI ENGINEERING

## The Capstone Is a Template

| Capstone Element | AI System Equivalent |
|---|---|
| Session table | Conversation or embedding table |
| Repository | Vector store adapter |
| Service layer | Retrieval and prompt logic |
| Validation | Input and output guards |
| API | Chat or RAG endpoint |
| Stats | Evaluation metrics |
| CLI report | Training or evaluation runner |
| Tests | Regression safety net |

## The Transferable Insight

Nothing in Month 01 was "just Python".

Every pattern reappears:

- The LLM client on Day 26 is an API call.
- The RAG store on Month 10 is a repository.
- The agent on Month 11 is a service layer.
- The deployment on Month 13 is an app factory plus config.

You have already built smaller versions of all of them.

---

# 39. ✅ COMPLETION CHECKLIST

## Capstone

- [ ] Layered architecture implemented.
- [ ] Schema with constraints and indexes.
- [ ] Parameterised SQL only.
- [ ] Validation at the boundary.
- [ ] Typed errors mapped to HTTP codes.
- [ ] CRUD endpoints complete.
- [ ] Stats and topic aggregates correct.
- [ ] Persistence across restarts proven.
- [ ] CLI report working.
- [ ] 18+ tests passing offline.
- [ ] Documentation and limitations written.

## Assessment

- [ ] Answered all seven parts without notes.
- [ ] Scored each part.
- [ ] Wrote self-evaluation with evidence.
- [ ] Completed reflection questions.
- [ ] Identified one gap to close first.

## Month 01

- [ ] All 30 lessons read.
- [ ] All 30 code files executed.
- [ ] Notes pushed to GitHub.
- [ ] Month 01 marked complete in the roadmap.

---

# 40. 🎓 CLOSING

Thirty days ago, Day 01 started with variables.

Today you have:

- A tested service.
- A database with constraints.
- An API contract.
- A CLI companion.
- An honest assessment of your own gaps.

## What Actually Changed

Not the syntax knowledge.

The expectation you hold for your own work.

You now notice when error handling is missing.
You notice when SQL is unparameterised.
You notice when a test only covers the happy path.

That noticing is the skill.

## The Standard Going Forward

> Build it. Test it. Document it. Explain it.
> If you cannot explain it, you do not own it.

Month 02 starts tomorrow.

---

<div align="center">

# BUILD. TEST. DOCUMENT. EXPLAIN.

### Day 30 — Month 01 Capstone and Final Assessment

*The end of the beginning.*

**MONTH 01 COMPLETE → MONTH 02: SOFTWARE ENGINEERING**

</div>
