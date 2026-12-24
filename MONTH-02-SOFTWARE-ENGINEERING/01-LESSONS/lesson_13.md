<div align="center">

<img src="https://img.shields.io/badge/MONTH_02-SOFTWARE_ENGINEERING-2563EB?style=for-the-badge" />

# DAY 13 — TESTING STRATEGY

### UNIT · INTEGRATION · CONTRACT · END-TO-END

<img src="https://img.shields.io/badge/PYTHON-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white" />
<img src="https://img.shields.io/badge/WEEK-03_TESTING-06B6D4?style=for-the-badge" />
<img src="https://img.shields.io/badge/MONTH-02-DAY_13-16A34A?style=for-the-badge" />

<br>

**ONE FEATURE · FOUR LEVELS · EACH DOING ONE JOB**

*Tests are not a number to maximise.
They are a set of questions you can afford to ask after every change.*

</div>

---

# TABLE OF CONTENTS

1. Learning Objectives
2. What a Test Is For
3. The Four Levels
4. The Pyramid, and Why It Is a Shape
5. Unit Tests: The Rules
6. What a Unit Test Must Not Need
7. Integration Tests: Real Collaborators
8. Test Databases That Do Not Slow You Down
9. Contract Tests: One Suite, Every Implementation
10. Contract Tests and SOLID
11. End-to-End: The Smallest Number
12. What E2E Should Assert
13. Choosing the Level for a Given Bug
14. The Test Doubles Vocabulary
15. Fakes Beat Mocks
16. Determinism: Time, Randomness, Files
17. Test Names as Documentation
18. Arrange-Act-Assert
19. One Behaviour per Test
20. Coverage: Useful Signal, Bad Target
21. What Not to Test
22. Slow Suites and the Feedback Loop
23. Flaky Tests Are Bugs
24. Test Data Builders
25. Regression Tests for Every Bug
26. The Lab You Ran
27. Anti-Patterns
28. Cheat Sheet
29. Exercises
30. Assessment
31. What Comes Next
32. Revision Notes + Checklist

---

# 1. LEARNING OBJECTIVES

By the end of today you can:

- Place any test at the level where it is cheapest and most precise.
- Write a unit test that needs no database, no network and no clock.
- Run the same contract suite against two implementations and prove substitutability.
- Keep end-to-end tests few, and make them assert the contract a user actually has.
- Recognise a flaky test as a defect in code or design, not in luck.
- Measure a suite's shape instead of arguing about a coverage number.

---

# 2. WHAT A TEST IS FOR

A test exists to answer one question cheaply: **"did I just break something?"**

Three consequences:

1. **Cheap** matters. A suite that takes ten minutes is run once a day, which means it catches
   defects a day late.
2. **Precise** matters. A failing test should tell you *what* broke without a debugger.
3. **Trustworthy** matters. One flaky test teaches people to re-run instead of read, and a
   re-run culture defeats the entire suite.

A test that is slow, vague, or flaky is worse than no test: it consumes the credibility that
the good tests need.

---

# 3. THE FOUR LEVELS

| Level | What is real | What is fake | Answers |
|---|---|---|---|
| **Unit** | the function or class | everything else | is this logic right? |
| **Integration** | the code **and** one real collaborator (SQL, HTTP client) | the rest | do these two actually fit? |
| **Contract** | every implementation of one interface | nothing | can they be substituted? |
| **End-to-end** | the whole path a user takes | nothing | does the product work? |

The levels differ in **what is allowed to be real**, which is exactly what makes each one
good at a different question.

---

# 4. THE PYRAMID, AND WHY IT IS A SHAPE

```text
        /\        e2e          few, slow, brittle, high confidence
       /  \
      /____\      integration  some, real collaborators
     /      \
    /________\    unit         many, fast, precise
```

The shape is not dogma; it is a consequence of cost:

| Level | Typical duration | Failure message quality |
|---|---|---|
| unit | microseconds | "expected 45, got 44" |
| integration | milliseconds | "no such table: sessions" |
| contract | milliseconds | "sqlite: preserves order" |
| e2e | tens to thousands of ms | "exit code 2, output empty" |

If your suite is an **ice-cream cone** (mostly e2e), failures are slow and messages are vague.
If it is a **hourglass** (unit + e2e, no integration), you discover wiring bugs in production.

---

# 5. UNIT TESTS: THE RULES

```python
def test_parse_trims_and_converts():
    assert parse_minutes("  45 ") == 45

def test_parse_rejects_zero():
    with pytest.raises(ValidationError):
        parse_minutes("0")
```

Rules that keep unit tests worth having:

- **No I/O**: no files, no sockets, no database, no subprocess.
- **No clock**: inject `now`, or pass the date in (Day 09 boundaries).
- **No sleeping**: a unit test that waits is a unit test that lies about being fast.
- **No ordering**: each test passes alone and in any order.
- **One behaviour**: the name says it, the body asserts it.

---

# 6. WHAT A UNIT TEST MUST NOT NEED

| If the test needs… | The design is… | Fix |
|---|---|---|
| a database to check arithmetic | mixing logic and storage | separate function (Day 10) |
| five mocks to construct the object | too many collaborators | split by actor (Day 11) |
| a real HTTP call | boundary not inverted | inject a protocol |
| `freezegun` for a pure function | clock read too deep | pass the value in |
| a temp directory to read a total | formatting in the loader | split phase |

The test's setup is a design review. Long setup is the design talking.

---

# 7. INTEGRATION TESTS: REAL COLLABORATORS

Integration tests exist because **SQL, HTTP and serialisation are full of assumptions that
unit tests cannot see**:

```python
def test_sqlite_keeps_insertion_order():
    repo = SqliteRepository(sqlite3.connect(":memory:"))
    for minutes in (30, 15, 45):
        repo.add(minutes)
    assert repo.all() == [30, 15, 45]
```

What only an integration test can catch:

- a column type that truncates (`INTEGER` vs `TEXT`),
- `ORDER BY rowid` missing, so order is accidental,
- a transaction that commits too early,
- a migration that never ran,
- JSON serialisation of a `date` that fails at the boundary.

Rule: integration-test the **seam**, not the whole application. One real collaborator at a
time.

---

# 8. TEST DATABASES THAT DO NOT SLOW YOU DOWN

```python
sqlite3.connect(":memory:")          # fast, isolated, real SQL
```

| Option | Speed | Fidelity |
|---|---|---|
| in-memory SQLite | instant | real SQL, different engine from production |
| temp file SQLite | fast | tests persistence across connections |
| Docker Postgres | seconds | production parity, slow feedback |
| shared cloud DB | slow, shared | never in unit tests |

Strategy: in-memory for the bulk, a temp file when persistence matters, Docker in CI for
engine parity on the queries you care most about.

Two rules: **one database per test** (no shared state), and **close connections** — on Windows
an open handle turns cleanup into `PermissionError`, which is exactly the failure this lab hit.

---

# 9. CONTRACT TESTS: ONE SUITE, EVERY IMPLEMENTATION

The most underused level. One suite, run against every implementation of an interface:

```python
def contract_checks(factory, label):
    def empty():
        assert factory().all() == []

    def stores_one():
        repo = factory()
        repo.add(30)
        assert repo.all() == [30]

    def preserves_order():
        repo = factory()
        for minutes in (30, 15, 45):
            repo.add(minutes)
        assert repo.all() == [30, 15, 45]

    def returns_a_copy():
        repo = factory()
        repo.add(30)
        snapshot = repo.all()
        snapshot.append(999)
        assert repo.all() == [30]
```

Run it twice:

```python
contract_checks(MemoryRepository, "memory")
contract_checks(sqlite_factory, "sqlite")
```

Output from today's lab:

```text
PASS  contract    memory: starts empty
PASS  contract    memory: stores one session
PASS  contract    memory: preserves order
PASS  contract    memory: returns a copy
PASS  contract    sqlite: starts empty
PASS  contract    sqlite: stores one session
PASS  contract    sqlite: preserves order
PASS  contract    sqlite: returns a copy
```

The third check earned its place immediately: it is the one that proves `ORDER BY rowid`
exists. The fourth proves `all()` does not hand out internal state — a bug that a unit test
with a fake would never show.

---

# 10. CONTRACT TESTS AND SOLID

Contract tests are how LSP (Day 11) stops being a slogan:

- the contract suite **is** the interface's behavioural definition;
- a new implementation joins the suite before it joins production;
- a fake used in unit tests can be verified against the same suite, so "my fake lies" becomes
  a caught failure rather than a mystery.

Practical rule: **every `Protocol` that has two implementations gets a contract suite.**

---

# 11. END-TO-END: THE SMALLEST NUMBER

E2E tests are expensive in every dimension: slow, environment-dependent, and vague when they
fail. So they are for **the paths that pay the rent**:

| Worth an E2E test | Not worth it |
|---|---|
| the CLI's happy path and its exit codes | every validation branch (unit) |
| login → one action → persisted result | every query variant (integration) |
| a payment or export that must not silently fail | layout details (visual tests) |

Three or four E2E tests on a small product is right. Thirty means you are using the browser to
test arithmetic.

---

# 12. WHAT E2E SHOULD ASSERT

```python
def test_cli_logs_and_prints_the_total():
    with tempfile.TemporaryDirectory() as folder:
        connection = sqlite3.connect(Path(folder) / "e2e.db")
        repo = SqliteRepository(connection)
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            code = cli(["30"], repo)
        connection.close()
        assert code == 0
        assert buffer.getvalue().strip() == "logged; total 30 minutes"
```

Assert the **observable contract**:

- exit code (Day 09),
- the exact user-visible message,
- that the effect persisted (a second "run" sees it),
- **not** internal call counts, not log lines nobody reads, not the order of HTTP requests.

E2E assertions that reach into internals are the most expensive kind of brittle.

---

# 13. CHOOSING THE LEVEL FOR A GIVEN BUG

Ask: *what is the smallest real thing that could have caught this?*

| Bug | Level that catches it |
|---|---|
| `parse_minutes("-5")` returns -5 | unit |
| `total` returns a float | unit |
| `ORDER BY` missing | contract or integration |
| SQLite truncates a long string | integration |
| the CLI prints the total to stderr | e2e |
| `MemoryRepo.all()` returns the internal list | contract |
| a new repository implementation forgets to commit | contract (if the suite covers persistence) |
| the service writes before validating | unit with a fake recording calls |

Write the test at the **lowest level that fails**, then only add a higher-level test if the
integration with the rest is itself in question.

---

# 14. THE TEST DOUBLES VOCABULARY

| Double | Is | Use when |
|---|---|---|
| **Dummy** | a placeholder, never used | a required argument |
| **Stub** | returns canned values | a collaborator's answer |
| **Spy** | records calls | you assert *that* something was called |
| **Mock** | pre-programmed expectations | rarely — it couples the test to calls |
| **Fake** | a working lightweight implementation | repositories, clocks, queues |

Today's lab uses a **fake** (`MemoryRepository`) and a **fake sink** (`RecordingSink` in Day
11), not mocks. That is deliberate.

---

# 15. FAKES BEAT MOCKS

```python
# fake: real behaviour, no infrastructure
class MemoryRepository:
    def __init__(self):
        self.sessions = []

    def add(self, minutes):
        self.sessions.append(minutes)

    def all(self):
        return list(self.sessions)
```

Why fakes win:

- they can be **contract-tested** (section 10), so they cannot drift from the real thing;
- they survive refactors that change call sequences;
- they are reusable across many tests without per-test programming;
- failures read as data ("sessions is []") instead of "mock was not called".

Mocks are for the rare case where the *interaction itself* is the contract — e.g. "must send
exactly one email". Even then, a spy plus an assertion often reads better.

---

# 16. DETERMINISM: TIME, RANDOMNESS, FILES

Three sources of flakiness, three fixes:

| Source | Fix |
|---|---|
| `datetime.now()` | inject a clock, or pass the date |
| `random` / uuids | pass an id generator; seed in tests |
| temp files | `TemporaryDirectory`, and **close handles** |
| network | fake the protocol; integration-test the adapter separately |
| test order | independent tests, no shared module state |

The Windows `PermissionError` in today's lab is the perfect example: the test was correct, the
cleanup failed, because the SQLite handle was still open. Determinism includes resource
lifetime.

---

# 17. TEST NAMES AS DOCUMENTATION

```python
# vague
def test_parse_2(): ...

# describes behaviour
def test_parse_rejects_zero(): ...
def test_sqlite_survives_a_new_repository_over_the_same_file(): ...
```

A good suite reads as a specification:

```text
parse trims and converts
parse rejects empty
parse rejects text
parse rejects zero
parse rejects negative
total of empty is zero
service leaves the repository untouched on bad input
sqlite survives a new repository over the same file
cli persists across two process-like runs
```

Anyone can read that list and know what the product promises.

---

# 18. ARRANGE-ACT-ASSERT

```python
def test_service_stores_and_returns_the_total():
    repo = MemoryRepository()          # arrange
    assert log_session("30", repo) == 30   # act + assert
    assert log_session("15", repo) == 45
```

Rules:

- Arrange: build only what the test needs.
- Act: **one** call that produces the behaviour.
- Assert: on observable results, not on internals.

If the three phases blur, the test is probably covering two behaviours.

---

# 19. ONE BEHAVIOUR PER TEST

Many assertions are fine **if they describe one outcome**:

```python
def test_parse_rejects_empty():
    with pytest.raises(ValidationError) as caught:
        parse_minutes("   ")
    assert caught.value.message == "minutes is empty"
```

Two behaviours, split them:

```python
def test_parse_rejects_empty(): ...
def test_parse_rejects_whitespace_only(): ...
```

Why it matters: a test that asserts five things fails with one message, and you learn which
of the five broke only by reading the diff.

---

# 20. COVERAGE: USEFUL SIGNAL, BAD TARGET

| Coverage says | Coverage does not say |
|---|---|
| which lines were executed | whether the assertions are meaningful |
| where nobody has ever run the code | whether the logic is correct |
| a suspicious drop in a diff | whether the requirement is met |

Useful policies:

- review coverage **changes** in a PR, not the global percentage;
- treat "new code with zero tests" as a review comment;
- never write a test purely to raise a number — that is how `assert True` arrives.

A 100 % covered function can still return the wrong number on every call.

---

# 21. WHAT NOT TO TEST

- Framework behaviour (`pytest` works; you do not need to prove it).
- Trivial getters and dataclass constructors.
- Private helpers whose behaviour is fully exercised through the public function.
- Third-party libraries.
- Exact log text nobody reads.
- Implementation details you intend to change (call counts, internal ordering).

Each of these is a test that will need maintenance and will not catch a defect.

---

# 22. SLOW SUITES AND THE FEEDBACK LOOP

| Suite time | How people use it |
|---|---|
| < 5 s | on save |
| < 60 s | before every commit |
| < 10 min | before push / CI |
| > 10 min | once, before release, if remembered |

Practical split:

```bash
pytest -q -m "not slow"     # the loop
pytest -q                    # before push
```

Mark slow tests explicitly (integration, browser, network). The fast suite is the one that
protects your attention.

---

# 23. FLAKY TESTS ARE BUGS

A flaky test is a **defect in code, test or environment**, and it must be treated as one:

| Flake | Real cause | Fix |
|---|---|---|
| passes locally, fails in CI | timezone, locale, filesystem case | fix the assumption |
| passes 9 of 10 times | shared state, order dependence | isolate |
| fails under load | timing assumption (`sleep`) | poll for a condition |
| fails on Windows only | open file handles, path separators | close handles, use `Path` |

Policy: **quarantine immediately, fix within the day, never re-run to green.** A suite that
people re-run until green has stopped being a gate.

---

# 24. TEST DATA BUILDERS

When arrange blocks grow, build the data with a helper:

```python
def a_repository(*sessions) -> MemoryRepository:
    repo = MemoryRepository()
    for minutes in sessions:
        repo.add(minutes)
    return repo
```

```python
def test_total_adds():
    assert total_minutes(a_repository(30, 40, 5).all()) == 75
```

Two rules: builders live in `conftest.py` (or a `tests/factories.py`), and they should
**express intent**, not mirror the constructor.

---

# 25. REGRESSION TESTS FOR EVERY BUG

Every fixed bug gets a test that fails without the fix:

```python
def test_all_returns_a_copy_not_internal_state():
    repo = MemoryRepository()
    repo.add(30)
    repo.all().append(999)
    assert repo.all() == [30]
```

That test is now a permanent statement: "this bug cannot come back". It is the cheapest
institutional memory a team has, and it is why Day 02's commit messages mention the symptom.

---

# 26. THE LAB YOU RAN

`lesson_13.py` implements the four levels over one small feature (log study minutes), using
only the standard library.

```text
THE PYRAMID, MEASURED
  level          checks   time (ms)
  unit                9         0.1
  contract            8         0.6
  integration         4        27.7
  e2e                 4        59.7

------------------------------------------------------------------
PASS   25/25 checks passed
PASS   shape: unit 9 ≥ contract 8, integration 4 ≥ e2e 4
PASS   unit checks are the cheapest per assertion
```

The counts are stable; the milliseconds move with the machine (a second run on the same
laptop reported `0.0 / 0.5 / 41.8 / 66.2`). That is the point — the order of magnitude
separates the levels, not the exact number.

What the lab demonstrates, level by level:

| Level | Checks | Example |
|---|---|---|
| unit | 9 | `parse_minutes("0")` raises; the service leaves the repository untouched on bad input |
| contract | 8 | the same four promises run against `memory` and `sqlite` |
| integration | 4 | `sqlite survives a new repository over the same file` (real persistence) |
| e2e | 4 | `cli persists across two process-like runs` (real file, real exit codes) |

Two defects the lab found in my own code while writing it:

1. **An unclosed SQLite handle** made `TemporaryDirectory` cleanup fail on Windows with
   `PermissionError` — the test was right, the resource lifetime was wrong (section 16).
2. **An inverted shape assertion** — my first pyramid check demanded
   `unit > contract > e2e` while integration had fewer checks than e2e. The fix was to state
   the shape honestly (`unit ≥ contract`, `integration ≥ e2e`) instead of forcing the counts.

Both are the same lesson: a test suite is code, and it needs the same review as the code it
guards.

---

# 27. ANTI-PATTERNS

| Anti-pattern | Cost | Fix |
|---|---|---|
| Ice-cream cone (mostly e2e) | slow, vague failures | push tests down the levels |
| Unit test with a database | slow, unrepeatable | split logic from storage |
| Mock-heavy tests | refactor-hostile | fakes plus contract tests |
| No integration tests | wiring bugs in production | one real collaborator per seam |
| `sleep()` in tests | flaky, slow | poll for the condition |
| Asserting log lines | brittle | assert user-visible behaviour |
| Shared database between tests | order dependence | one database per test |
| Re-running until green | gate defeated | quarantine and fix |
| Coverage as a target | `assert True` tests | review coverage diffs |

---

# 28. CHEAT SHEET

```python
# unit
def test_parse_rejects_zero():
    with pytest.raises(ValidationError):
        parse_minutes("0")

# integration
repo = SqliteRepository(sqlite3.connect(":memory:"))

# contract: one suite, every implementation
for factory, label in ((MemoryRepository, "memory"), (sqlite_factory, "sqlite")):
    contract_checks(factory, label)

# e2e
code = cli(["30"], repo)
assert code == 0
```

```bash
pytest -q -m "not slow"     # inner loop
pytest -q                    # before push
python lesson_13.py          # the four levels, measured
```

```text
unit:        no I/O, no clock, no sleep, one behaviour
integration: one real collaborator, in-memory where possible
contract:    one suite, every implementation, including fakes
e2e:         three or four paths, assert exit code and persisted effect
```

---

# 29. EXERCISES

1. **Classify.** Take ten existing tests and label each unit / integration / contract / e2e.
   Note which ones are at the wrong level.
2. **Push one down.** Take an e2e test and reproduce its failure at unit level; keep the e2e
   only if it asserts something the unit cannot.
3. **Contract suite.** Write a four-check contract suite for your repository and run it
   against the real implementation and the fake.
4. **Kill a flake.** Find a slow or flaky test, identify whether the cause is time, order or
   resources, and fix it without increasing the sleep.
5. **Regression test.** Take a bug you fixed recently and add the test that would have caught
   it. Confirm it fails when you revert the fix.
6. **Measure.** Produce a table of your suite: checks per level and milliseconds per level.

---

# 30. ASSESSMENT

1. Give one defect only an integration test can catch.
2. What are the four promises in today's repository contract, and which two catch real bugs?
3. Why is a fake better than a mock for a repository?
4. What must an E2E test assert, and what must it never assert?
5. Name three sources of flakiness and their fixes.
6. Why is coverage a bad target and a useful signal?
7. What is the smallest level that catches a missing `ORDER BY`? Why?
8. What does the shape of a suite tell you about where its defects will surface?

---

# 31. WHAT COMES NEXT

Day 14 — **Test design techniques: equivalence partitions, boundary values, table-driven
tests, property-based thinking.**
Today decided *where* to test. Tomorrow decides *which cases*: how to find the inputs that
matter without writing fifty near-duplicates.

---

# 32. REVISION NOTES + CHECKLIST

## The Rules in Nine Lines

```text
a test answers "did I break something", cheaply and precisely
unit: no I/O, no clock, no sleep, one behaviour
integration: one real collaborator, at the seam
contract: one suite, every implementation, fakes included
e2e: three or four paths, assert exit code and persisted effect
the smallest level that fails is the right level
fakes over mocks; contract-test the fake
every bug gets a regression test
a flaky test is a defect, not bad luck
```

## The Two Questions Before Writing a Test

1. Which level would fail first if this were broken?
2. What assertion would a stranger understand without reading the implementation?

## Checklist

- [ ] I can name the level of every test I own.
- [ ] My unit tests need no database, no clock, no filesystem.
- [ ] I have at least one integration test per real collaborator.
- [ ] I have a contract suite and it runs against every implementation.
- [ ] My e2e tests assert exit codes and persisted effects, not internals.
- [ ] No test uses `sleep()`.
- [ ] Every bug I fixed recently has a regression test.
- [ ] My fast suite runs in under a minute.
- [ ] `python lesson_13.py` exits 0 on my machine.
- [ ] `ruff check` and every earlier lesson script still pass.

---

<div align="center">

# ONE FEATURE. FOUR LEVELS. EACH DOING ONE JOB.

### Day 13 — Testing Strategy

*A test suite is a budget.
Spend it where the next bug will actually appear.*

</div>
