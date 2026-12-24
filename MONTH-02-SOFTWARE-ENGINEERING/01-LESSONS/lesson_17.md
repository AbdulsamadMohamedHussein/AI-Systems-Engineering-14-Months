<div align="center">

<img src="https://img.shields.io/badge/MONTH_02-SOFTWARE_ENGINEERING-2563EB?style=for-the-badge" />

# DAY 17 — COVERAGE THAT MEANS SOMETHING

### LINES · BRANCHES · ARCS · WHAT THE NUMBER HIDES

<img src="https://img.shields.io/badge/PYTHON-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white" />
<img src="https://img.shields.io/badge/WEEK-03_TESTING-06B6D4?style=for-the-badge" />
<img src="https://img.shields.io/badge/MONTH-02-DAY_17-16A34A?style=for-the-badge" />

<br>

**THREE SUITES · 100% COVERAGE EACH · 0, 2 AND 4 MUTANTS KILLED**

*Coverage tells you where you have not looked.
It cannot tell you whether you saw anything.*

</div>

---

# TABLE OF CONTENTS

1. Learning Objectives
2. What Coverage Actually Measures
3. How the Lab Measures It
4. Line Coverage
5. Branch Coverage
6. Thinking in Arcs
7. Exhibit 1: Three Suites, Identical Coverage
8. Coverage Theatre
9. Assertions Are the Unit of Value
10. 100% Lines, 50% Branches
11. Reading the Missing Arc
12. Coverage as a TODO List
13. What Coverage Cannot See
14. Branch Coverage Is Not Enough Either
15. Mutation Score: The Next Measurement
16. Coverage Versus Mutation: When to Use Which
17. Coverage Gates, Good and Bad
18. A Gate That Actually Works
19. Where the 80% Number Comes From
20. Property Tests in a Coverage Report
21. Integration Tests and Coverage
22. What to Do With an Uncovered Line
23. Defensive Code and Unreachable Lines
24. Coverage in CI
25. Reading a Real Report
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

- Explain precisely what line and branch coverage count, and what they ignore.
- Show, with a measured example, that 100% coverage says nothing about defect detection.
- Read a missing arc as a description of a missing test, and write that test.
- List the four things coverage can never see.
- Choose between a coverage gate and a mutation score, and configure the useful one.
- Use coverage.py on a real project without worshipping the percentage.

---

# 2. WHAT COVERAGE ACTUALLY MEASURES

Coverage is a statement about **execution**: which parts of the code ran while the tests ran.

It is not a statement about:

- whether any test asserted anything;
- whether the assertions were correct;
- whether the inputs were the interesting ones;
- whether the code was correct in the first place.

The shortest honest definition: **coverage measures where your tests have been, not what they
found.** A tourist can visit every street in a city and notice nothing. So can a test suite.

That does not make coverage useless. A place you have never been is a place you definitely have
not inspected, and that is genuinely valuable information — as long as you read the map instead
of framing it.

---

# 3. HOW THE LAB MEASURES IT

`coverage.py` is the tool you will use at work, but the measurement is simple enough to build,
and building it once removes the mystery:

```python
class Recorder:
    def trace(self, frame, event, arg):
        code = frame.f_code
        if code.co_name not in self.names:
            return None
        if event == "call":
            self.previous[code] = None
        elif event == "line":
            previous = self.previous.get(code)
            if previous is not None:
                self.arcs.add((previous, frame.f_lineno))
            self.previous[code] = frame.f_lineno
            self.lines.add(frame.f_lineno)
        return self.trace
```

Three stdlib pieces:

| Piece | What it gives us |
|---|---|
| `sys.settrace` | every line as it executes, and therefore every **arc** from one line to the next |
| `dis.findlinestarts` | the lines that contain executable bytecode — the denominator |
| `ast` | every `if` statement and where its two outcomes lead — the branch outcomes |

The denominator matters more than people realise: comments, blank lines and docstrings are not
executable, and counting them would make the percentage meaningless. `dis` answers that question
from the bytecode itself, which is why the lab's numbers are exact rather than estimated.

---

# 4. LINE COVERAGE

```text
line coverage = executed executable lines / all executable lines
```

For `badge_for` there are nine executable lines: four `if`s, the `raise`, three badge returns,
and the final `return "none"`. Execute all nine and you have 100%.

What that certifies: no line is completely untouched. What it does not certify: that any line
was executed with the input that makes it wrong.

The lab's theatre suite achieves 100% line coverage by calling the function ten times and
asserting nothing. So does the boundary suite, which catches four of five planted defects. The
metric is identical; the suites are not remotely equivalent.

---

# 5. BRANCH COVERAGE

Line coverage asks "did this line run?" Branch coverage asks "did this decision ever go the
other way?"

```python
if total_minutes >= 1500:     # a decision
    return "gold"             # outcome 1: yes
# outcome 2: no — fall through to the next if
```

Every `if` has two outcomes. Branch coverage counts each one separately, so a function with four
`if`s has **eight** branch outcomes, and a suite that only ever takes the same path through a
decision has covered half of that decision.

This is a genuinely better metric than line coverage, because the defects live in the outcomes
you did not take. But it is still a statement about execution, not about assertions — as the
next exhibit shows.

---

# 6. THINKING IN ARCS

The most useful mental model is not lines at all, but **arcs**: directed edges from one executed
line to the next.

```text
line 50: if minutes < 0:
             ├─ arc → line 51 (minutes = 0)      taken when negative
             └─ arc → line 52 (return minutes)   taken otherwise
```

An arc is a *path fragment*. Line coverage is "which nodes were visited"; branch coverage is
"which edges were walked". The arc model is what makes a coverage report actionable, because an
unwalked edge reads as a sentence:

> "The decision on line 50 was never made in the negative direction."

Which is another way of saying: **a valid, non-negative input was never passed in.** That is not
a percentage. That is a test you can now write.

---

# 7. EXHIBIT 1: THREE SUITES, IDENTICAL COVERAGE

Three suites run against the same `badge_for`, with coverage measured by the lab's own tracer:

```text
  suite       tests   lines  branches   killed
  theatre        10    100%      100%     0/5
  examples        6    100%      100%     2/5
  boundary       11    100%      100%     4/5

  coverage cannot rank these suites. mutation testing can.
```

Read the columns separately:

- **Lines and branches: identical.** All three suites execute every line and take every
  decision in both directions.
- **Mutants killed: 0, 2, 4.** The theatre suite detects nothing, ever. The example suite
  catches the two domain-edge mutants. The boundary suite catches those plus the off-by-one and
  the shifted silver band.

If coverage were a measure of test quality, these columns could not coexist. They coexist
because coverage measures execution, and all three suites execute the same code with different
intentions.

---

# 8. COVERAGE THEATRE

The theatre suite is ten of these:

```python
def theatre_case(minutes: int) -> Probe:
    """Calls the code, catches everything plausible, asserts nothing."""

    def probe(implementation: Implementation) -> None:
        with contextlib.suppress(ValueError):
            implementation(minutes)

    return f"{minutes} → (no assertion)", probe
```

It is deliberately extreme, but every element of it exists in real codebases:

- tests that call a function and only check it did not crash;
- `with pytest.raises(Exception)` around a call that should have succeeded;
- assertions written, then commented out when the behaviour changed;
- `assert response is not None` on an object that is always constructed;
- tests whose real purpose was to make the coverage gate go green.

The `contextlib.suppress(ValueError)` line deserves special attention: it means the suite passes
whether the guard exists or not. Mutant M2 removes the negative guard, M4 rejects zero — both
are invisible to a test that swallows the exception either way.

**The suite reaches 100% line and branch coverage and kills zero of five mutants.** Whenever a
coverage number looks impressive, this is the question to ask: what does it assert?

---

# 9. ASSERTIONS ARE THE UNIT OF VALUE

A test has two halves: **execution** and **verification**. Coverage only sees the first.

The value of a test lives almost entirely in the second half, and specifically in how
*independent* the verification is:

| Verification | What it can catch |
|---|---|
| none | nothing |
| `assert result is not None` | crashes only |
| `assert result == expected` with a hand-chosen expectation | wrong logic for that input |
| `assert result == reference(input)` with an independent oracle | wrong logic across the input space |
| `assert repo.all() == [...]` on stored state | effects that never happened |

This is why Days 13–16 kept repeating the same discipline in different clothing: assert
behaviour, assert the outbox, assert the persisted effect, assert the hazard. The assertion is
the test. Everything else is setup.

---

# 10. 100% LINES, 50% BRANCHES

The second exhibit is smaller and, in day-to-day work, more useful:

```python
def ensure_non_negative(minutes: int) -> int:
    if minutes < 0:
        minutes = 0
    return minutes
```

One test: `ensure_non_negative(-5) == 0`.

```text
  suite                  lines  branches   doubled-positive mutant
  negative only           100%       50%   survives
  plus one positive       100%      100%   killed
```

Every line ran: the `if`, the assignment, the `return`. But the decision was only ever taken in
the "yes, negative" direction. The fall-through arc — the one that handles every valid input —
was never walked.

The mutant makes the cost concrete:

```python
def ensure_non_negative_doubled(minutes: int) -> int:
    if minutes < 0:
        minutes = 0
    return minutes * 2
```

For `-5` it returns `0 * 2 == 0`, so the line-perfect suite passes. For every legitimate input
it is wrong. **100% line coverage, and the suite certifies a function that doubles your study
minutes.**

---

# 11. READING THE MISSING ARC

The lab prints the gap as data, not as a percentage:

```text
  missing arc: line 50 never continued to line 52
  reading it: a non-negative input was never passed in
```

This is the correct way to consume a coverage report:

1. Find an uncovered arc (or line).
2. Translate it into the input that would walk it: "a non-negative input", "an empty list",
   "a user with no sessions", "a request with malformed JSON".
3. Write that test — with an assertion about what *should* happen, which you now have to think
   about. Often this is where the requirement turns out to be undecided.
4. Re-measure: the arc is covered, and in this lab the surviving mutant dies.

Step 3 is the point. Coverage does not write the test, and it does not supply the expectation.
It tells you where to stop and think, which is exactly the help you needed.

---

# 12. COVERAGE AS A TODO LIST

The mindset shift, in one line:

> **A coverage report is a list of unexplored paths, not a score.**

Used that way, low coverage is useful and high coverage is boring. The report gets shorter as
you work through it, and every item you remove is a decision you made deliberately: tested,
accepted, or deleted.

Used the other way — as a score — the same report produces theatre: tests written to make the
number move, assertions added as an afterthought, and a team that genuinely believes 96% means
"almost safe".

---

# 13. WHAT COVERAGE CANNOT SEE

Four blind spots, all permanent:

1. **Missing assertions.** Exhibit 1's theatre suite. Execution without verification is
   indistinguishable from execution with it.
2. **Code that was never written.** The requirement you forgot has no lines, so it has no
   coverage gap. `ensure_non_negative` should perhaps also cap at 600 — nothing in any report
   will ever tell you that.
3. **Wrong expectations.** `assert badge_for(120) == "silver"` covers the line and certifies a
   misunderstanding. The oracle's correctness is outside the metric (Day 14, §15).
4. **Wiring between components.** A function fully covered by unit tests with fakes may still be
   called with the wrong arguments by its real caller, or never called at all. That is what Day
   16's integration tests are for.

A 100% report therefore means exactly this: *every line ran*. It is a fine starting point for a
conversation and a terrible ending for one.

---

# 14. BRANCH COVERAGE IS NOT ENOUGH EITHER

Return to exhibit 1's middle row: the example suite has **100% line and 100% branch coverage**
and kills only two of five mutants.

How can every outcome be taken while an off-by-one survives? Because `>` and `>=` produce the
same outcomes for every input except the exact threshold:

```text
if total >= 1500:   with 2000 → gold   (yes)
                    with 600  → ...    (no)
if total >  1500:   with 2000 → gold   (yes)
                    with 600  → ...    (no)
```

Both decisions, both directions, identical arcs — and the defect only appears at `1500` itself.
**Branch coverage measures that you went both ways, not that you went both ways at the
interesting inputs.** That is why Day 14's boundary values are a separate discipline rather than
a consequence of coverage.

---

# 15. MUTATION SCORE: THE NEXT MEASUREMENT

Day 14 planted defects by hand. That was not a gimmick; it is the only measurement in this
week that directly answers the question tests exist for:

```text
mutation score = mutants killed / mutants planted
```

| Metric | Measures | Blinded by |
|---|---|---|
| line coverage | which lines ran | no assertions, wrong expectations |
| branch coverage | which outcomes ran | uninteresting inputs, no assertions |
| **mutation score** | **whether defects are detected** | weak or unimaginative mutants |

Mutation testing has its own blind spot — it only plants the defects its operators know how to
write, and "equivalent mutants" (a mutation that changes nothing observable) inflate the
survivor count. But it is the only one of the three where a good score *requires* good
assertions.

---

# 16. COVERAGE VERSUS MUTATION: WHEN TO USE WHICH

They answer different questions and work well in sequence:

1. **Coverage for reachability.** "Which parts of the code has the suite never executed?" Cheap,
   fast, runs on every commit. Drives the TODO list.
2. **Mutation for detection.** "If this code were wrong, would anything notice?" Expensive,
   run nightly or before a release, focused on the modules where mistakes are costly.
3. **Review for meaning.** Neither tool can tell you that the expectation itself is wrong. That
   is still a human reading a diff (Day 14, §25).

A practical split: coverage on every push, a mutation run on the critical modules once a week,
and the mutation matrix by hand once per module when you first test it — the way Days 14 and 17
did, because doing it by hand once is what teaches you to read the tool's output later.

---

# 17. COVERAGE GATES, GOOD AND BAD

A coverage gate is a CI rule: fail the build below a threshold. Gates are not inherently wrong;
their failure mode is specific and predictable:

> **Any metric used as a target becomes a target, and stops measuring what you cared about.**

Bad gate: "the project must reach 85% line coverage". Predictable outcomes:

- tests written for the easiest lines, not the riskiest;
- `assert` statements that assert nothing, added to satisfy the gate;
- pressure to exclude files from the report rather than test them;
- the hardest 15% — error handling, concurrency, integration — left permanently uncovered.

Good gates exist, but they constrain *behaviour* rather than celebrate a number: see the next
section.

---

# 18. A GATE THAT ACTUALLY WORKS

Three gates that hold up in practice:

1. **The ratchet.** Coverage may never *decrease*. You do not have to reach a number; you may
   not go backwards. New code arrives with tests or the build fails, and the baseline improves
   whenever someone does good work.
2. **Changed-line coverage.** Require high coverage **of the diff**, not of the repository.
   Legacy code is not your problem today; the 40 lines you just wrote are. Tools: `diff-cover`,
   Codecov's patch status.
3. **Named uncovered lines.** A short allow-list of explicitly accepted gaps (see §23), reviewed
   like code. Everything else must be covered. The list is small, visible, and ages badly on
   purpose — it is a list of debts, not a percentage.

Notice that all three produce the same desirable behaviour: new code is tested, old code is
improved when touched, and nobody writes theatre to move a global number.

---

# 19. WHERE THE 80% NUMBER COMES FROM

Nowhere, scientifically. It is a compromise that sounded reasonable in a book, repeated until it
looked like research.

The honest statements about thresholds:

- The relationship between coverage and defect detection is **not linear**: the first tests you
  write catch the most, and the last few percent often cost the most and catch the least.
- The last 10% is usually error paths, defensive branches, and platform-specific code — which is
  *sometimes* where the worst bugs live, and sometimes genuinely unreachable.
- Different code deserves different scrutiny. A pricing rule and a logging helper should not
  share a target.

Use the number your team can defend in a review, per module, and prefer the ratchet to a
universal figure.

---

# 20. PROPERTY TESTS IN A COVERAGE REPORT

Property-based tests (Day 14) have an odd relationship with coverage: two properties can reach
100% line and branch coverage in milliseconds, because the generator visits everything the code
contains.

That sounds like a free lunch, and it is not:

- The generator only produces its own domain. The lab's `randint(1, 3000)` covered every line of
  `badge_for` while never testing zero or negatives — so *coverage was full and the edges were
  untested*, the exact combination this lesson warns about.
- Coverage says nothing about whether the property is meaningful. A monotonicity invariant and a
  full oracle produce the same green report with very different detection power.
- Shrunk counterexamples belong in the deterministic suite, and those are the cases whose
  coverage contribution actually means something.

The rule: **let properties explore, let boundaries enumerate, and read the coverage report for
what neither of them reached.**

---

# 21. INTEGRATION TESTS AND COVERAGE

Integration tests complicate the measurement itself:

- The server in Day 16 runs on **threads**, and `sys.settrace` only traces the thread that set
  it. Real tools handle this (coverage.py uses `concurrency = thread` or `multiprocessing`), a
  hand-rolled tracer must be told.
- Subprocesses need their own measurement: a CLI tested end-to-end executes in a different
  interpreter, and its lines are invisible until you enable subprocess coverage.
- Integration coverage is usually *higher per test* — one request touches handler, validation,
  repository and serialisation — which tempts teams to delete unit tests. That reverses the
  pyramid: you get the same green report with slower, vaguer failures.

Coverage is per-suite information. Merging unit and integration coverage into one impressive
number hides the shape you spent Day 13 building.

---

# 22. WHAT TO DO WITH AN UNCOVERED LINE

For each uncovered line or arc, there are exactly three honest options:

1. **Test it.** The default. Translate the arc into an input and an expectation (§11).
2. **Delete it.** Dead code is the most common occupant of coverage gaps: a branch nothing can
   reach, a fallback for a case the type system now forbids. Deleting it raises coverage *and*
   removes a liability.
3. **Accept it, in writing.** A platform-specific fallback, a crash handler, an emergency
   guard. Mark it (`# pragma: no cover`) with a comment explaining **why it is acceptable**, and
   let a reviewer challenge it.

The dishonest option is the fourth one: write a test that executes the line without deciding
what should happen there.

---

# 23. DEFENSIVE CODE AND UNREACHABLE LINES

Some lines are hard to cover for legitimate reasons:

```python
except sqlite3.OperationalError:   # only fires when the database is genuinely broken
```

Two wrong responses: deleting the defence to please the metric, or marking half the file
`no cover`. Two right ones:

- **Inject the failure.** A fake connection that raises `OperationalError` on demand makes the
  branch testable in three lines — this is Day 15's seam thinking applied to error paths.
- **Accept explicitly.** `# pragma: no cover  # emergency fallback; exercised only by a real
  disk failure` is a design statement a reviewer can evaluate. Without the comment it is a
  hiding place.

The test you write for a defensive branch is often disproportionately valuable: error handling
is the least exercised and least reviewed code in most systems, and it is exactly what runs on
the worst day of the year.

---

# 24. COVERAGE IN CI

A sensible CI setup, building on Day 6 and Day 12:

```yaml
- name: Tests with coverage
  run: |
    python -m pip install pytest pytest-cov
    pytest --cov=study_tracker --cov-branch --cov-report=term-missing --cov-report=xml
- name: Upload the report
  uses: actions/upload-artifact@v4
  with:
    name: coverage
    path: coverage.xml
```

Three practices that make it useful rather than decorative:

- **`--cov-branch` on by default.** Line-only coverage is the weaker measurement; there is no
  reason to choose it.
- **The report is an artifact, not a badge.** Read `term-missing` in the log when you touch a
  module; the uncovered line numbers are the content.
- **Fail on regressions, not on a global number.** Ratchet or diff coverage, as in §18.

---

# 25. READING A REAL REPORT

```bash
pip install coverage
coverage run --branch -m pytest
coverage report -m
coverage html            # then open htmlcov/index.html and read the red lines
```

```text
Name                     Stmts   Miss Branch BrPart  Cover   Missing
--------------------------------------------------------------------
study_tracker/service.py    62      4     18      2    91%   88, 91, 104->107, 121->123
```

Read `104->107` and `121->123` first: those are **partial branches**, the arcs never walked —
the same information the lab printed as a missing arc. Then read the plain missing lines. Only
then, if you must, look at the percentage.

`BrPart` (partial branches) is the column most people ignore and the one most likely to be
pointing at your next bug.

---

# 26. THE LAB YOU RAN

`lesson_17.py` builds a small coverage tool out of `sys.settrace`, `dis` and `ast`, then uses it
on two exhibits. Standard library only.

```text
EXHIBIT 1 — THREE SUITES, IDENTICAL COVERAGE

  suite       tests   lines  branches   killed
  theatre        10    100%      100%     0/5
  examples        6    100%      100%     2/5
  boundary       11    100%      100%     4/5

EXHIBIT 2 — THE MISSING ARC IS A TODO LIST

  suite                  lines  branches   doubled-positive mutant
  negative only           100%       50%   survives
  plus one positive       100%      100%   killed

  missing arc: line 50 never continued to line 52
  reading it: a non-negative input was never passed in

11/11 measurement checks passed
Coverage is a list of unexplored paths, not a score.
```

Both exhibits came out as designed on the first run; the only fix afterwards was a ruff
`SIM105` (`try/except/pass` → `contextlib.suppress`) in the theatre probe — which is fitting,
since the theatre probe is the one place in this lab where suppressing an exception is the
entire point.

Two implementation notes for when you read the code:

- The denominator comes from `dis.findlinestarts`, excluding the `def` line, so the percentages
  are computed from executable bytecode rather than from counting source lines.
- Branch outcomes come from walking the AST of each function and pairing every `if` line with
  its two targets. When the lab says 50% branch coverage, it means one specific arc out of two,
  and it prints which one.

---

# 27. ANTI-PATTERNS

| Anti-pattern | Cost | Fix |
|---|---|---|
| Coverage as a target | theatre tests, zero detection | ratchet or diff coverage |
| `assert` nothing, call everything | 100% execution, 0 mutants killed | assert behaviour |
| `pytest.raises(Exception)` everywhere | wrong exception passes too | exact exception, exact message |
| Celebrating 100% | blind to unwritten requirements | read the missing arcs |
| Excluding files to raise the number | the risky code disappears from view | test it, or accept it in writing |
| Line-only coverage | partial branches invisible | `--cov-branch` |
| Merging unit and integration coverage | pyramid shape disappears | report per suite |
| Deleting defensive code for coverage | the worst-day path is gone | inject the failure, or `no cover` with a reason |
| Ignoring `BrPart` | the cheapest signal in the report | read partial branches first |
| Property tests as a coverage shortcut | full report, untested edges | anchor boundaries explicitly |

---

# 28. CHEAT SHEET

```bash
coverage run --branch -m pytest       # measure lines and arcs
coverage report -m                    # missing lines and partial branches
coverage html                         # read the red, not the percentage
pytest --cov=src --cov-branch --cov-report=term-missing
```

```python
# what a partial branch means
if minutes < 0:
    minutes = 0
return minutes
# tested only with -5: 100% lines, 50% branches, and a positive-input bug survives
```

```text
coverage measures execution, not verification
100% lines + 100% branches can still kill 0 of 5 mutants
a missing arc reads as a sentence: "this input was never tried"
line, branch, mutation: reachability, outcomes, detection
ratchet or diff coverage beats a global threshold
the three honest options: test it, delete it, or accept it in writing
```

---

# 29. EXERCISES

1. **Build the theatre case.** Take a module you own and write calls without assertions until
   coverage reaches 100%. Note how many real defects that would catch, then delete the file.
2. **Read the arcs.** Run `coverage report -m` on your project and list every partial branch.
   Translate each one into the input that would walk it.
3. **Kill a survivor.** Plant one mutant in your best-covered module. If it survives, add the
   test that kills it — not a test that adds coverage.
4. **Turn on branches.** Re-run your suite with `--cov-branch` and compare the percentages.
   Write down the decisions that only ever went one way.
5. **Review a gate.** If your CI has a coverage threshold, write down what behaviour it produces.
   Replace it with a ratchet or diff coverage if you cannot defend it.
6. **Accept or delete.** Take three uncovered lines and classify each: test, delete, or accept
   with a written reason. Do all three within a week.

---

# 30. ASSESSMENT

1. What are the four things coverage cannot see?
2. How can three suites share 100% line and branch coverage while killing 0, 2 and 4 mutants?
3. What is an arc, and why is a missing arc more useful than a percentage?
4. How does the example suite reach 100% branch coverage while the `>` / `>=` mutant survives?
5. What does `104->107` mean in a coverage.py report, and why should you read it first?
6. Why is a global coverage threshold worse than a ratchet?
7. What are the three honest responses to an uncovered line?
8. Why can a property-based suite report full coverage while leaving the domain edges untested?
9. What does mutation score measure that neither coverage metric can?
10. Why should unit and integration coverage be reported separately?

---

# 31. WHAT COMES NEXT

Day 18 — **TDD and CI gates: red-green-refactor, and a flaky-test policy.**
You now have the levels, the cases, the doubles, the integration setup and the measurements.
Tomorrow puts them into a working rhythm: write the failing test first, make it pass, refactor
under green — and then make CI enforce the whole discipline, including what happens when a test
is flaky.

---

# 32. REVISION NOTES + CHECKLIST

## The Rules in Ten Lines

```text
coverage measures where tests have been, not what they found
execution and verification are different halves of a test
100% line and branch coverage can detect zero defects
a missing arc is a missing input, written in line numbers
branch coverage measures outcomes, not interesting inputs
mutation score is the metric that requires good assertions
coverage for reachability, mutation for detection, review for meaning
ratchet or diff coverage, never a global target
property tests explore; boundaries enumerate; coverage finds what neither reached
test it, delete it, or accept it in writing — there is no fourth option
```

## The Two Questions When a Coverage Number Looks Good

1. What does the suite assert, and how independent is that assertion?
2. Which arcs are still unwalked, and what input would walk them?

## Checklist

- [ ] I can explain line versus branch coverage in one sentence each.
- [ ] My coverage runs with `--cov-branch`.
- [ ] I read partial branches before the percentage.
- [ ] I have translated a missing arc into a test this week.
- [ ] My suite has no assertion-free tests.
- [ ] My coverage gate is a ratchet or diff-based, not a global target.
- [ ] Every `no cover` has a written reason a reviewer can challenge.
- [ ] Unit and integration coverage are reported separately.
- [ ] I have planted a mutant and checked whether it survived.
- [ ] `python lesson_17.py` exits 0 on my machine.
- [ ] `ruff check` and every earlier lesson script still pass.

---

<div align="center">

# COVERAGE IS A MAP, NOT A MEDAL.

### Day 17 — Coverage That Means Something

*Read the places you have not been.
That is where the next defect is.*

</div>
