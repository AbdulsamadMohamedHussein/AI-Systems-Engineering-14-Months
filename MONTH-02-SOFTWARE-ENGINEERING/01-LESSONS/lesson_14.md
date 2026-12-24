<div align="center">

<img src="https://img.shields.io/badge/MONTH_02-SOFTWARE_ENGINEERING-2563EB?style=for-the-badge" />

# DAY 14 — TEST DESIGN

### PARTITIONS · BOUNDARIES · TABLES · PROPERTIES

<img src="https://img.shields.io/badge/PYTHON-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white" />
<img src="https://img.shields.io/badge/WEEK-03_TESTING-06B6D4?style=for-the-badge" />
<img src="https://img.shields.io/badge/MONTH-02-DAY_14-16A34A?style=for-the-badge" />

<br>

**FIVE PLANTED DEFECTS · FOUR WAYS TO LOOK FOR THEM**

*Writing tests is easy.
Choosing which tests to write is the skill.*

</div>

---

# TABLE OF CONTENTS

1. Learning Objectives
2. The Question Today Answers
3. Equivalence Partitioning
4. Partitioning `badge_for`
5. What Partitions Hide
6. Boundary Value Analysis
7. The Three-Point Rule
8. Off-by-One: The Most Expensive Character
9. The Edges of the Domain
10. Table-Driven Tests
11. Keeping the Table as Data
12. When a Table Beats a Function
13. Property-Based Thinking
14. Properties Instead of Examples
15. An Oracle Property
16. Invariants
17. Generators Are a Design Decision
18. What Randomness Cannot See
19. Seeded, Therefore Reproducible
20. Shrinking a Counterexample
21. Mutation Testing: Measuring the Tests
22. Reading the Matrix
23. Combining Techniques
24. The Cost of a Case
25. Test Design in Code Review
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

- Split an input space into equivalence classes and defend the split.
- Place boundary tests at every edge, including the edges of the domain itself.
- Write a table-driven test where a new case costs one line.
- State a property, choose a generator, and explain what that generator cannot see.
- Explain why a test that catches a bug 88% of the time is not a test you can rely on.
- Kill a planted defect with the cheapest suite that actually detects it.

---

# 2. THE QUESTION TODAY ANSWERS

Day 13 decided **where** a test lives. Today answers the harder question: **which inputs**.

Every suite is a sample of an input space that is usually infinite. `badge_for` accepts any
integer, and nobody will write four billion tests. Test design is the discipline of choosing a
sample small enough to run in a second and complete enough to catch the defects that will
actually happen.

Three techniques cover most of that ground, and one measurement tells you whether they worked:

| Technique | Chooses cases by | Blind spot |
|---|---|---|
| Equivalence partitioning | grouping inputs that should behave the same | the edges between groups |
| Boundary value analysis | sitting on the edges | the interior of a group |
| Property-based testing | generating many inputs and checking a rule | whatever the generator never emits |
| **Mutation testing** | **planting defects and counting kills** | none — it measures the tests, not the code |

---

# 3. EQUIVALENCE PARTITIONING

Two inputs are **equivalent** if the code cannot tell them apart. If `badge_for(120)` and
`badge_for(130)` must both return `"bronze"`, testing both is testing the same thing twice.

So: partition the input space into classes where the behaviour is uniform, then test one
representative per class. The number of tests becomes the number of behaviours, not the number
of inputs.

For `badge_for` the specification gives the classes directly:

| Class | Range | Behaviour |
|---|---|---|
| invalid | `< 0` | raises `ValueError` |
| none | `0 .. 99` | `"none"` |
| bronze | `100 .. 499` | `"bronze"` |
| silver | `500 .. 1499` | `"silver"` |
| gold | `1500 ..` | `"gold"` |

Five classes, therefore five tests, plus one for the error case if you count it separately.
That is the *entire* logic of the function, written as a test list.

**Partitioning is where you find missing requirements.** Note what the table forces you to
decide: is `-1` invalid, or is it "none"? What about a total of exactly `0` — a real user who
has studied nothing? The test design surfaces the question, and the answer belongs in the spec,
not in a comment inside the test.

---

# 4. PARTITIONING `badge_for`

The lab encodes the five classes as hand-picked examples — the suite almost everybody writes
first:

```python
def example_suite() -> Suite:
    return [
        raises_case(-5),          # invalid
        value_case(0, "none"),    # none
        value_case(45, "none"),
        value_case(120, "bronze"),
        value_case(600, "silver"),
        value_case(2000, "gold"),
    ]
```

Six cases, one per behaviour, all of them "obviously right". Run against the real
implementation, all six pass.

Now run the same six against a copy of the function where `>=` became `>`:

```python
if total_minutes > threshold:   # one character wrong
```

All six still pass. `120` is not a threshold, `600` is not a threshold, `2000` is not a
threshold. Every chosen value is **comfortably inside** its class, and the defect lives exactly
on the boundary between two classes.

That is the structural weakness of representative examples, and it is not a mistake you can fix
by trying harder: the technique does not look where the defect is.

---

# 5. WHAT PARTITIONS HIDE

Partitions assume the class is uniform. Real defects usually break that assumption in one of
three places:

1. **At the edge.** `>=` versus `>`, `<=` versus `<`, an inclusive range written as exclusive.
2. **In a sub-band nobody mentioned.** "Silver is 500 and above" implemented as
   "500 to 1399, then bronze again" — a plausible copy-paste accident.
3. **Outside the assumed domain.** Negatives, zero, empty string, `None`. The code either
   guards against them or quietly produces nonsense.

Partitioning covers none of those three. It is still worth doing first, because it is what
turns a paragraph of requirements into a list of behaviours — the skeleton everything else
attaches to.

---

# 6. BOUNDARY VALUE ANALYSIS

If a defect is likely to sit at the edge of a class, then test the edge — and the two values
next to it.

For a threshold `t`:

```text
t - 1   the last value of the lower class
t       the first value of the upper class
t + 1   the second value of the upper class
```

`t` and `t - 1` are the pair that separates a correct comparison from an off-by-one. `t + 1` is
cheap insurance against a defect that skips the first element of the upper class (an
accidental `t + 1` in the source, or a range written as `t+1 .. next-1`).

For `badge_for` that is three values per threshold, three thresholds, plus the two edges of the
domain itself:

- `-1` must raise.
- `0` must be `"none"` — zero is a legal total, not an error.
- `99, 100, 101`
- `499, 500, 501`
- `1499, 1500, 1501`

Eleven cases instead of six, and they kill four of the five planted mutants.

**Why `0` and `-1` matter separately.** The valid domain is `[0, ∞)`. Its lower edge is `0`
and the first invalid value is `-1`. A test that only checks `-5` proves the guard exists
somewhere below zero; it does not prove that `0` is allowed. That single distinction is mutant
M4, and it is one of the defects the example suite happened to catch only because I wrote
`value_case(0, "none")` by hand.

---

# 7. THE THREE-POINT RULE

A rule of thumb worth memorising:

> **Any comparison in the source is a place where three test values belong.**

`>=`, `>`, `<=`, `<`, `==`, `in`, `range(a, b)`: each one is a boundary in disguise. When you
review a diff, read the comparisons and write the three points.

```python
if total_minutes >= threshold:      # test threshold - 1, threshold, threshold + 1
if 500 <= minutes <= 1399:          # test 499, 500, 1399, 1400
if not 0 < ratio < 1:               # test 0, 1, and a value between
```

The rule scales down as well as up: it tells you when to *stop*. Once every comparison has its
three points, more cases in the same class add nothing.

---

# 8. OFF-BY-ONE: THE MOST EXPENSIVE CHARACTER

`>` instead of `>=` is the single most common defect in range logic, and it is invisible to
every test that avoids the exact threshold.

It is also invisible in review: the line reads naturally either way. So it survives code
review, survives the example suite, survives manual testing with round numbers, and surfaces in
production as "my 1500 minutes show silver, not gold" — a support ticket nobody can reproduce
because it only happens at one value.

The mutation matrix in the lab makes the cost concrete:

| Suite | Cases | Kills `>` for `>=`? |
|---|---|---|
| examples | 6 | no |
| boundary | 11 | yes |
| table | 12 | yes |
| property (40 seeds) | 80 | **sometimes — 35 of 40 seeds** |

Three of those four columns are the lesson of the day: a boundary test is reliable, an example
test is blind, and a random test is *unreliable* — the worst of the three, because it teaches
you to trust a suite that fails to fail.

---

# 9. THE EDGES OF THE DOMAIN

Boundaries are not only the thresholds the spec names. The domain itself has edges:

| Domain | Lower edge | First invalid |
|---|---|---|
| `list[int]` total | `[]` | `None` |
| `str` minutes | `""` | `None` |
| positive integer | `1` | `0` and `-1` |
| `0 .. 100` percent | `0` | `-1` |

Ask two questions for each function:

1. What is the **smallest legal** input, and is there a test for it?
2. What is the **first illegal** input, and is there a test that it is rejected — with the right
   exception, not merely *some* exception?

The second question is what separates a real guard from an accident. `_no_guard` returns
`"none"` for `-5`; `_zero_rejected` raises for `0`. Both are one-line omissions, and both are
edge cases.

---

# 10. TABLE-DRIVEN TESTS

A table-driven test keeps the cases in data and the machinery in one function:

```python
def threshold_table() -> list[tuple[int, str | type[ValueError]]]:
    rows = [(-1, ValueError), (0, "none")]
    previous = "none"
    for name, threshold in sorted(TIERS, key=lambda tier: tier[1]):
        rows.extend([(threshold - 1, previous), (threshold, name), (threshold + 1, name)])
        previous = name
    rows.append((3000, "gold"))
    return rows
```

```python
def table_suite() -> Suite:
    probes = []
    for minutes, expected in threshold_table():
        if expected is ValueError:
            probes.append(raises_case(minutes))
        else:
            probes.append(value_case(minutes, expected))
    return probes
```

Twelve rows. Adding the thirteenth is a tuple, not a function.

The lab's matrix shows the table kills **exactly** the same mutants as the hand-written
boundary suite — `X X X X ·`, identical. That is the honest result: table-driven tests are not
a better *technique* than boundary analysis, they are a better *container* for it.

---

# 11. KEEPING THE TABLE AS DATA

Three properties make a table worth its name:

1. **It is data**, so a reviewer can read the intended behaviour without reading loop code.
2. **It is complete or it is visibly incomplete** — twelve rows printed is a list you can audit;
   twelve near-identical test functions are a list you skim.
3. **It can be generated** from the same constants the code uses (`TIERS` here), which keeps
   tests and implementation from drifting apart when a threshold changes.

The last point has a sharp edge: if the table is generated from `TIERS`, and `TIERS` is wrong,
the table is wrong in the same direction and the test passes. That is why the lab keeps a
`reference()` function written independently, and why §15 exists.

---

# 12. WHEN A TABLE BEATS A FUNCTION

| Situation | Prefer |
|---|---|
| many cases with the same shape | table |
| each case needs different setup | separate functions |
| the expected value is a constant | table |
| the expected value needs a computation | property, or a helper the reviewer can audit |
| the case is a regression for a named bug | separate function named after the bug |
| a new case must be cheap to add | table |

The regression case is the exception that matters: `test_bug_412_zero_minutes_is_valid` carries
knowledge a row in a table cannot. Keep both — the table for coverage, the named test for
memory.

---

# 13. PROPERTY-BASED THINKING

An example asserts one fact: `badge_for(120) == "bronze"`.

A property asserts a rule that must hold for **every** input, and then searches for a
counterexample:

```text
for all n >= 0:   badge_for(n) == reference(n)
for all a <= b:   rank(badge_for(a)) <= rank(badge_for(b))
```

You do not list the inputs; you describe the rule and let a generator look for the input that
breaks it. That is the shift in thinking this section is about: from *"what should this return?"*
to *"what must always be true?"*

---

# 14. PROPERTIES INSTEAD OF EXAMPLES

Why bother? Because properties cover the interior of the input space without hand-writing
cases, and because they survive refactors that change the cases but not the rule.

Four kinds of property are worth knowing:

| Kind | Shape | Example |
|---|---|---|
| **Oracle** | same result as an independent implementation | `badge_for(n) == reference(n)` |
| **Invariant** | something never changes | `total_minutes(sessions + [5]) >= total_minutes(sessions)` |
| **Round trip** | encode then decode returns the input | `parse(format(x)) == x` |
| **Metamorphic** | a change to input implies a known change to output | doubling the minutes never lowers the badge |

Most real property tests are oracles in disguise: you need a second, simpler statement of the
same truth. Writing it is the work. Once it exists, thousands of cases cost nothing.

---

# 15. AN ORACLE PROPERTY

```python
def reference(total_minutes: int) -> str:
    if total_minutes < 0:
        raise ValueError("total minutes must not be negative")
    if total_minutes >= 1500:
        return "gold"
    if total_minutes >= 500:
        return "silver"
    if total_minutes >= 100:
        return "bronze"
    return "none"
```

This is the same requirement expressed as a chain of `if`s instead of a loop over tiers. Two
independent statements of one rule can disagree — and disagreement is exactly what an oracle
test detects.

**The trap:** do not write the oracle by copying the production code. A copied oracle agrees
with every bug the production code has, which makes it a very expensive way to test nothing.
Write it from the requirement, in a different shape.

**The second trap:** an oracle is only as good as your reading of the spec. If both
implementations share a misunderstanding, the property passes and the product is still wrong.
Oracles catch *inconsistency*, not *ignorance*.

---

# 16. INVARIANTS

```python
def monotonic_probe(seed: int = SEED + 1, samples: int = SAMPLES) -> Probe:
    def probe(implementation: Implementation) -> None:
        generator = random.Random(seed)
        for _ in range(samples):
            low = generator.randint(1, 2999)
            high = low + generator.randint(0, 400)
            low_rank = BADGE_ORDER.index(implementation(low))
            high_rank = BADGE_ORDER.index(implementation(high))
            assert low_rank <= high_rank, ...
```

"Studying more never lowers your badge" is true of every correct implementation and needs no
oracle at all. Invariants are cheaper than oracles because they need no second specification —
but they are also weaker: a function that always returns `"gold"` satisfies monotonicity
perfectly.

Use invariants for the parts of the behaviour that are obvious and directional (monotonic,
idempotent, commutative, additive), and oracles for the parts that are arbitrary (exact labels,
exact error messages).

---

# 17. GENERATORS ARE A DESIGN DECISION

The lab's generator is one line:

```python
minutes = generator.randint(1, 3000)
```

That line encodes a belief: *"a number of minutes is a positive integer up to 3000."* From that
belief follow both of the property suite's blind spots, and the lab measures them:

```text
  mutant    caught   runs   detection
  M2             0     40       0%  no negative guard
  M4             0     40       0%  zero counts as invalid
```

- Negatives are impossible inputs, so a missing guard is never exercised.
- Zero is not a *positive* number, so the legal lower edge is never exercised.

Neither is bad luck. The generator cannot produce what it was never asked to produce, and every
property suite has a shape that determines what it can find. Writing the generator *is* writing
the test.

Practical consequence: generate near the edges on purpose.

```python
minutes = generator.choice([
    generator.randint(0, 60),        # the crowded low end
    generator.randint(1400, 1600),   # around the biggest threshold
    generator.randint(0, 10000),     # the tail
])
```

---

# 18. WHAT RANDOMNESS CANNOT SEE

A defect at exactly one value is a single point in a domain of thousands. Random sampling hits
it with probability `samples / domain_size` — which sounds small until you notice the arithmetic
in reverse:

> Three exact thresholds, 2000 samples over a 3000-wide domain → roughly a 1-in-7 chance of
> missing all three.

The lab measures this the only honest way: it runs the same property suite under forty
different seeds and counts.

```text
  M1            35     40      88%  needs > instead of >=
```

Eighty-eight percent detection. One run in eight says "all good" while the defect is present.
Run it in CI forty times a week and the defect walks through on a Tuesday and nobody notices
which days were green.

That is worse than a test that always misses, because it produces **confidence without
coverage**. The lesson is not "don't use properties" — the property suite is the only suite that
found mutant M5. The lesson is: *properties search, boundaries enumerate*. Use properties to
find surprises in the interior, and boundaries to guarantee the edges.

---

# 19. SEEDED, THEREFORE REPRODUCIBLE

Every generator in the lab is built from a seed:

```python
generator = random.Random(seed)
```

A failing property test must be reproducible, or it is a rumour. Fixed seed gives you:

- the same counterexample on your machine and in CI,
- the same counterexample tomorrow,
- the ability to shrink it (next section).

The cost is that a fixed seed explores exactly one path through the space forever. The usual
compromise, once `hypothesis` is available (Week 4 tooling), is a random seed per run **plus the
seed printed in the failure message**, so failures are reproducible after the fact:

```python
# pytest + hypothesis, the shape you will meet later
@given(minutes=st.integers(min_value=0, max_value=5000))
def test_badge_matches_reference(minutes):
    assert badge_for(minutes) == reference(minutes)
# Falsifying example: minutes=1200   (hypothesis shrinks automatically)
```

---

# 20. SHRINKING A COUNTEREXAMPLE

A generated counterexample is usually ugly: `badge_for(1242)` fails, and 1242 tells you little.

Shrinking searches for a **smaller** input that still fails:

```python
def shrink(fails: Callable[[int], bool], value: int) -> int:
    step = value // 2
    while step >= 1:
        candidate = value - step
        if candidate >= 0 and fails(candidate):
            value = candidate
        else:
            step //= 2
    return value
```

Real output from the lab against mutant M5 (the 1200–1299 mislabelling):

```text
  a random sample failed at 1242
  shrunk to 1200
  badge_for(1200) should be 'silver', the mutant says 'bronze'
```

`1242` is a number. `1200` is a **boundary you can reason about**: the failure band starts
exactly there, which tells you the mutant has a `1200 <= n <= 1299` clause. Shrinking converts a
symptom into a diagnosis, and the shrunk value becomes the regression test.

Halving is not the only strategy — delta debugging, removing list elements, and simplifying
strings all work the same way — but the principle is constant: **prefer the smallest input that
still fails.**

---

# 21. MUTATION TESTING: MEASURING THE TESTS

Coverage tells you which lines ran. Mutation testing tells you which lines are **guarded**: it
breaks the code on purpose, one small edit at a time, and checks whether any test notices.

The lab plants five defects by hand — the cheap, readable version of the idea:

| Id | Defect | Shape of the blind spot |
|---|---|---|
| M1 | `>` instead of `>=` | three exact points |
| M2 | negative guard removed | outside the valid domain |
| M3 | silver ends at 1399 | a 100-wide interior band |
| M4 | zero treated as invalid | the lower edge of the domain |
| M5 | 1200–1299 mislabelled | an interior band far from any threshold |

A suite **kills** a mutant if it fails on it. If every test still passes, the mutant **survives**,
and the surviving mutant is a precise statement of what your suite does not check.

In real projects this is done by a tool — `mutmut`, `cosmic-ray`, `stryker` — which is why the
concept matters more than the implementation: a mutation score is the closest thing to a
measurement of test *quality* that exists.

---

# 22. READING THE MATRIX

```text
DETERMINISTIC SUITES   (· escaped   X killed)

  suite       cases   M1   M2   M3   M4   M5
  examples        6   ·   X   ·   X   ·   ·
  boundary       11   X   X   X   X   ·
  table          12   X   X   X   X   ·
```

Read it one column at a time:

- **M1** (`>` for `>=`) survives the example suite and dies at the boundary suite. Exact edges are
  the only place the two implementations differ.
- **M2** (no negative guard) dies everywhere, because every suite happens to include a negative
  and assert that it raises.
- **M3** and **M4** die at the boundary suite for different reasons: M3 is the edge of silver's
  real range (1399 → 1400), M4 is the edge of the domain (0). Both are boundaries, just not the
  ones the spec printed in bold.
- **M5** survives every deterministic suite. It is invisible to examples (no case in 1200–1299),
  to boundaries (no threshold nearby), and to the table (same cases as boundaries). Only the
  property suite finds it.

That last row is the argument for properties, and the M1 row is the argument against relying on
them alone. Together they are complete; separately, neither is.

---

# 23. COMBINING TECHNIQUES

```text
COST AND DETECTION

  suite       cases  killed  of
  examples        6       2   5
  boundary       11       4   5
  table          12       4   5
  property       80       3   5
```

The cheapest complete pair in this lab is **boundary + property**: 11 deterministic cases plus
two properties, covering all five mutants. Adding the example suite and the table adds zero
detection — they are the same knowledge in a friendlier container.

The general recipe:

1. Partition the input space. Name the classes; resolve the ambiguous ones in the spec.
2. Write boundaries: three points per comparison, plus the two edges of the domain.
3. Keep them in a table so the next case costs a line.
4. Add two or three properties: one oracle, one or two invariants.
5. Plant one defect per technique and check the suite kills it. If it does not, the technique is
   decorative.

---

# 24. THE COST OF A CASE

A test is not free. It costs:

- **runtime** — every case runs on every push, forever;
- **maintenance** — a case breaks when behaviour legitimately changes;
- **reading** — a reviewer must understand why the case exists;
- **false security** — a weak case occupies a slot a strong case could hold.

Which is why the aim is not more cases but **cheaper coverage of the space**: boundaries for the
edges, properties for the interior, tables to keep the list auditable, and named regression tests
for the bugs that actually happened.

The metric that matters is not "how many tests" but "what would still be wrong if they all
passed". Mutation testing answers exactly that question, which is why it is worth doing by hand
once, even if you never install the tool.

---

# 25. TEST DESIGN IN CODE REVIEW

When you review a pull request that adds a comparison, ask four questions:

1. **Which three values test this comparison?** If the diff has none, request them by name —
   `99`, `100`, `101`.
2. **What is the smallest legal input, and is it covered?** Zero, empty string, empty list, one
   element.
3. **What is the first illegal input, and is the rejection asserted?** Not "raises something":
   the right exception with the right message.
4. **If I changed one operator in the diff, would a test fail?** If not, the tests describe the
   code, not the requirement.

That fourth question is a two-second mutation test you can run in your head, and it catches more
missing tests than any coverage report.

---

# 26. THE LAB YOU RAN

`lesson_14.py` takes one small feature — `badge_for`, total minutes to badge — and runs four
test-design techniques against five planted defects. Standard library only, no pytest.

```text
THE IMPLEMENTATION UNDER TEST

  PASS  examples    6 cases
  PASS  boundary   11 cases
  PASS  table      12 cases
  PASS  property    2 cases

PROPERTY SUITE RELIABILITY   (40 seeds, 2000 samples each)

  mutant    caught   runs   detection
  M1            35     40      88%  needs > instead of >=
  M2             0     40       0%  no negative guard
  M3            40     40     100%  silver ends at 1399
  M4             0     40       0%  zero counts as invalid
  M5            40     40     100%  1200-1299 mislabelled

SHRINKING THE COUNTEREXAMPLE

  a random sample failed at 1242
  shrunk to 1200
  badge_for(1200) should be 'silver', the mutant says 'bronze'

12/12 design checks passed
```

What each suite proved:

| Suite | Cases | Killed | What it taught |
|---|---|---|---|
| examples | 6 | 2 | one value per class is blind to every edge |
| boundary | 11 | 4 | three points per threshold is the reliable minimum |
| table | 12 | 4 | identical detection, one line per new case |
| property | 2 × 40 seeds | 3 of 5, sometimes | finds the interior band no example reached |

**The prediction I got wrong.** My first version of the lab asserted that the property suite
would escape *all* the edge mutants, on the theory that three exact values in a 3000-wide domain
are unfindable by chance. The measurement said **88%** for M1, not 0%. That is the more useful
result: random search is not blind to edges, it is *unreliable* at them — which is worse, because
a suite that fails one run in eight looks like a good suite. The reliability table in the lab
exists because my reasoning was wrong, and the correction is now the teaching point in §18.

**The other correction** was mechanical, and worth recording: the first draft counted
`sum(1 for _, ok in checks)` — no `if ok` — so it printed `10/10 design checks passed` next to a
line that said `FAIL`. A test harness that reports success regardless of the result is the most
expensive bug in a testing lesson, and it was caught only because the two outputs disagreed on
screen.

---

# 27. ANTI-PATTERNS

| Anti-pattern | Cost | Fix |
|---|---|---|
| One test per input value | slow, still blind at edges | partition into classes |
| Round numbers only (`100`, `500`, `1000`) | misses off-by-one by construction | threshold ± 1 |
| Testing `-5` but not `0` | legal lower edge unguarded | test both edges of the domain |
| `assertRaises(Exception)` | passes for the wrong reason | assert the exact exception |
| A generated table only | test and code drift together | independent oracle |
| Random without a seed | unreproducible failures | seed, print the seed |
| Random without edge cases | structural blind spots | anchor the edges explicitly |
| Coverage as the goal | `assert True` tests | plant a defect, check it dies |
| A hundred near-duplicate cases | maintenance cost, no extra detection | table + properties |
| Deleting the failing case | the bug is still there | shrink, then keep the smallest case |

---

# 28. CHEAT SHEET

```python
# partition: one example per behaviour
value_case(120, "bronze")

# boundary: three points per comparison
for threshold in (100, 500, 1500):
    value_case(threshold - 1, previous)
    value_case(threshold, name)
    value_case(threshold + 1, name)

# domain edges: smallest legal, first illegal
raises_case(-1)
value_case(0, "none")

# table: cases as data
for minutes, expected in threshold_table():
    ...

# property: oracle + invariant, seeded
minutes = random.Random(seed).randint(1, 3000)
assert badge_for(minutes) == reference(minutes)
```

```text
choose by shape, not by count
every comparison → three values
every domain → two edges
table = same knowledge, cheaper to extend
properties find interiors; boundaries guarantee edges
shrink a failure before you keep it
plant a defect, watch it die — that is the only proof
```

```bash
python lesson_14.py          # four techniques, five mutants, one matrix
ruff check                   # gates from Day 12 still apply
```

---

# 29. EXERCISES

1. **Partition a stranger's function.** Take a validator from your capstone (minutes, email,
   note length) and write its class table before writing any test. Note every ambiguity the
   table forces you to resolve.
2. **Three points.** Find every comparison in one file and write the three values for each.
   Count how many your current suite misses.
3. **Table conversion.** Convert five existing tests into one table. Note what became clearer
   and what became harder to read.
4. **Break the generator.** Add `0` to the property generator's range and watch M4 die. Then
   explain in one sentence why a random generator needed help to find the edge of its own domain.
5. **Plant your own mutant.** Change one operator in your code, run your suite, confirm it
   survives, then add the single case that kills it. Revert the mutation.
6. **Shrink by hand.** Take the `1242 → 1200` example and shrink `badge_for(3000)` for the same
   mutant. Confirm you land on a boundary, not a round number.

---

# 30. ASSESSMENT

1. How many equivalence classes does `badge_for` have, and where do two of them meet?
2. Why does the example suite survive M1, in one sentence?
3. Why are `t`, `t - 1` and `t + 1` all needed rather than just `t`?
4. Which mutant does only the property suite catch, and what does that say about the shape of the
   defect?
5. The property suite detects M1 in 35 of 40 seeds. Why is that worse than detecting it in 0 of
   40?
6. What must you never do when writing an oracle?
7. What does shrinking turn a counterexample into?
8. A suite kills four of five mutants and covers 100% of lines. What have you learned?
9. Give two cases where a table-driven test is the wrong container.
10. Name the four questions to ask when reviewing a diff that adds a comparison.

---

# 31. WHAT COMES NEXT

Day 15 — **Test doubles: fakes, mocks, dependency injection, monkeypatch.**
Today assumed the collaborators were either real or absent. Tomorrow puts something in their
place on purpose: what a double is allowed to claim, why a fake beats a mock, and how to inject
one without making the production code know that tests exist.

---

# 32. REVISION NOTES + CHECKLIST

## The Rules in Ten Lines

```text
partition first: one test per behaviour, not per input
every comparison is three test values
every domain has two edges: smallest legal, first illegal
tables hold the same knowledge, cheaper to extend
properties search the interior; boundaries enumerate the edges
an oracle must be written independently, in a different shape
a generator's range is a claim about the domain
an unseeded test is a rumour; a seeded one is reproducible
shrink before you keep a counterexample
plant a defect and watch it die — that is the only proof
```

## The Two Questions Before Adding a Case

1. Which class or edge does this case cover that nothing else covers?
2. If I broke one operator in the function, would this case notice?

## Checklist

- [ ] I have written the class table before the first test.
- [ ] Every comparison in the diff has three values around it.
- [ ] The smallest legal input has its own test.
- [ ] The first illegal input raises the exact exception.
- [ ] My table-driven suite is generated from named constants.
- [ ] I have at least one oracle property and one invariant.
- [ ] My generator's range is a deliberate claim, and I said what it cannot see.
- [ ] Every random test is seeded, and the seed is printed on failure.
- [ ] I shrunk the last counterexample I found.
- [ ] I planted a defect this week and confirmed a test died.
- [ ] `python lesson_14.py` exits 0 on my machine.
- [ ] `ruff check` and every earlier lesson script still pass.

---

<div align="center">

# FIVE DEFECTS. FOUR TECHNIQUES. ONE MATRIX.

### Day 14 — Test Design

*A test suite is an argument.
Mutation testing is how you check the argument holds.*

</div>
