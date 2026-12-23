<div align="center">

<img src="https://img.shields.io/badge/MONTH_02-SOFTWARE_ENGINEERING-2563EB?style=for-the-badge" />

# DAY 07 — CLEAN CODE

### NAMING · FUNCTIONS · THE SMALL THINGS REVIEWERS STOP MENTIONING

<img src="https://img.shields.io/badge/PYTHON-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white" />
<img src="https://img.shields.io/badge/WEEK-02_CLEAN_CODE-2563EB?style=for-the-badge" />
<img src="https://img.shields.io/badge/MONTH-02-DAY_07-16A34A?style=for-the-badge" />

<br>

**READABLE · SMALL · HONEST**

*Clean code is not code that looks nice.
It is code whose next change costs less than it should.*

</div>

---

# TABLE OF CONTENTS

1. Learning Objectives
2. What Clean Code Buys
3. What Reviewers Stop Mentioning
4. Naming
5. Naming Pitfalls
6. Functions Do One Thing
7. Function Length
8. Parameters
9. Nesting and Early Return
10. Comments
11. Dead Code
12. Magic Numbers
13. Duplication and the Rule of Three
14. Abstraction: AHA Before DRY
15. Error Handling
16. Side Effects and Immutability
17. Consistency and Formatters
18. The Tooling Chain
19. Measuring Complexity
20. Refactor With Tests
21. Working in Legacy Code
22. Python Conventions
23. Reviewing Style Without Friction
24. PR Scope and the Boy Scout Rule
25. The Scanner You Built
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

- Name things so a reader does not need to open the definition.
- Split a long function into steps that read like a sentence.
- Recognise and remove the eight smells your reviewer keeps repeating.
- Configure formatter and linter so style is never discussed in review again.
- Refactor behaviour-preserving code using tests as the safety net.
- Scan a module and get a prioritised list of what to fix first.

---

# 2. WHAT CLEAN CODE BUYS

Code is read far more often than it is written. Every hour spent reading your module is a
cost you impose on your team, and the interest compounds:

```text
understand a 20-line function    → minutes
understand a 200-line function   → half a day, every time it is touched
```

Three measurable effects of clean code:

1. **Change cost falls.** Small functions with honest names can be changed in isolation.
2. **Review time falls.** Style stops competing with logic for attention.
3. **Defect rate falls.** Shallow nesting and named constants remove whole classes of bug.

Clean code is not aesthetics. It is throughput.

---

# 3. WHAT REVIEWERS STOP MENTIONING

When the mechanical part is clean, review comments change character:

| Before | After |
|---|---|
| "what does `d` mean here?" | "does this handle the empty case?" |
| "this function is 180 lines" | "should this be its own module?" |
| "why 13.5?" | "is the tax rate still correct for 2026?" |
| "nit: formatting" | (nothing — the formatter handles it) |

That shift is the goal of Week 2: spend review attention on design and correctness, not on
hygiene. Every section below is one of those comments, pre-empted.

---

# 4. NAMING

A name has one job: to let the reader skip the definition.

```python
# before
def calc(d, r, t):
    ...

# after
def total_with_tax(rows, rate, tax_percent):
    ...
```

Four tests for a name:

| Test | Example that fails | Example that passes |
|---|---|---|
| **Intention** — what, not how | `process`, `handle`, `data` | `filter_expired_sessions` |
| **Pronounceable** | `usrRcrdLst` | `user_records` |
| **Searchable** | `x`, `n`, `i` outside a loop | `retry_count` |
| **Length by scope** | `r` as a module constant | `i` in a 3-line loop is fine |

Rules of thumb:

- Functions: verb phrases (`parse_invoice`, `is_expired`).
- Booleans: `is_`, `has_`, `can_`, `should_` — never `flag`.
- Collections: plural (`rows`, `pending_orders`).
- Units in the name when they matter: `timeout_seconds`, `size_bytes`.

---

# 5. NAMING PITFALLS

| Smell | Why it hurts | Fix |
|---|---|---|
| `data`, `info`, `stuff` | Describes nothing | name the contents |
| `tmp`, `temp` | Signals unfinished thinking | name the purpose |
| `manager`, `helper`, `util` | A module with no boundary | name the operation |
| `list1`, `list2` | Positional, not semantic | `unpaid`, `paid` |
| Hungarian notation (`strName`) | Type already in the annotation | drop the prefix |
| Misleading names (`get_*` that writes) | Worst kind: confidently wrong | rename or fix the behaviour |
| Abbreviations from your head (`ctx2`, `wr`) | Only you know them | spell it out |

A misleading name is worse than a short one: a short name invites you to look, a wrong name
stops you from looking.

---

# 6. FUNCTIONS DO ONE THING

One function, one reason to change. A reliable test: **describe it without "and"**.

```python
# two jobs
def handle_report(rows):
    cleaned = [row for row in rows if row.get("value")]
    write_csv(cleaned)
    send_email(cleaned)

# one job each
def clean_rows(rows):
    return [row for row in rows if row.get("value")]

def export_report(rows):
    write_csv(clean_rows(rows))
    send_email(rows)
```

Second test: **one level of abstraction per function**. A function that both parses a date
string and opens a socket is doing two different kinds of work.

Third test: if you need a comment to say what the next block does, extract that block and
delete the comment.

---

# 7. FUNCTION LENGTH

Aim for **under 20 lines**, tolerate 30, treat 50 as a defect.

Long functions are not the crime — they are the symptom. They usually contain:

- several steps that deserve names,
- nesting that early returns would remove,
- parameters that belong in an object,
- logic that is untested because it is unreachable in isolation.

Extract by step, not by line count:

```python
def build_monthly_report(rows):
    visible = filter_visible(rows)
    grouped = group_by_day(visible)
    totals = sum_by_day(grouped)
    return render_report(totals)
```

Four lines, four names, and each name is testable on its own.

---

# 8. PARAMETERS

| Count | Verdict |
|---|---|
| 0–2 | ideal |
| 3–4 | acceptable, consider a small object |
| 5+ | almost always two functions or a data class |

**Boolean parameters are a design smell**:

```python
def render(rows, compact=True)      # two functions in a trench coat
def render_compact(rows)
def render_full(rows)
```

If a boolean changes behaviour, the function is two functions. If it only tunes output,
an enum or a small options object reads better:

```python
def render(rows, mode=RenderMode.COMPACT)
```

Order matters too: inputs first, options last, no output parameters.

---

# 9. NESTING AND EARLY RETURN

Every level of nesting is a branch the reader must hold in their head.

```python
# before: four levels
def value_of(record):
    if record is not None:
        if "value" in record:
            if record["value"] is not None:
                return record["value"]
    return 0

# after: guards
def value_of(record):
    if not record or record.get("value") is None:
        return 0
    return record["value"]
```

Two habits:

- **Guard clauses first.** Reject the impossible cases, then write the happy path
  unindented.
- **Maximum three levels.** Beyond that, extract the inner block and give it a name.

Python gives you a third tool: comprehensions for simple loops (`[r for r in rows if r.ok]`)
and `for … else` sparingly (it is real, and often misunderstood — prefer a helper).

---

# 10. COMMENTS

A comment that restates the code is noise; a comment that explains *why* is documentation.

```python
# noise
i += 1      # increment i

# value
# The API returns 1-based pages, so subtract before slicing.
page = response["page"] - 1
```

Comments worth keeping:

- **Why**, when the code cannot say it (a workaround, a vendor quirk).
- **Surprising orders of operations** and their reason.
- **Links**: issue numbers, specs, upstream bug reports.
- **Warnings**: "must run before migrations", "not thread-safe".
- **TODO with an issue**: `# TODO(#142): drop this when the API ships v2`.

Everything else belongs in a name, a test, or a commit message (Day 02).

---

# 11. DEAD CODE

Delete it. Git remembers it (Day 04), so there is no reason to keep it in the file:

```python
# def old_total(rows): ...
# return legacy_path(rows)
if False:
    send_legacy_email()
```

Dead code costs: readers must decide whether it matters, linters cannot help, and coverage
drops. Removing it is a `refactor:` commit of its own.

---

# 12. MAGIC NUMBERS

```python
# before
if attempts > 3:
    sleep(1.5)
total = subtotal * 1.16

# after
MAX_ATTEMPTS = 3
BACKOFF_SECONDS = 1.5
VAT_RATE_2026 = 0.16
```

A number becomes a name when it needs justification, appears twice, or is a policy. `0`,
`1` and `2` are usually fine inline; `13.5` never is.

The name is the documentation: `VAT_RATE_2026` tells the reader the rate has a year, which
invites the question "is it still correct?".

---

# 13. DUPLICATION AND THE RULE OF THREE

The first time you write something, write it. The second time, notice it. The third time,
extract it.

Duplication that matters:

- the same **decision** in two places (`if status == "paid"` in three files),
- the same **formatting rule** (dates, currencies) in several views,
- the same **validation** on client and server.

Duplication that does not matter:

- two functions that happen to have the same shape today but change for different reasons.
  Coupling them is worse than the duplication.

The rule of three exists because extracting on the second sighting usually produces the
wrong abstraction.

---

# 14. ABSTRACTION: AHA BEFORE DRY

DRY = Don't Repeat Yourself. AHA = Avoid Hasty Abstractions.

A premature abstraction costs more than duplication:

```python
# one "generic" function serving four callers with flags
def handle(entity, mode, strict=False, dry_run=False, notify=True, legacy=False): ...
```

Symptoms: boolean parameters that only one caller uses, `if kind == ...` inside the shared
function, comments explaining which caller you are in.

Fix: inline it back, then extract the genuinely shared part — usually smaller than you
thought.

---

# 15. ERROR HANDLING

```python
# never
try:
    risky()
except:
    pass

# better
try:
    risky()
except (TimeoutError, ConnectionError) as error:
    logger.warning("retrying after %s", error)
    raise
```

Rules:

- Never a bare `except`. It hides `KeyboardInterrupt` and every bug you needed to see.
- Catch the narrowest type you can name.
- Do not swallow: log and re-raise, or convert to a domain error with context.
- Validate at boundaries (user input, external APIs), not in the middle of your logic.
- Exceptions for exceptional cases; return values for expected ones (not found, empty).

---

# 16. SIDE EFFECTS AND IMMUTABILITY

A function that only returns a value is testable in one line. A function that also writes a
file, sends an email, and mutates its argument is testable only with mocks.

- Prefer returning new values over mutating arguments.
- Name mutating functions so the mutation is obvious (`sort_in_place`, `add_row`).
- Keep I/O at the edges: a pure core (`calculate_totals`) and a thin shell that reads and
  writes.
- Default arguments are evaluated once — never use a mutable default (`def f(rows=[])`).

---

# 17. CONSISTENCY AND FORMATTERS

Style is a solved problem. Spend no human attention on it.

- **Black / Ruff format** decides layout; nobody argues.
- **Ruff lint** decides import order, unused names, simple simplifications.
- **EditorConfig** keeps indentation and line endings identical across machines.
- **Pre-commit** runs both before the commit exists (and Day 06's CI runs them again).

The result: `nit:` comments disappear from review, and diffs contain only meaning.

---

# 18. THE TOOLING CHAIN

| Layer | Tool | Catches |
|---|---|---|
| format | `ruff format` / `black` | layout, quotes, spacing |
| lint | `ruff check` | unused imports, shadowing, simplifications |
| types | `mypy` / `pyright` | wrong arguments, `None` handling |
| tests | `pytest` | behaviour (Day 13) |
| pre-commit | `pre-commit` | runs the above before commit |
| CI | GitHub Actions (Day 06) | runs them again, blocking |

Local commands worth memorising:

```bash
ruff format .
ruff check . --fix
mypy src/
```

---

# 19. MEASURING COMPLEXITY

You cannot improve what you do not measure:

```bash
# function length histogram, roughly
python - <<'PY'
import ast, pathlib
for path in pathlib.Path("src").rglob("*.py"):
    tree = ast.parse(path.read_text())
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef):
            print(len(node.body), node.name, path)
PY
```

Cyclomatic complexity (branches + 1) above ~10 per function is a signal to split. Coverage
in Day 14 tells you which of those branches nobody tested.

---

# 20. REFACTOR WITH TESTS

Refactoring means **changing structure without changing behaviour**. That definition is
only usable if you have a way to prove behaviour did not change:

1. Green tests (or characterization tests written first — section 21).
2. One refactor per commit, `refactor:` type (Day 02).
3. Tests green after every step.
4. No behaviour change snuck in — if you need one, it is a separate `fix:`/`feat:` commit.

Day 03 and Day 04 matter here: a `refactor:` commit that goes wrong is one `git revert`
away, precisely because it contains nothing else.

---

# 21. WORKING IN LEGACY CODE

You cannot refactor safely what you cannot test. So, in order:

1. **Characterization tests.** Write tests that capture what the code does *now*, even if
   it is wrong. They are a camera, not a specification.
2. **Seams.** Find the smallest place you can call without the database, the network, or the
   clock.
3. **Strangler.** Put the new implementation behind the old interface, route one caller at a
   time, delete the old path when the last caller moves.
4. **Small commits.** Each one independently revertable (Day 02/04).

Never a big-bang rewrite of a module that has customers, unless you can keep both versions
running.

---

# 22. PYTHON CONVENTIONS

PEP 8, in the parts that actually come up:

| Thing | Convention |
|---|---|
| functions, variables | `snake_case` |
| classes, exceptions | `PascalCase` |
| module constants | `UPPER_SNAKE` |
| internal | `_leading_underscore` |
| line length | 88 (formatter default) or 100 |
| imports | stdlib, third-party, local — one blank line between groups |
| comparisons | `if value is None`, not `== None` |
| truthiness | `if rows:` not `if len(rows) > 0:` |
| f-strings | default for formatting |

These are not opinions to debate in review; they are the formatter's job.

---

# 23. REVIEWING STYLE WITHOUT FRICTION

As a reviewer:

- If the formatter would catch it, do not comment — configure the formatter instead.
- If you would not block the merge, prefix `nit:` (Day 05) or stay silent.
- Point to the rule, not the person: "prefer an early return here" beats "you always nest".

As an author:

- Run the formatter before pushing so the diff contains only meaning.
- Do not reformat unrelated lines in a behaviour PR — it hides the real change.

---

# 24. PR SCOPE AND THE BOY SCOUT RULE

"Leave it cleaner than you found it" is good advice with a bad failure mode: unrequested
cleanups turn a 40-line PR into a 400-line one (Day 05).

The disciplined version:

- Clean the code **you are already touching**, in a separate `refactor:` commit inside the
  same PR, and say so in the description.
- Clean anything else in its own PR, with no behaviour change.
- Never mix reformatting with logic in one commit.

---

# 25. THE SCANNER YOU BUILT

`lesson_07.py` walks a module with `ast` and reports nine smells with line numbers.

| Code | Checks |
|---|---|
| `C001` | function longer than 20 lines |
| `C002` | nesting deeper than 3 levels |
| `C003` | more than 4 parameters |
| `C004` | cryptic parameter name (`d`, `tmp`, `data`, `f`) |
| `C005` | magic number outside `0, 1, 2, -1` |
| `C006` | boolean flag parameter |
| `C007` | bare `except` |
| `C008` | public function without a docstring |
| `C009` | repeated block of four lines |
| `C010` | line longer than 100 characters |

Two built-in modules: a deliberately smelly `process_everything.py` and a refactored
`report.py`. Real output:

```text
BEFORE · process_everything.py: 11 finding(s)
  WARN  C010  line 29   line is 145 characters
  WARN  C001  line 4    process() is 23 lines
  WARN  C002  line 4    process() nests 5 levels
  WARN  C003  line 4    process() takes 6 parameters
  WARN  C004  line 4    process() parameter 'f' says nothing
  WARN  C007  line 19   bare except swallows every error
  WARN  C005  line 30   magic number 13.5
  WARN  C009  line 22   block repeats an earlier block of four lines

AFTER · report.py: 0 finding(s)

PASS   smelly module raised 11 finding(s)
PASS   found the expected smell codes
PASS   clean module raised 0 finding(s)
```

Point it at your own code:

```bash
python lesson_07.py --path MONTH-02-SOFTWARE-ENGINEERING/02-PYTHON-CODE
```

The scanner is deliberately strict in places a linter is not (name quality, boolean
parameters). Treat its output as a **reading list**, not a merge gate: each finding is a
place where a reviewer would have had to ask you a question.

---

# 26. ANTI-PATTERNS

| Anti-pattern | Cost | Fix |
|---|---|---|
| Extracting on the second sighting | Wrong abstraction, then flags | rule of three |
| Boolean parameters everywhere | Two functions per signature | separate functions or enum |
| Commenting instead of renaming | Comments rot, names compile | rename |
| "I'll clean it later" | Later never comes | one refactor commit now |
| Reformatting inside a logic PR | Reviewer cannot see the change | separate commit/PR |
| Blanket `except` to "make it robust" | Hides the bug you needed | catch specific errors |
| Giant `utils.py` | Unbounded dependency magnet | name the operation |
| Tests written after refactor only | No proof behaviour survived | characterize first |

---

# 27. CHEAT SHEET

```bash
# format and lint
ruff format .
ruff check . --fix
mypy src/

# scan for smells
python lesson_07.py --path src/

# find long functions quickly
grep -n "^def " src/*.py | head -30
```

Naming:

```text
function  → verb phrase           parse_invoice
boolean   → is_/has_/can_          has_pending_rows
constant  → UPPER_SNAKE + unit     TIMEOUT_SECONDS
private   → _leading_underscore    _cache
```

Function shape:

```python
def do_one_thing(rows, rate):
    """One sentence: what it returns."""
    if not rows:
        return 0
    return sum(rows) * rate
```

---

# 28. EXERCISES

1. **Rename pass.** Take a function with an unclear name and rename it using the four
   naming tests. Note how many call sites the clearer name touches.
2. **Split by step.** Take a 40-line function and extract until each part has a name. The
   result should read like four sentences.
3. **Guard clauses.** Find a deeply nested function and rewrite it with early returns.
   Count the indentation levels before and after.
4. **Magic hunt.** Grep your code for bare numeric literals above 2 and name each one that
   carries policy.
5. **Scan yourself.** Run `lesson_07.py --path` on your Month 1 capstone and write down the
   top three findings you will fix first, with reasons.
6. **Refactor PR.** Do one of those fixes as a single `refactor:` commit with tests green
   before and after, then write the description (Day 05).

---

# 29. ASSESSMENT

1. Give the four tests for a good name.
2. What are the two tests for "one function does one thing"?
3. Why is a boolean parameter a design smell?
4. When is a comment worth writing, and when is it noise?
5. State the rule of three, and the failure mode of extracting too early.
6. What is the difference between DRY and AHA?
7. Why must behaviour-preserving refactors be separate commits?
8. Which smell code would flag `def f(x, tmp, data, d=3.5)`?

---

# 30. WHAT COMES NEXT

Day 08 — **Design that survives change: cohesion, coupling, interfaces and dependency
direction.**
Today made individual functions readable; tomorrow makes their arrangement maintainable.
The scanner stays useful: `C003` and `C002` usually point at a missing boundary.

---

# 31. REVISION NOTES

## The Rules in Eight Lines

```text
a name should let the reader skip the definition
one function, one job, one level of abstraction
guards first, three levels maximum
constants for policy, names for units
extract on the third sighting, not the second
comments explain why, code explains what
formatter decides style, tests protect refactors
clean what you touch, in its own commit
```

## The Two Questions Before You Push

1. Could a new teammate understand this function without asking me anything?
2. Is any change in this diff unrelated to the title?

---

# 32. COMPLETION CHECKLIST

- [ ] I can name things using the four tests without hesitating.
- [ ] I keep functions under ~20 lines and can split one by step.
- [ ] I prefer guard clauses and never nest past three levels.
- [ ] I have replaced magic numbers with named constants in real code.
- [ ] I know why boolean parameters split a function in two.
- [ ] Formatter and linter run before every commit.
- [ ] I refactored something with tests green before and after.
- [ ] `python lesson_07.py` exits 0 on my machine.
- [ ] I scanned my own code and picked three findings to fix.
- [ ] Week 1 and Day 06 CI still pass after today's work.

---

<div align="center">

# READABLE. SMALL. HONEST.

### Day 07 — Clean Code

*The reviewer's silence about your formatting
is the space where they can finally talk about your design.*

</div>
