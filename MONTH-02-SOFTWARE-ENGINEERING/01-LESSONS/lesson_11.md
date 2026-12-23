<div align="center">

<img src="https://img.shields.io/badge/MONTH_02-SOFTWARE_ENGINEERING-2563EB?style=for-the-badge" />

# DAY 11 — REFACTORING II

### SOLID APPLIED TO ONE FEATURE

<img src="https://img.shields.io/badge/PYTHON-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white" />
<img src="https://img.shields.io/badge/WEEK-02_CLEAN_CODE-2563EB?style=for-the-badge" />
<img src="https://img.shields.io/badge/MONTH-02-DAY_11-16A34A?style=for-the-badge" />

<br>

**ONE REASON TO CHANGE · EXTEND WITHOUT EDITING · SUBSTITUTE FREELY**

*SOLID is not five rules to memorise.
It is five answers to the question "why is this change painful?"*

</div>

---

# TABLE OF CONTENTS

1. Learning Objectives
2. What SOLID Is Really About
3. The Feature We Refactor
4. SRP — Single Responsibility
5. SRP in Practice: Drawing the Boundary
6. OCP — Open/Closed
7. OCP with a Registry
8. LSP — Liskov Substitution
9. LSP Failure Modes
10. ISP — Interface Segregation
11. ISP in Python: Protocols
12. DIP — Dependency Inversion
13. DIP Without a Framework
14. The Whole Refactor, Side by Side
15. What Each Principle Buys (and Costs)
16. Testing a SOLID Design
17. Over-Engineering: When SOLID Hurts
18. Boundaries That Earn Their Place
19. Applying This to the Capstone
20. Repository Pattern, Honestly
21. Strategy Pattern, Honestly
22. Service Layer, Honestly
23. Metrics and Signals
24. The Lab You Ran
25. Anti-Patterns
26. Cheat Sheet
27. Exercises
28. Assessment
29. What Comes Next
30. Revision Notes
31. Completion Checklist
32. Closing

---

# 1. LEARNING OBJECTIVES

By the end of today you can:

- Name which SOLID principle a painful change violates, and why.
- Split a class by "reason to change" rather than by size.
- Add a new behaviour by registering it instead of editing a branch.
- Write a fake that satisfies the same contract as the real implementation.
- Keep interfaces small enough that a fake is trivial.
- Invert a dependency with a `Protocol` and no framework.
- Recognise when SOLID is over-applied and simpler code would win.

---

# 2. WHAT SOLID IS REALLY ABOUT

Each principle answers a specific kind of pain:

| Letter | Principle | Pain it removes |
|---|---|---|
| **S** | Single Responsibility | one change forces edits in unrelated places |
| **O** | Open/Closed | every new case edits an `if` chain |
| **L** | Liskov Substitution | a "drop-in" replacement breaks the caller |
| **I** | Interface Segregation | a fake must implement ten methods it does not need |
| **D** | Dependency Inversion | business logic cannot run without a database |

Notice that all five are about **the cost of the next change**. That is the only reason to
apply any of them, and the reason to skip them when the next change is not coming.

---

# 3. THE FEATURE WE REFACTOR

One small export: read rows, format them, write a file.

**Before** — one class that knows everything:

```python
class ReportService:
    def __init__(self, rows):
        self.rows = rows

    def run(self, kind: str, path: str) -> str:
        if kind == "csv":
            text = "\n".join(f"{row['day']},{row['total']}" for row in self.rows)
        elif kind == "json":
            text = json.dumps(self.rows)
        else:
            raise ValueError(f"unsupported format: {kind}")

        Path(path).write_text(text, encoding="utf-8")
        return text
```

Sixteen lines, and already four reasons to change: a new format, a new data source, a new
destination, and a change to how rows are calculated. That is the smell; SOLID is the
vocabulary for removing it.

---

# 4. SRP — SINGLE RESPONSIBILITY

> **A module should have one reason to change** — one actor who can request the change.

Note what this is **not**: "a class should be small" or "a class should do one thing". A
20-line class can have three responsibilities; a 200-line module can have one.

The test that works:

| Ask | If yes |
|---|---|
| Who asks for format changes? | that is one actor |
| Who asks for storage changes? | a different actor |
| Who asks for the totals to change? | a third |

Three actors, one class: three responsibilities, no matter the size.

In the `before` class, the actors are: whoever owns the export formats, whoever owns the
storage target, and whoever owns the report content. One class, three bosses.

---

# 5. SRP IN PRACTICE: DRAWING THE BOUNDARY

```text
ExportReport        orchestrates one use case      (changes when the flow changes)
CsvFormatter        turns rows into text           (changes when the format changes)
JsonFormatter       …
MemorySource        supplies rows                  (changes when the data source changes)
RecordingSink       writes text                    (changes when the destination changes)
```

The boundary rule: **a class may depend on what it calls, but it must not contain what it
calls.** `ExportReport` may hold a formatter; it must not know that CSV means commas.

Practical method:

1. List the reasons your class could change, in the words of the person requesting them.
2. If more than one actor appears, split along those lines.
3. Name each new piece after its reason.

---

# 6. OCP — OPEN/CLOSED

> **Open for extension, closed for modification:** add behaviour without editing tested code.

The `if kind ==` chain is the canonical violation. Every new format is an edit inside a
function that already works — which means re-testing every existing format, every time.

```python
if kind == "csv": ...
elif kind == "json": ...
elif kind == "md": ...        # the edit that breaks nothing, in theory
```

The theory is where bugs live. The chain also cannot be extended by a caller: formats are a
closed set decided by the library author.

---

# 7. OCP WITH A REGISTRY

```python
class Formatter(Protocol):
    def format(self, rows: list[dict]) -> str: ...

FORMATTERS: dict[str, Formatter] = {"csv": CsvFormatter(), "json": JsonFormatter()}

def register_formatter(name: str, formatter: Formatter) -> None:
    FORMATTERS[name] = formatter
```

```python
class ExportReport:
    def run(self, kind: str, name: str) -> str:
        formatter = FORMATTERS.get(kind)
        if formatter is None:
            raise ValueError(f"unsupported format: {kind}")
        text = formatter.format(self.source.rows())
        self.sink.write(name, text)
        return text
```

Adding Markdown is now: write one class, call `register_formatter("md", ...)`. No edit to
`ExportReport`, no re-test of CSV and JSON, and — importantly — a **plugin** is possible
without forking the library.

Caveat: a registry is indirection. For two formats used in one place, the `if` is clearer.
Adopt it when the set genuinely grows or when callers must extend it.

---

# 8. LSP — LISKOV SUBSTITUTION

> **A subtype must be usable anywhere its base type is, without the caller knowing.**

In a protocol-based design, the "subtype" is any object that satisfies the protocol — so LSP
becomes a behavioural promise:

```python
class RowSource(Protocol):
    def rows(self) -> list[dict]: ...
```

Two implementations, interchangeable:

```python
MemorySource(ROWS).rows()                     # all rows
FilteredSource(ROWS, minimum=1000).rows()     # a subset
```

Both return `list[dict]`, both are safe for `ExportReport`. Substitution holds.

---

# 9. LSP FAILURE MODES

| Failure | Example | Symptom at the caller |
|---|---|---|
| Narrower input | `rows()` raises if the list is empty | crashes where the other source returned `[]` |
| Stronger precondition | needs a database connection configured | use case cannot be tested |
| Weaker postcondition | returns `None` for "no rows" | `TypeError` deep in the formatter |
| New exception | raises `StorageError` for a missing table | boundary maps it to 503 instead of 404 |
| Side effects | writes while reading | duplicate output |

The rule of thumb: if you had to read the implementation to know whether you could pass it,
LSP is broken. Tests that run the **same suite** against two implementations (as today's lab
does) are the practical check.

---

# 10. ISP — INTERFACE SEGREGATION

> **Many small interfaces beat one fat one**, so no client is forced to depend on what it
> does not use.

```python
# fat: a fake must implement all five, four of them meaninglessly
class Repository(Protocol):
    def rows(self): ...
    def save(self, row): ...
    def delete(self, id): ...
    def migrate(self): ...
    def connect(self): ...

# segregated
class RowSource(Protocol):
    def rows(self) -> list[dict]: ...

class TextSink(Protocol):
    def write(self, name: str, text: str) -> None: ...
```

The benefit is concrete: today's `RecordingSink` is five lines because `TextSink` has one
method. A fake is the cheapest test double you will write, and fat interfaces make fakes
expensive.

---

# 11. ISP IN PYTHON: PROTOCOLS

Python's structural typing makes segregation free:

```python
from typing import Protocol

class TextSink(Protocol):
    def write(self, name: str, text: str) -> None: ...

def export(sink: TextSink) -> None: ...

class RecordingSink:            # no inheritance, no import
    def write(self, name, text): ...
```

No base class, no registration, no import of your package in the test. If the object has the
method, it is a sink. That is ISP and DIP at the same time, with zero framework.

---

# 12. DIP — DEPENDENCY INVERSION

> **Depend on abstractions, not on concretions.** High-level policy should not import
> low-level detail.

```text
before:  ReportService ──► pathlib.Path, json, disk
after:   ExportReport  ──► RowSource, TextSink, Formatter
         disk          ──► implements TextSink
```

The arrow reversed: the use case no longer knows what a file is. Consequences:

- tests need no filesystem (today's lab proves the file was never created),
- swapping disk for S3 or stdout is a new sink,
- the use case can run in a request, a job, or a notebook unchanged.

---

# 13. DIP WITHOUT A FRAMEWORK

You do not need a container. Constructor injection is enough:

```python
class ExportReport:
    def __init__(self, source: RowSource, sink: TextSink):
        self.source = source
        self.sink = sink
```

```python
# production
use_case = ExportReport(SqlSource(conn), DiskSink("/tmp"))

# test
use_case = ExportReport(MemorySource(ROWS), RecordingSink())
```

Rules that keep it honest:

- Pass dependencies in; do not construct them inside.
- Default arguments are acceptable for the common case, but the parameter must exist.
- If a constructor takes six dependencies, the class has six responsibilities (SRP again).

---

# 14. THE WHOLE REFACTOR, SIDE BY SIDE

| Concern | Before | After |
|---|---|---|
| read rows | `self.rows`, hardcoded | `RowSource` protocol |
| format | `if/elif` inside `run` | `Formatter` per format, registry |
| write | `Path(...).write_text` inside `run` | `TextSink` protocol |
| add a format | edit `run`, re-test all | register a class |
| test | needs a temp directory | `MemorySource` + `RecordingSink` |
| actors served | 3 | 1 per class |

Same behaviour. The `before` version still passes its tests; the `after` version passes them
**and** survives the next change without edits.

---

# 15. WHAT EACH PRINCIPLE BUYS (AND COSTS)

| Principle | Buys | Costs |
|---|---|---|
| SRP | changes stay local | more files to open |
| OCP | no re-test of working code | indirection (registry, lookup) |
| LSP | drop-in replacements | discipline in the fake |
| ISP | tiny fakes, narrow coupling | more protocol definitions |
| DIP | testable core, swappable edges | wiring at the composition root |

None of these are free. The question is never "is this SOLID?" but "is the next change
likely enough to justify this indirection?".

---

# 16. TESTING A SOLID DESIGN

The shape of the tests tells you whether the design works:

```python
def test_csv_format_is_stable():
    assert CsvFormatter().format(ROWS) == "mon,1200\ntue,980"

def test_use_case_writes_through_the_sink():
    sink = RecordingSink()
    ExportReport(MemorySource(ROWS), sink).run("csv", "out.csv")
    assert "out.csv" in sink.written
```

- No temp directories, no database, no monkeypatching.
- Each principle is testable in isolation: a formatter is a pure function, a sink is a
  recorder, a source is a list.
- Two sources run through the same case prove LSP.

If a test needs a filesystem to check arithmetic, the design is not there yet.

---

# 17. OVER-ENGINEERING: WHEN SOLID HURTS

| Symptom | Cause | Fix |
|---|---|---|
| One protocol, one implementation, forever | speculation | use the concrete class |
| Registry with two entries, both hardcoded | abstraction too early | `if` is fine |
| Factory that returns one class | ceremony | construct directly |
| Interfaces for every class | textbook application | only at real boundaries |
| Six injected dependencies | the class does six things | split by actor |

The honest default for a small project: **one module, plain functions, no protocols**. Add a
boundary when a second implementation exists or a test needs a fake. Day 07's rule of three
applies to interfaces too.

---

# 18. BOUNDARIES THAT EARN THEIR PLACE

Boundaries worth having:

- **time**: `now()` injected, so tests are deterministic,
- **I/O**: disk, network, database,
- **randomness** and ids,
- **external services** with rate limits and failures,
- **configuration** read once at startup (Day 09).

Boundaries that rarely earn their place:

- a protocol over your own dataclass,
- a repository over a list you own,
- a strategy for two branches used in one place,
- an event bus inside a single-process script.

---

# 19. APPLYING THIS TO THE CAPSTONE

The Study Tracker from Month 1, as a worked plan:

| Piece | Responsibility | Boundary |
|---|---|---|
| `models.py` | dataclasses, invariants | none |
| `repository.py` | persistence | `Protocol` + SQLite impl + memory fake |
| `service.py` | use cases (`add_session`, `weekly_total`) | receives repository |
| `formatters.py` | output text | pure functions |
| `cli.py` | parse args, catch taxonomy, exit codes | the only place with `print` |

Refactor order (each a green commit, Day 10):

1. Extract the formatters (pure, easy, immediately testable).
2. Introduce the repository protocol and move SQL out of the service.
3. Add `MemoryRepository` and run the service tests against it.
4. Move error translation into `cli.py` (Day 09 taxonomy).
5. Delete the old paths.

---

# 20. REPOSITORY PATTERN, HONESTLY

A repository hides *how* data is stored behind *what* the domain needs:

```python
class SessionRepository(Protocol):
    def add(self, session) -> None: ...
    def weekly_total(self, start) -> int: ...
```

Honest version:
- methods speak domain language, not SQL (`weekly_total`, not `select_sum`);
- no `Query` objects leaking ORM concepts;
- no lazy loading surprises (LSP again).

Dishonest version: a thin wrapper that just re-exposes `execute(sql)`. If the abstraction
leaks SQL, it is overhead without a boundary.

---

# 21. STRATEGY PATTERN, HONESTLY

Strategy is OCP for behaviour selection:

```python
class Formatter(Protocol):
    def format(self, rows) -> str: ...
```

Honest: the strategies differ in **algorithm**, are chosen at runtime, and each is worth
testing alone.

Dishonest: five strategy classes that each contain one `if` and are chosen by a constant —
that is a lookup table pretending to be a pattern.

---

# 22. SERVICE LAYER, HONESTLY

A service layer is the place where a use case lives:

```python
class ExportReport:
    """One use case: read, format, write."""
```

Honest: it orchestrates collaborators, holds no I/O, and is one screen long.

Dishonest: `ReportService` with fourteen methods covering export, import, validation,
scheduling and email — which is where today's refactor started.

---

# 23. METRICS AND SIGNALS

Signals that a design is drifting:

- **`if kind ==` count** rising in one module (OCP breaking),
- **constructor parameters** above four (SRP breaking),
- **fake complexity**: a fake that needs ten methods means a fat interface (ISP),
- **test setup length**: ten lines of mocks before one assert (DIP missing),
- **fan-in**: one module imported by everything is a god module (Day 08),
- **cycles** between packages: import graph is a design drawing.

You can measure the first two with today's earlier tools (`lesson_08.py`) and the last with a
one-screen script.

---

# 24. THE LAB YOU RAN

`lesson_11.py` implements both designs and checks each principle mechanically:

```text
SOLID, ONE PRINCIPLE AT A TIME

  PASS  SRP  single responsibility
        coupled run() formats, writes and dispatches in one method;
        ExportReport.run() only orchestrates

  PASS  OCP  open for extension
        coupled rejects 'md'; SOLID accepts it after one registration and no edit

  PASS  LSP  substitutable sources
        two different RowSource implementations are interchangeable in the same use case

  PASS  ISP  small interfaces
        RowSource has ['rows'], TextSink has ['write']; a fake sink is enough

  PASS  DIP  depend on protocols
        the use case never touched the filesystem: it depends on protocols, not paths

------------------------------------------------------------------
5/5 principles demonstrated
```

How each check works — worth copying, because each is a review question made executable:

| Check | Mechanic |
|---|---|
| SRP | `inspect.getsource` on both `run` methods: one contains `json.dumps` and `write_text`, the other contains neither |
| OCP | `run("md")` raises on the coupled class; after `register_formatter`, the SOLID one returns Markdown |
| LSP | the same use case is driven by `MemorySource` and `FilteredSource`, with no caller change |
| ISP | `vars(RowSource)` and `vars(TextSink)` each contain exactly one method |
| DIP | exporting through `RecordingSink` leaves no file on disk |

```bash
python lesson_11.py           # the five checks
python lesson_11.py --show   # the coupled implementation
```

---

# 25. ANTI-PATTERNS

| Anti-pattern | Cost | Fix |
|---|---|---|
| One class, three actors | changes collide in one file | split by actor (SRP) |
| New format = new `elif` | regression risk in every format | registry (OCP) |
| Subclass that narrows input | caller crashes only in production | keep the contract (LSP) |
| Fat interface | expensive fakes | segregate (ISP) |
| Service constructing its own DB connection | untestable core | inject (DIP) |
| Protocol per class | ceremony, no value | concrete until a second impl |
| Repository exposing `execute(sql)` | leaks the abstraction | speak domain language |
| Six injected dependencies | class does too much | split, then inject fewer |

---

# 26. CHEAT SHEET

```python
# SRP: orchestrate, do not contain
class ExportReport:
    def run(self, kind, name):
        formatter = FORMATTERS[kind]
        text = formatter.format(self.source.rows())
        self.sink.write(name, text)

# OCP: registry instead of branches
register_formatter("md", MarkdownFormatter())

# LSP: same suite, two implementations
for source in (MemorySource(ROWS), FilteredSource(ROWS, 1000)):
    ExportReport(source, RecordingSink()).run("csv", "x")

# ISP: one method per protocol
class TextSink(Protocol):
    def write(self, name: str, text: str) -> None: ...

# DIP: inject, never construct
ExportReport(MemorySource(ROWS), RecordingSink())
```

```bash
python lesson_11.py            # five checks
python lesson_08.py --path .   # signature signals (arity, clusters)
```

---

# 27. EXERCISES

1. **Name the actor.** For three classes in your capstone, list who could request a change
   to each. Split any class with two actors.
2. **Kill an `elif`.** Find an `if kind ==` chain and convert it to a registry with two
   entries; then add a third format without editing the consumer.
3. **Fake audit.** Write a fake for your repository. If it needs more than three methods, the
   interface is too fat — segregate it.
4. **Invert one dependency.** Move one filesystem or `datetime.now()` dependency into a
   constructor parameter and make a test that runs without it.
5. **Over-engineering check.** Find an abstraction with exactly one implementation and
   decide, in writing, whether it earns its place.
6. **Capstone plan.** Write the five-step refactor plan from section 19 for your own project
   with commit messages attached.

---

# 28. ASSESSMENT

1. State SRP in terms of actors, not size.
2. Give the symptom that tells you OCP is broken.
3. What does LSP require of a `RowSource` implementation, behaviourally?
4. Why does a fat interface make tests expensive?
5. Explain dependency inversion in one sentence, using the word "import".
6. Name two signals that you have over-applied SOLID.
7. Which boundary is almost always worth having, and which is usually not?
8. What does today's lab check for DIP, mechanically?

---

# 29. WHAT COMES NEXT

Day 12 — **Static analysis: ruff, mypy and pre-commit.**
Week 2 ends with the design vocabulary in place and the machines enforcing the parts that
should never reach a reviewer: unused code, wrong types, unformatted diffs. The CI from Day
06 gets its missing steps.

---

# 30. REVISION NOTES

## The Rules in Nine Lines

```text
split by actor, not by size
a new case should be a registration, not an edit
a subtype must not surprise the caller
many small interfaces beat one fat one
the core does not import the edges
inject, never construct
indirection must be paid for by a real second case
test doubles are the cheapest proof of a boundary
before adding a pattern, name the change it makes cheap
```

## The Two Questions Before Adding an Abstraction

1. What second implementation exists, or is genuinely coming?
2. What test gets cheaper or possible because of this boundary?

---

# 31. COMPLETION CHECKLIST

- [ ] I can list the actors behind each of my classes.
- [ ] I added behaviour by registration at least once.
- [ ] I can explain LSP as a behavioural promise, not a class hierarchy.
- [ ] My fakes are short because my interfaces are narrow.
- [ ] My core logic imports no I/O library.
- [ ] I have tested one use case with a fake source and a fake sink.
- [ ] I removed or refused an abstraction that had no second implementation.
- [ ] `python lesson_11.py` exits 0 on my machine.
- [ ] All earlier lesson scripts and the CI workflow still pass.
- [ ] I wrote the five-step SOLID refactor plan for my capstone.

---

<div align="center">

# ONE REASON TO CHANGE. EXTEND WITHOUT EDITING. SUBSTITUTE FREELY.

### Day 11 — SOLID Applied

*A pattern you cannot justify with a second case
is a tax you are paying in advance for a refund you will never claim.*

</div>
