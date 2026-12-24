<div align="center">

<img src="https://img.shields.io/badge/MONTH_02-SOFTWARE_ENGINEERING-2563EB?style=for-the-badge" />

# DAY 18 — TDD AND CI GATES

### RED · GREEN · REFACTOR · THEN LET THE GATE SAY NO

<img src="https://img.shields.io/badge/PYTHON-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white" />
<img src="https://img.shields.io/badge/WEEK-03_TESTING-06B6D4?style=for-the-badge" />
<img src="https://img.shields.io/badge/MONTH-02-DAY_18-16A34A?style=for-the-badge" />

<br>

**4 TESTS RED ON THE STUB · GREEN ON THE MINIMUM · STILL GREEN AFTER THE REFACTOR**

*A test you never saw fail is a test you have not read yet.
A gate that cannot say no is a decoration.*

</div>

---

# TABLE OF CONTENTS

1. Learning Objectives
2. What TDD Actually Is
3. The Three Stages, Measured
4. Red: The Step Everyone Skips
5. What a Good Red Looks Like
6. Green: The Simplest Thing That Passes
7. Refactor Under Green
8. Proving the Refactor With an Oracle
9. TDD Versus Test-After
10. When TDD Is a Poor Fit
11. The Size of a Cycle
12. Write the Test List First
13. Triangulation
14. Fake It Till You Make It, and Its Limits
15. Flaky Tests Are Bugs
16. Diagnosing by Order
17. The Other Flake Sources
18. The Quarantine Policy
19. Why Rerun-to-Green Is Forbidden
20. Deleting Tests
21. The Gate: One Decision
22. What Belongs in the Gate
23. The Ratchet and the Mutation Floor
24. Wiring It Into GitHub Actions
25. Week 3 Retrospective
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

- Run a real red-green-refactor cycle, including watching the red happen.
- Explain why a test that never failed is unverified, and how to make it fail on purpose.
- Prove a refactor with an oracle instead of with confidence.
- Diagnose a flaky test by ordering, time, randomness and resources — not by re-running it.
- Operate a quarantine policy with an owner, an expiry and a budget.
- Design a CI gate that blocks for named reasons, and keep the wrong things out of it.

---

# 2. WHAT TDD ACTUALLY IS

Test-driven development is a **design technique wearing a testing costume**. The loop:

```text
RED       write one failing test that says what "done" means
GREEN     write the smallest amount of code that passes it
REFACTOR  improve the design while the tests stay green
```

The tests are the visible output, but the work happens in your head: before writing code you
must decide what the function is *for*, what its inputs are, and what a caller can expect. That
is why TDD's first benefit is not coverage — it is that vague requirements become impossible to
start on.

TDD is not:

- writing all the tests first, then all the code;
- a religion about never debugging;
- a guarantee of good design (you can write terrible code very test-first);
- slower than test-after, once you count the debugging test-after skips.

---

# 3. THE THREE STAGES, MEASURED

The lab replays one complete cycle for a tiny feature — goal status from minutes:

```text
  stage                   failing   note
  v0 stub                  4/4   the red must be real
  v1 minimal               0/4   the simplest thing that passes
  v2 thresholds            0/4   same tests, same behaviour

  oracle: v1 and v2 agree on 29/29 sampled inputs
```

Four tests, written from the requirement:

| Test | Expectation |
|---|---|
| `120/100` | `"done"` — comfortably past the goal |
| `100/100` | `"done"` — the goal itself counts (a boundary, Day 14) |
| `50/100` | `"on track"` — exactly half counts too |
| `49/100` | `"behind"` — one minute below half |

Notice that the test list is really a partition table with edges, written before the code
existed. Days 14's case design and today's cycle are the same activity at different moments.

---

# 4. RED: THE STEP EVERYONE SKIPS

```text
  the red run, in full (this is the part people skip):
    120/100 → done: (120, 100) gave '', expected 'done'
    100/100 → done: (100, 100) gave '', expected 'done'
    50/100 → on track: (50, 100) gave '', expected 'on track'
    49/100 → behind: (49, 100) gave '', expected 'behind'
```

The red run is the **only evidence that the test is connected to anything**. A test that has
never failed could be:

- calling a different function than you think;
- skipped, or never collected by the runner;
- asserting on a value that is always equal to itself;
- passing for a reason unrelated to the behaviour you meant.

This is also the answer to "should I write tests after the code?" You can — but then you must
**manufacture the red**: comment out the implementation, revert the fix, or plant the Day 14
mutant, and watch the test fail. If it does not fail, it was never testing the thing.

The lab's stub returns `""`, so all four tests fail with honest messages: the value is wrong,
not an import error, not a typo in the test. That distinction is the next section.

---

# 5. WHAT A GOOD RED LOOKS LIKE

Not every failure is a useful red. Read the failure before writing any code:

| Failure | Meaning | Action |
|---|---|---|
| expected `'done'`, got `''` | the behaviour is missing | correct red — implement |
| `ImportError`, `NameError` | the scaffolding is broken | fix the test setup first |
| expected `'done'`, got `'on track'` | the code exists and is wrong | also a valid red, but note it is a different one |
| the test passes already | the behaviour exists, or the test is empty | you are not doing TDD; investigate |

"Fails for the right reason" is the whole criterion. A red caused by a broken fixture teaches
you nothing about the feature and usually gets "fixed" by deleting the assertion — which is how
theatre suites (Day 17) are born.

---

# 6. GREEN: THE SIMPLEST THING THAT PASSES

```python
def goal_status_v1(minutes: int, goal: int) -> str:
    if minutes >= goal:
        return "done"
    if minutes * 2 >= goal:
        return "on track"
    return "behind"
```

Four lines. No configuration object, no strategy pattern, no `GoalStatusFactory`. The discipline
of the green stage is to **resist designing for requirements that have no test yet**.

This is not an argument for stupid code. It is an argument for letting the design be *pulled*
out of real cases instead of pushed in from imagination. The test list is the evidence; four
lines is all the evidence currently supports.

The most common TDD failure at this stage is gold-plating: the developer adds a plugin system
"because we'll need it", and the suite cannot say no, because the suite only knows four cases.
YAGNI is a testable claim: if there is no failing test for it, it is not needed *yet*.

---

# 7. REFACTOR UNDER GREEN

```python
def goal_status_v2(minutes: int, goal: int) -> str:
    for threshold, status in ((goal, "done"), (goal / 2, "on track")):
        if minutes >= threshold:
            return status
    return "behind"
```

The if-chain became a table of thresholds, because the next status will be one line instead of
another branch. Same four tests, run immediately: still green.

The rules of this stage:

1. **Never refactor and add behaviour in the same step.** One hat at a time. If a test goes red
   while you are refactoring, you have learned something instantly and precisely.
2. **Small steps, run constantly.** The cost of a wrong step is proportional to how much you
   changed since the last green.
3. **The tests are the safety net, so do not edit them mid-refactor.** Editing code and tests
   together is how you lose the net. (The exception is a deliberate behaviour change — but that
   is a new RED, not a refactor.)

This is also where Day 15 pays its rent: a suite built on fakes and behaviour assertions lets
you take this step. A suite built on call expectations punishes you for it.

---

# 8. PROVING THE REFACTOR WITH AN ORACLE

Four tests is a thin net. The lab adds one more check, borrowed from Day 14:

```python
agreements = sum(
    1 for minutes in range(0, 201, 7)
    if goal_status_v1(minutes, 100) == goal_status_v2(minutes, 100)
)
# 29/29 sampled inputs agree
```

For the duration of the refactor, the **old implementation is the oracle**. If both versions
agree on a spread of inputs, the refactor preserved behaviour with much more confidence than
four hand-picked cases provide.

The pattern generalises: keep the old function around for one commit, compare on hundreds of
inputs (or on production traffic logs), then delete it. "Refactor with an oracle" is the
strongest version of refactor-under-green, and it costs five lines.

---

# 9. TDD VERSUS TEST-AFTER

The honest comparison, because both have a place:

| | TDD | Test-after |
|---|---|---|
| Requirement clarity | forced before coding | discovered while reading your own code |
| Design pressure | small units, injected dependencies, or the tests hurt | tends to test what the code happens to do |
| Red evidence | built in | must be manufactured deliberately |
| Coverage of edges | in the test list from the start | often only the paths you remember writing |
| Cost when exploring | high — you do not know the requirement yet | fine |
| Cost on well-understood logic | low, and usually faster overall | fine, if you verify the red |

The rule this course uses: **TDD for logic you can specify, test-after for code you had to
discover — and in both cases, watch a test fail before you trust it.**

---

# 10. WHEN TDD IS A POOR FIT

- **Spikes.** When the question is "can this library do X at all", the answer is a throwaway
  script, not a test suite. Spike, learn, delete, then TDD the real implementation.
- **Exploratory UI.** Layout and feel are judged by looking. Test the logic *under* the UI (the
  calendar's date maths, the form's validation), not the pixels.
- **Unknown requirements.** TDD cannot tell you what the product should do. It is ruthless about
  making you decide, but deciding is still your job.
- **One-off migrations and glue.** Where the value is in running once correctly, a checklist and
  a backup may be worth more than a suite.

Admitting these is what makes the rest credible. TDD everywhere is as lazy as TDD nowhere.

---

# 11. THE SIZE OF A CYCLE

A red-green-refactor cycle should be measured in **minutes**, and in **one behaviour**:

- one test (or one small group about the same behaviour);
- a few lines of implementation;
- an immediate run;
- commit when green, or at least be committable.

If a cycle takes an hour, the behaviour was too big. Split the requirement: instead of "streaks
work", take "yesterday plus today is two" — that is a test, and it is the one the lab used on
Day 15. Large cycles feel productive because a lot is happening, but they are exactly where the
red stops being informative and the debugging starts.

---

# 12. WRITE THE TEST LIST FIRST

Before the first red, spend two minutes listing the cases — using Day 14's partitions:

```text
goal status
  past the goal            → done
  exactly the goal         → done
  exactly half             → on track
  below half               → behind
  zero minutes             → behind      (added when the list made it obvious)
  goal of zero             → ???         (requirement gap: ask, don't guess)
```

Two things happen here. First, the easy cases stop crowding out the edges. Second, the list
exposes **requirement gaps while they are still free**: what should a goal of zero mean? The
time to ask is before the code, not in the bug report.

Then implement the list roughly in order of increasing knowledge, and let each item be one
cycle. You may not finish the list in one sitting; a written list survives the interruption,
and tomorrow's self will know exactly where to start.

---

# 13. TRIANGULATION

When the simplest implementation is `return "done"`, how do you force the real one?

**Triangulate**: add a second test that the fake cannot satisfy. One case allows a constant; two
incompatible cases require logic.

```text
test 1: 120/100 → done      (return "done" passes — correctly minimal, so far)
test 2: 49/100  → behind    (the constant now fails; write the comparison)
```

This is the legitimate reason the lab's stub is red on all four: each test was added with the
expectation that it would fail, and the implementation was generalised only when a new test
demanded it.

The failure mode to avoid is writing one test and then a fully general algorithm "because it
was obvious". Sometimes it is obvious — but then the second test is cheap insurance, and
occasionally it reveals that the obvious version was wrong at the edge.

---

# 14. FAKE IT TILL YOU MAKE IT, AND ITS LIMITS

Returning a constant is a valid green-stage move. So is hard-coding one branch. The point of
these fakes is to **keep the cycle small** while the design emerges.

The limits:

- a fake is a *debt*, and triangulation is how you pay it off;
- if you fake it and no further test ever arrives, the fake ships;
- faking works for values, not for structure — if you are faking whole subsystems, the cycle is
  too big (§11).

A habit that prevents shipping fakes: the refactor stage explicitly asks "what here is still
hard-coded for the tests?" — and the answer becomes the next test on the list.

---

# 15. FLAKY TESTS ARE BUGS

Day 13 stated the rule; today operationalises it. A flaky test is one whose result changes
without the code changing. It is never "just CI being CI": it is a defect in the test, in the
code, or in the environment — and it is corrosive in a specific way:

> One flaky test teaches a team to re-run instead of read. After that, every red build is
> ignored for twenty minutes, and the gate stops being a gate.

The budget for flaky tests is therefore zero, with a **quarantine** as the containment
mechanism (not the solution).

---

# 16. DIAGNOSING BY ORDER

The lab contains a real order-dependent pair:

```python
SHARED_STATE: list[str] = []

def test_a_writes_state() -> None:
    SHARED_STATE.clear()
    SHARED_STATE.append("a")
    assert SHARED_STATE == ["a"]

def test_b_expects_empty_state() -> None:
    assert SHARED_STATE == [], f"inherited {SHARED_STATE}"
```

```text
  B alone:      PASS
  A then B:     FAIL  (B inherited state from A)
  diagnosis: shared module state. re-running until green would hide this.
```

The diagnostic recipe, in order:

1. **Run the test alone.** Passes? The defect is interaction, not logic.
2. **Run it after its neighbours.** Fails? Shared state — a module global, a file, a row, an
   environment variable.
3. **Randomise the order** (`pytest -p no:randomly` to control it, `pytest-randomly` to induce
   it). Order-dependent tests surface in days instead of months.
4. **Fix the isolation**, not the assertion: fresh state per test, `tmp_path` per test, a fresh
   database per test (Day 16), or explicit cleanup in a fixture.

`SHARED_STATE.clear()` in the lab's runner is exactly that fix, made visible.

---

# 17. THE OTHER FLAKE SOURCES

| Source | Symptom | Fix |
|---|---|---|
| wall-clock time | fails at midnight, on Sundays, in CI's timezone | inject a clock (Day 15) |
| `sleep()` in tests | slow locally, fails on a loaded runner | poll for the condition with a deadline |
| randomness without a seed | fails one run in N | seed it, print the seed (Day 14) |
| dict/set iteration assumptions | fails on another Python build | compare as sets, or sort |
| shared files or databases | passes alone, fails in the suite | per-test temp resources |
| leaked threads or servers | the *next* test fails mysteriously | shutdown in `finally`, join (Day 16) |
| network calls | fails when the VPN drops | fake the adapter; integrate separately |
| floating point | fails on a different platform | compare with tolerance, or use exact types |

Note how many of these were already fixed once in this week's labs: seeded generators in Day
14, `FakeClock` in Day 15, ephemeral ports and joined threads in Day 16. Flakiness is mostly a
collection of small disciplines, not a mystery.

---

# 18. THE QUARANTINE POLICY

Sometimes a flake must be contained before it can be fixed — the fix needs a day, and the team
needs green builds now. Quarantine is the controlled version of "skip it":

```python
MAX_QUARANTINE_DAYS = 7
MAX_QUARANTINED = 2

@dataclass(frozen=True)
class Quarantine:
    test: str
    owner: str
    entered: date
```

Three fields that make it a debt instead of a hiding place:

1. **An owner** — a person, not a team. Someone who will be asked about it.
2. **An expiry** — the lab uses seven days. After that, CI names the test and blocks: *fix it or
   delete it*.
3. **A budget** — at most two quarantined tests. The third forces someone to clear one first.

The lab verifies all three rules: a fresh entry is allowed, an expired one is named with its
age, and a crowded quarantine is rejected.

```text
  PASS  a fresh quarantine is allowed
  PASS  an expired quarantine is named
  PASS  the budget is enforced
```

---

# 19. WHY RERUN-TO-GREEN IS FORBIDDEN

"Just re-run it" is the one response to a flaky test that is never acceptable, and it is worth
being precise about why:

- **It converts a real defect into a coin flip you have to win twice.** If the test fails 5% of
  the time, re-running makes CI green 95% of the time — and the underlying defect, which might
  be a *production* race condition, is now invisible.
- **It destroys the evidence.** The failing log is the only reproduction you had.
- **It scales with the suite.** Ten tests at 99% reliability each give a suite that is green
  90% of the time. Re-run culture begins at one test and ends with a gate nobody believes.

The allowed responses are: fix it now, quarantine it with an owner and an expiry, or delete it.
Automatic retries built into CI (`--reruns 3`) are the same policy wearing a tool's face — they
belong, if anywhere, on a separately reported "unstable" job that cannot block a merge.

---

# 20. DELETING TESTS

Deleting a test is a legitimate engineering act, and sometimes the best one:

- the behaviour no longer exists;
- the test duplicates a stronger one (Day 17's theatre cases deserve deletion);
- the cost of maintaining the test exceeds the value of what it could catch;
- it is flaky and unfixable within the quarantine expiry — a test nobody can trust is worse than
  no test, because it *simulates* safety.

What must survive deletion is the **requirement**: if the behaviour is still promised, either a
cheaper test at another level must cover it (Day 13), or the deletion is really a decision to
stop promising it — and that belongs in the commit message.

---

# 21. THE GATE: ONE DECISION

All of Week 3 collapses into one function:

```python
def gate(report: Report) -> list[str]:
    """Return the reasons to block. Empty means merge."""
```

```text
  ALLOW  a clean change              every check green
  BLOCK  a red unit test             1 unit test(s) failing
  BLOCK  a red integration test      2 integration test(s) failing
  BLOCK  weaker mutation detection   mutation detection dropped to 3/5
  BLOCK  coverage went backwards     coverage decreased by 0.4%; the ratchet only turns one way
  BLOCK  an expired quarantine       B: quarantined 9 days ago
  BLOCK  a new flaky test            1 new flaky test(s); quarantine with an owner or fix now
  ALLOW  coverage improved           every check green
```

Two design decisions matter more than the individual checks:

1. **The gate returns reasons, not a boolean.** "Build failed" starts a debugging session;
   "coverage decreased by 0.4%; the ratchet only turns one way" ends one. Every blocked merge
   should tell the author exactly which rule fired.
2. **The gate is tested like production code.** Eight scenarios, each asserting the verdict and
   the reason. A gate that has never been fed a bad input is an unverified test itself.

---

# 22. WHAT BELONGS IN THE GATE

Include checks that are **fast, deterministic and actionable**:

| Check | Why it belongs |
|---|---|
| unit tests | fast, precise, the first line |
| integration tests | the wiring, still under a second (Day 16 measured 718 ms) |
| lint and types (Day 12) | deterministic, cheap, no judgement calls |
| commit hygiene (Day 2) | free once written |
| coverage ratchet | only moves one way; cannot demand theatre |
| mutation floor on critical modules | the detection guarantee (Day 17) |
| quarantine policy | keeps flakes from becoming culture |

Leave out:

- **Slow e2e suites** — run them nightly, reported separately, or the feedback loop dies;
- **anything flaky** — quarantine instead of gating on it;
- **style preferences a human should discuss** — the gate blocks on rules, not on taste;
- **global coverage targets** — Day 17 explained the theatre they produce.

---

# 23. THE RATCHET AND THE MUTATION FLOOR

Two of the gate's checks deserve a second look, because they are the week's measurements turned
into policy:

**The ratchet** compares coverage to the previous main build. It only asks "did you go
backwards?" — so it cannot be satisfied by writing assertions-free tests for easy lines *unless
you also delete good tests*. It is the anti-theatre gate.

**The mutation floor** requires a minimum number of kills on the modules where mistakes are
expensive (the lab uses 4 of 5, deliberately not 5 of 5: some mutants are equivalent, and a
floor of 100% invites gaming). When it drops, the message says detection *weakened* — not that
a number is ugly. That is the difference between a gate and a scoreboard.

---

# 24. WIRING IT INTO GITHUB ACTIONS

The repository's `ci.yml` from Day 6, extended with this week's gates:

```yaml
- name: Unit and integration tests
  run: pytest -q --cov=study_tracker --cov-branch --cov-report=term-missing

- name: Coverage ratchet
  run: python tools/coverage_ratchet.py --baseline main

- name: Mutation floor on critical modules
  run: python tools/mutation_floor.py --modules study_tracker/service.py --minimum 4

- name: Quarantine policy
  run: python tools/quarantine_check.py --max-days 7 --max-tests 2
```

Practical notes:

- Keep the tools in `tools/` (or `scripts/`) and test them like the lesson labs test themselves.
- Cache the baseline coverage as an artifact from the main build, not as a hand-edited constant.
- Report flaky detection as a separate non-blocking job, and let the quarantine policy do the
  blocking — that keeps the signal clean without letting flakes run the project.

---

# 25. WEEK 3 RETROSPECTIVE

Six days, one system:

| Day | Question answered | Artefact |
|---|---|---|
| 13 | where does a test live? | four levels, a measured pyramid |
| 14 | which inputs? | partitions, boundaries, tables, properties, five mutants |
| 15 | what stands in for collaborators? | fakes, injection, and a refactor that mocks could not survive |
| 16 | how do the real parts get tested? | isolated databases, a real HTTP client, 718 ms |
| 17 | how do you measure the suite? | coverage as arcs, mutation as detection |
| 18 | how does it become a habit? | red-green-refactor and a gate with named reasons |

The through-line: **a test is a claim about behaviour, verified by watching it fail.** Every
day's measurement — the pyramid, the mutation matrix, the refactor table, the coverage arcs —
was a way of checking that the claim held. The gate is just that discipline, automated and
applied to other people's Mondays.

---

# 26. THE LAB YOU RAN

`lesson_18.py` replays a TDD cycle, demonstrates order-dependent flakiness, enforces a
quarantine policy, and evaluates eight gate scenarios. Standard library only.

```text
RED → GREEN → REFACTOR

  stage                   failing   note
  v0 stub                  4/4   the red must be real
  v1 minimal               0/4   the simplest thing that passes
  v2 thresholds            0/4   same tests, same behaviour

  oracle: v1 and v2 agree on 29/29 sampled inputs

FLAKY BY ORDER, NOT BY LUCK

  B alone:      PASS
  A then B:     FAIL  (B inherited state from A)

QUARANTINE POLICY
  PASS  a fresh quarantine is allowed
  PASS  an expired quarantine is named
  PASS  the budget is enforced

THE GATE
  ALLOW  a clean change
  BLOCK  a red unit test / a red integration test / weaker mutation detection
  BLOCK  coverage went backwards / an expired quarantine / a new flaky test
  ALLOW  coverage improved

8/8 design checks passed
```

The whole lab passed on the first run. The part worth studying is not the pass rate but the
structure: the red stage prints its failures **in full**, because a red you cannot read is a red
you cannot learn from, and the gate's scenarios each assert the *reason* as well as the verdict.

---

# 27. ANTI-PATTERNS

| Anti-pattern | Cost | Fix |
|---|---|---|
| Writing code, then tests, and never seeing red | unverified tests | revert the code, watch them fail |
| Tests that fail on imports, not behaviour | red teaches nothing | fix the scaffolding first |
| Gold-plating in the green stage | design without evidence | simplest thing; triangulate |
| Refactoring and adding features together | red tells you nothing | one hat at a time |
| Editing tests mid-refactor | the safety net moves with the code | new RED for behaviour changes |
| Hour-long cycles | big-bang debugging returns | one behaviour per cycle |
| Re-running until green | defects become invisible; the gate dies | fix, quarantine, or delete |
| Quarantine without an owner or expiry | a graveyard of skipped tests | owner + 7 days + budget |
| Gating on a flaky e2e suite | everyone learns to ignore CI | nightly, non-blocking; quarantine |
| A gate that only says "failed" | every block starts a debugging session | return named reasons |
| An untested gate | the guard is itself unverified | scenario table, like the lab's |

---

# 28. CHEAT SHEET

```text
RED     one behaviour, failing for the right reason
GREEN   the simplest code that passes; fakes allowed, triangulation required
REFACTOR one hat, small steps, same tests, oracle if you can
```

```python
# manufacture the red for test-after code
#   revert the fix, or plant a mutant, and watch the test fail

# quarantine = owner + expiry + budget
Quarantine(test="test_b", owner="sam", entered=date(2026, 12, 23))
# after 7 days the gate names it; the third entry is refused

# the gate returns reasons, never just False
def gate(report) -> list[str]: ...
```

```bash
pytest -q                    # inner loop, on every save
pytest --cov-branch -q       # before push
python lesson_18.py          # the replay, the flake, the policy, the gate
```

---

# 29. EXERCISES

1. **Replay a cycle.** Take one small function you need and run red-green-refactor on it,
   writing down the failure message at each red. Keep the log.
2. **Manufacture a red.** Pick three tests you wrote after the code and make each fail by
   reverting the implementation. If one does not fail, fix or delete it.
3. **Refactor with an oracle.** Improve one function while comparing old and new on a hundred
   inputs. Delete the old version only after they agree.
4. **Hunt an order dependency.** Randomise your test order for a week. For every failure,
   classify the shared state and fix the isolation.
5. **Write the quarantine file.** Adopt owner + expiry + budget in your project, and add the
   policy check to CI. Move your current skipped tests into it or delete them.
6. **Write your gate.** Implement `gate()` for your project with named reasons, and at least six
   scenarios proving it blocks and allows correctly.

---

# 30. ASSESSMENT

1. Why is a test that never failed unverified?
2. What distinguishes a useful red from a broken one?
3. Why must behaviour changes and refactors not share a step?
4. What does an oracle add to a refactor that four passing tests do not?
5. How does triangulation force real logic out of a hard-coded green?
6. A test passes alone and fails after its neighbour. Name the cause and the fix.
7. Why is re-running until green worse than quarantining?
8. What three fields turn a skipped test into a managed debt?
9. Why should a gate return reasons instead of a boolean, and why must it be tested?
10. Which checks belong in a merge gate, and which belong in a nightly job?

---

# 31. WHAT COMES NEXT

Week 4 — **Documentation, Linux and tooling.**

Day 19 — **READMEs that work (Diátaxis).** The tests can now prove the code works; the next
problem is that nobody else can start it. Tutorials, how-to guides, reference and explanation:
four kinds of documentation, and a quickstart that is tested like code.

---

# 32. REVISION NOTES + CHECKLIST

## The Rules in Ten Lines

```text
red first, and red for the right reason
green means the simplest code, not the cleverest
one hat: never refactor and add behaviour together
an oracle beats confidence when refactoring
small cycles: one behaviour, a few minutes
a flaky test is a defect, not bad luck
diagnose by order, time, seed and resources — never by re-running
quarantine = owner + expiry + budget, or delete
the gate returns named reasons and is itself tested
gate on fast, deterministic, actionable checks only
```

## The Two Questions Before Merging

1. Did I watch the new tests fail, for the right reason?
2. If the gate blocked this, would the message tell me exactly what to do?

## Checklist

- [ ] Every new test was seen failing, or the red was manufactured.
- [ ] My green-stage code is the simplest that passes.
- [ ] My refactors ran under green, with an oracle where possible.
- [ ] No test was edited and refactored in the same step.
- [ ] No `sleep()` or unseeded randomness in my tests.
- [ ] Test order is randomised in CI, and order dependencies are fixed at the source.
- [ ] Quarantined tests have an owner, an expiry and a budget.
- [ ] No automatic retry-to-green in my pipeline.
- [ ] The gate returns named reasons and has scenario tests.
- [ ] `python lesson_18.py` exits 0 on my machine.
- [ ] `ruff check` and every earlier lesson script still pass.

---

<div align="center">

# WRITE THE RED TEST. EARN THE GREEN. KEEP IT GREEN.

### Day 18 — TDD and CI Gates

*Week 3 taught you to test.
The gate is how you make it someone else's default too.*

</div>
