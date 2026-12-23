<div align="center">

<img src="https://img.shields.io/badge/MONTH_02-SOFTWARE_ENGINEERING-2563EB?style=for-the-badge" />

# DAY 10 — REFACTORING I

### SMELLS · EXTRACT · INLINE · MOVE

<img src="https://img.shields.io/badge/PYTHON-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white" />
<img src="https://img.shields.io/badge/WEEK-02_CLEAN_CODE-2563EB?style=for-the-badge" />
<img src="https://img.shields.io/badge/MONTH-02-DAY_10-16A34A?style=for-the-badge" />

<br>

**SAME BEHAVIOUR · BETTER SHAPE · PROVEN GREEN**

*Refactoring is the only kind of change that must be boring.
The moment it becomes interesting, it is a rewrite.*

</div>

---

# TABLE OF CONTENTS

1. Learning Objectives
2. What Refactoring Is
3. The Safety Net
4. Small Steps, Green Commits
5. The Smell Catalogue
6. Extract Function
7. Inline Function
8. Move Function
9. Rename
10. Extract Variable
11. Replace Temp with Query
12. Decompose Conditionals
13. Replace Nested Conditional with Guards
14. Replace Conditional with Polymorphism
15. Introduce Parameter Object
16. Replace Magic Literal
17. Split Phase
18. Separate Query from Modifier
19. Remove Dead Code
20. Tame Global State
21. Strangler Pattern
22. Refactoring the Tests
23. Refactor or Rewrite
24. Measuring the Result
25. Refactor Commits and Pull Requests
26. The Lab You Ran
27. Anti-Patterns
28. Cheat Sheet
29. Exercises
30. Assessment
31. What Comes Next
32. Revision Notes + Completion Checklist

---

# 1. LEARNING OBJECTIVES

By the end of today you can:

- Define refactoring precisely and recognise when a change is not one.
- Run a refactor with tests proving behaviour did not change.
- Apply six named refactorings from memory: extract, inline, move, rename, split phase,
  separate query from modifier.
- Name the smell before you rename the file.
- Measure whether the refactor actually improved anything.
- Write the commit and PR that make a refactor reviewable.

---

# 2. WHAT REFACTORING IS

> **Refactoring: a change to the structure of code that does not change its observable
> behaviour.**

Two consequences follow immediately:

1. If behaviour changes, it was not a refactor — it was a fix or a feature wearing a
   disguise.
2. "Does not change behaviour" needs **evidence**, otherwise it is a belief.

The word is often used for "I rewrote it and it still works". That is a rewrite: the tests
were probably rewritten too, so nothing proves equivalence.

Why bother, when the code already works? Because the cost of a change is proportional to how
hard the code is to understand, and refactoring is how you lower that cost **before** you
need to change it.

---

# 3. THE SAFETY NET

You cannot refactor what you cannot verify. In order of preference:

| Situation | Net |
|---|---|
| Tests exist and pass | run them continuously |
| Tests exist but are thin | add tests around the part you will touch |
| No tests | write **characterization tests** first (Day 07) |

A characterization test is a camera, not a specification: it records what the code does now,
including the parts you consider wrong. You keep them green during the refactor, then decide
separately whether the recorded behaviour should change.

```python
def test_import_readings_mixed():
    assert import_readings(["5", "abc", "0"]) == {
        "accepted": [5],
        "rejected": [(1, "not a number"), (2, "must be positive")],
        "total": 5,
    }
```

That single assertion is what let today's lab prove the refactor was safe across seven cases.

---

# 4. SMALL STEPS, GREEN COMMITS

The discipline that makes refactoring safe:

1. One refactoring per commit.
2. Tests green **before** you start and **after** each step.
3. If a step goes red, undo it — do not "fix forward" inside a refactor.
4. No behaviour change snuck in. If you discover one you need, finish the refactor first,
   commit, then make the change as its own commit.

```bash
git commit -m "refactor(readings): extract parse_reading"
git commit -m "refactor(readings): extract classify"
git commit -m "refactor(readings): split the report into summarise"
```

Three commits, each revertable, each reviewable, each green. Day 04's `revert` is what makes
this cheap; Day 02's message discipline is what makes it legible.

---

# 5. THE SMELL CATALOGUE

Smells are not bugs; they are **hints that change will be expensive**.

| Smell | Symptom | Refactoring |
|---|---|---|
| Long function | 40+ lines, several jobs | Extract Function |
| Deep nesting | 4+ levels of `if` | Guards, decompose conditional |
| Long parameter list | 5+ arguments | Parameter object |
| Duplicated code | same block twice | Extract, then share |
| Long class / god module | 20 methods, unrelated | Move, split by responsibility |
| Feature envy | a function mostly reads another object | Move Function |
| Data clumps | same three fields travel together | Parameter object |
| Primitive obsession | `str` for everything | Small value types |
| Switch on type | `if kind == ...` in five places | Polymorphism |
| Temporary field | attribute used in one method | Extract local or move |
| Comments explaining blocks | "this part does X" | Extract Function, delete comment |
| Global mutable state | module-level list/dict | Pass it in, or wrap it |
| Side effects in a getter | query writes | Separate Query from Modifier |
| Magic literals | `13.5`, `"KES"` scattered | Named constant or type |

Name the smell in the commit message when it helps: `refactor(readings): remove duplication
in the two validators`.

---

# 6. EXTRACT FUNCTION

**When:** a block needs a comment, a function does two things, a loop body is complex.

**Mechanics:**

1. Create the new function, named for **what** it does, not how.
2. Copy the block; make parameters of the variables it reads; return what it produces.
3. Replace the block with a call.
4. Run the tests.
5. If the name is bad, rename it now — that is the cheapest moment.

```python
# before
for number, line in enumerate(lines):
    try:
        value = int(line.strip())
    except ValueError:
        rejected.append((number, "empty" if not line.strip() else "not a number"))
        continue
    ...

# after
for number, line in enumerate(lines):
    try:
        value = parse_reading(line)
    except ValueError:
        rejected.append(Rejected(number, "empty" if not line.strip() else "not a number"))
        continue
```

Extract by abstraction level, not by line count. A four-line extraction with a good name is
worth more than a forty-line function with a good name.

---

# 7. INLINE FUNCTION

**When:** a function is a one-line wrapper that adds no meaning, or an abstraction invented
too early (Day 07's AHA).

```python
# before: three wrappers, no information
def get_rows(): return store.rows()
def rows_list(): return get_rows()

# after
store.rows()
```

Inlining is not a step backwards: it removes indirection you cannot justify, and it is often
the first move when a premature abstraction starts sprouting flags.

---

# 8. MOVE FUNCTION

**When:** a function uses another module's data more than its own (feature envy), or a module
has grown several responsibilities.

```text
report/formats.py     format_currency()      ← belongs to money
money/format.py       format_currency()
```

Mechanics: move the code, update imports, run tests. If callers are many, keep a temporary
re-export for one release and remove it deliberately (Day 08's migration order).

Rule of thumb: a function should live next to the data it changes most often.

---

# 9. RENAME

Rename is the highest-value, lowest-risk refactor, and the one people skip.

Mechanics:

1. Rename the definition.
2. Rename call sites (your editor or `grep -rn`).
3. Run the tests.
4. Commit on its own: `refactor(readings): rename total to accepted_total`.

Two rules:

- Never mix a rename with a behaviour change — the diff becomes unreadable (Day 05).
- Rename in the vocabulary of the domain, not of the implementation (`parse_reading`, not
  `do_int`).

---

# 10. EXTRACT VARIABLE

**When:** an expression is complex or repeated, or its meaning is not obvious.

```python
# before
if rates.tax + rates.service - rates.discount > 0.25:
    ...

# after
net_rate = rates.tax + rates.service - rates.discount
if net_rate > 0.25:
    ...
```

Extract the **idea**, not the characters: `net_rate` communicates; `tmp` does not.

---

# 11. REPLACE TEMP WITH QUERY

**When:** a temporary variable is computed in one place and needed later, forcing a long
function so it stays in scope.

```python
# before
def report(rows, rates):
    total = sum(rows) * (1 + rates.tax)
    if total > 1000:
        return f"large: {total}"
    return f"small: {total}"

# after
def total(rows, rates):
    return sum(rows) * (1 + rates.tax)

def report(rows, rates):
    value = total(rows, rates)
    return f"{'large' if value > 1000 else 'small'}: {value}"
```

Trade-off: a query may be recomputed. In Python that is almost always cheaper than the
readability you gain; if it is not, cache deliberately and say why.

---

# 12. DECOMPOSE CONDITIONALS

**When:** an `if` condition needs a comment, or the branches are long.

```python
# before
if user.active and user.subscription and user.subscription.state == "paid" and not user.blocked:
    ...

# after
def can_generate_report(user) -> bool:
    return user.active and not user.blocked and has_paid_subscription(user)

if can_generate_report(user):
    ...
```

The name is now the documentation, the condition is testable in isolation, and the `if` reads
like English.

---

# 13. REPLACE NESTED CONDITIONAL WITH GUARDS

**When:** happy path is buried four levels deep.

```python
# before
def value_of(record):
    if record is not None:
        if "value" in record:
            if record["value"] is not None:
                return record["value"]
    return 0

# after
def value_of(record):
    if not record or record.get("value") is None:
        return 0
    return record["value"]
```

Guards turn "what must be true" into a list of early exits, and leave the happy path
unindented. This is Day 07's nesting rule in mechanical form.

---

# 14. REPLACE CONDITIONAL WITH POLYMORPHISM

**When:** the same `if kind == ...` appears in three places and grows a branch every quarter.

```python
# before
def render(report, kind):
    if kind == "csv":
        return to_csv(report)
    if kind == "json":
        return to_json(report)

# after
class CsvRenderer:  def render(self, report): ...
class JsonRenderer: def render(self, report): ...
```

This is the bridge to Day 11 (SOLID): the condition was a missing abstraction. Do not do it
for two branches used once — that is polymorphism for its own sake.

---

# 15. INTRODUCE PARAMETER OBJECT

Day 08 covered it; in refactoring terms it is a **move**: take a data clump and give it a
name, then let the functions shrink.

```python
@dataclass(frozen=True)
class Rates:
    tax: float
    service: float
    discount: float
    currency: str
```

After the move, three signatures got shorter and one validation place appeared.

---

# 16. REPLACE MAGIC LITERAL

```python
# before
if len(rows) > 500:
    chunk(rows, 200)

# after
MAX_ROWS_INLINE = 500
CHUNK_SIZE = 200
```

The point is not the constant; it is that the name gives you a place to ask "why 500?".

---

# 17. SPLIT PHASE

**When:** one function parses input, computes, and renders output — the classic tangle.

```text
parse(lines) → classify(lines) → summarise(accepted, rejected) → import_readings()
```

Three phases, three names, three testable units. This is exactly what today's lab does, and
it is why the "after" version has a nesting depth of 2 instead of 5.

Rule: each phase should be callable and testable **without** the others.

---

# 18. SEPARATE QUERY FROM MODIFIER

Day 08's command-query separation, applied as a refactoring:

```python
# before: prints, mutates a global, and returns a report
def import_readings(lines, verbose=True): ...

# after
def classify(lines): ...            # query
def summarise(accepted, rejected): ...  # query
def import_readings(lines): ...     # composition, no printing
```

Printing moves to the caller (the CLI boundary, Day 09). The library becomes usable from a
test, a web request, or a batch job without capturing stdout.

---

# 19. REMOVE DEAD CODE

```python
# delete: the flag is always True, the branch never runs
if legacy_mode:
    ...
```

Dead code is worse than missing code: it implies intent, costs reading time, and cannot be
covered by tests. Git remembers it (Day 04), so deletion is safe.

---

# 20. TAME GLOBAL STATE

Module-level mutable state makes tests order-dependent and concurrency unsafe.

```python
# before
TOTAL = 0
def import_readings(lines):
    global TOTAL
    ...

# after
def import_readings(lines) -> dict:
    accepted, rejected = classify(lines)
    return summarise(accepted, rejected)
```

If you truly need shared state, wrap it in an object passed explicitly — then the dependency
is visible in the signature (Day 08) instead of hidden in the module.

---

# 21. STRANGLER PATTERN

For code too big to refactor in one go:

1. Put the new implementation behind the old interface.
2. Route one caller at a time.
3. Delete the old path when the last caller moves.

```text
callers ──► old_import() ──► new import_readings()   (phase 1)
callers ──► import_readings()                        (phase 2)
```

Each phase is a commit, each phase is green, and the old code dies by exhaustion rather than
by decree.

---

# 22. REFACTORING THE TESTS

Tests are code and deserve the same treatment — carefully, because they are your net:

- Name tests after behaviour (`test_rejects_zero`), not after methods.
- One assertion concept per test; several asserts are fine if they describe one outcome.
- Remove duplicated setup into fixtures **after** the production refactor is green.
- Never weaken an assertion to make a refactor pass. That is how the net gets holes.

A useful rule: if you had to change a test to make a refactor green, the refactor changed
behaviour. Stop and find out what.

---

# 23. REFACTOR OR REWRITE

| Refactor | Rewrite |
|---|---|
| behaviour fixed | behaviour may change |
| tests stay green | tests usually rewritten |
| incremental, revertable | big bang |
| safe in an afternoon | needs a deadline and a fallback |

Rewrite when the design is wrong at the root and the code has few users. Refactor when the
code has users, a history, and behaviour worth preserving. Most "we should rewrite this"
projects are refactors that were never scoped.

If you must rewrite: keep both versions runnable, route traffic gradually, and make the old
one deletable in one commit.

---

# 24. MEASURING THE RESULT

A refactor should produce numbers, not adjectives:

| Measure | Before | After |
|---|---|---|
| functions | 1 | 4 |
| longest function | 26 | 18 |
| nesting depth | 5 | 2 |
| module globals | 2 | 0 |
| prints inside the library | 1 | 0 |
| behaviour cases passing | — | 7/7 identical |

Those are the real numbers from today's lab. They are also the table you paste into the PR
description (Day 05) so a reviewer can see the point of the change without reading every
line.

---

# 25. REFACTOR COMMITS AND PULL REQUESTS

```bash
git commit -m "refactor(readings): extract parse_reading"
```

- `refactor:` type says "no behaviour change" and lowers the reviewer's blood pressure.
- One refactoring per commit; a PR of five `refactor:` commits is reviewable, one commit with
  five refactorings is not.
- Description states: the smell, the refactoring applied, the metrics, and "tests unchanged
  and green".
- Do not mix formatting, renaming and logic — pick one per commit.

---

# 26. THE LAB YOU RAN

`lesson_10.py` holds two versions of the same program as source strings, loads both as
modules, and runs the same seven cases through each:

```text
BEHAVIOUR EQUIVALENCE
  PASS  empty list   {'accepted': [], 'rejected': [], 'total': 0}
  PASS  one value    {'accepted': [5], 'rejected': [], 'total': 5}
  PASS  mixed        {'accepted': [5, 7], 'rejected': [(1, 'not a number'), (2, 'must be positive'), (3, 'empty')], 'total': 12}
  PASS  only blanks  …
  PASS  negatives    …
  PASS  padded       {'accepted': [12, 13], 'rejected': [], 'total': 25}
  PASS  bad text     …

METRICS
  measure       before   after
  functions          1       4
  longest           26      18
  deepest             5       2
  params              2       2
  globals             2       0
  prints              1       0

PASS   behaviour identical across 7 cases
PASS   every metric improved or stayed meaningful
```

The `BEFORE` version is a genuine tangle: a 26-line function, five levels of nesting, two
module-level globals, a `print` inside the library, and `global TOTAL`. The `AFTER` version
is parse → classify → summarise, with a `Rejected` dataclass instead of bare tuples.

Two details worth copying into your own work:

- The equivalence is **executable**, not asserted in prose.
- The metrics are computed, so "it got better" is not a matter of taste.

Run it:

```bash
python lesson_10.py           # equivalence + metrics
python lesson_10.py --show   # print both sources
```

---

# 27. ANTI-PATTERNS

| Anti-pattern | Cost | Fix |
|---|---|---|
| "Refactor" that changes behaviour | Tests rewritten to match | separate commits |
| Big-bang refactor branch | Conflicts, fear, abandonment | small steps, merge daily |
| Weakening a test to go green | Net now has holes | stop, find the behaviour change |
| Renaming inside a logic commit | Unreviewable diff | one rename per commit |
| Extracting on the second sighting | Premature abstraction | rule of three |
| Refactoring without tests | Unverified change | characterize first |
| Cleaning unrelated files in the same PR | Scope creep (Day 05) | separate PR |
| Measuring nothing | "It feels cleaner" | metrics before/after |

---

# 28. CHEAT SHEET

```bash
# the safe loop
python -m pytest -q              # green before
# one refactoring
python -m pytest -q              # green after
git commit -m "refactor(scope): extract parse_reading"
```

| Smell | Refactoring |
|---|---|
| needs a comment | Extract Function |
| 5+ parameters | Parameter Object |
| data clump | Parameter Object |
| 4+ nested levels | Guards |
| `if kind ==` repeated | Polymorphism |
| query with side effect | Separate Query from Modifier |
| one function, three phases | Split Phase |
| duplicated block | Extract, then share |
| unused flag/branch | Delete |
| module-level mutable | Pass it explicitly |

```bash
python lesson_10.py --show        # before and after, side by side
```

---

# 29. EXERCISES

1. **Characterize first.** Pick an untested function and write three characterization tests
   before touching it. Run them, then refactor one thing.
2. **Extract three.** Take today's `BEFORE` and stop after each extraction; run the
   equivalence suite after each step. Note which step broke something.
3. **Rename pass.** Rename one misleading identifier across the codebase as its own commit.
   Check the diff for accidental behaviour changes.
4. **Split phase.** Find a function that parses, computes and prints; split it and move the
   printing to the boundary.
5. **Kill a global.** Remove one module-level mutable and thread the state through
   parameters; measure the nesting depth before and after.
6. **Measure.** Produce a before/after metric table for your capstone and put it in a PR
   description.

---

# 30. ASSESSMENT

1. Define refactoring in one sentence, including what must not change.
2. What is a characterization test, and when do you need one?
3. Why must a failed step be reverted rather than fixed forward inside a refactor?
4. Name the refactoring for: data clump, deep nesting, `if kind ==` repeated, query that
   prints.
5. What does "split phase" produce, and how do you know the split is right?
6. Why is deleting dead code safer than leaving it?
7. What do you do when a refactor forces you to change a test?
8. Give two numbers that would show a refactor improved a function.

---

# 31. WHAT COMES NEXT

Day 11 — **Refactoring II: SOLID applied.**
Today moved code into the right place; tomorrow decides what the boundaries between those
places should be, using the repository, service and strategy from your capstone as the
worked example.

---

# 32. REVISION NOTES + COMPLETION CHECKLIST

## The Rules in Eight Lines

```text
refactoring changes shape, never behaviour
prove equivalence with tests, not with confidence
one refactoring per commit, green before and after
name the smell before you move the code
extract by abstraction level, not line count
move code to where the data lives
split phases: parse → compute → render
measure before and after, then write it in the PR
```

## The Two Questions Before You Start

1. Do I have a test that would fail if I broke this behaviour?
2. Can I describe this step as one named refactoring, in one commit?

## Checklist

- [ ] I can define refactoring and say why a rewrite is different.
- [ ] I wrote characterization tests before touching untested code.
- [ ] I performed one refactoring per commit, green each time.
- [ ] I named the smell I was removing in the commit message.
- [ ] I split a multi-phase function and moved printing to the boundary.
- [ ] I removed a global or a dead branch and the suite stayed green.
- [ ] I produced a before/after metric table.
- [ ] `python lesson_10.py` exits 0 on my machine.
- [ ] `lesson_07.py`, `lesson_08.py`, `lesson_09.py` still pass after today's changes.
- [ ] My PR description states the smell, the refactoring and the measurements.

---

<div align="center">

# SAME BEHAVIOUR. BETTER SHAPE. PROVEN GREEN.

### Day 10 — Refactoring I

*A refactor that cannot be reverted in one command
was not a refactor, it was a bet.*

</div>
