<div align="center">

<img src="https://img.shields.io/badge/MONTH_02-SOFTWARE_ENGINEERING-2563EB?style=for-the-badge" />

# DAY 08 — FUNCTION DESIGN

### SIZE · COHESION · ARGUMENTS · BOUNDARIES

<img src="https://img.shields.io/badge/PYTHON-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white" />
<img src="https://img.shields.io/badge/WEEK-02_CLEAN_CODE-2563EB?style=for-the-badge" />
<img src="https://img.shields.io/badge/MONTH-02-DAY_08-16A34A?style=for-the-badge" />

<br>

**FEW ARGUMENTS · ONE JOB · HONEST RETURN**

*A signature is a promise made to every caller.
Today you make promises you can keep.*

</div>

---

# TABLE OF CONTENTS

1. Learning Objectives
2. The Contract a Function Publishes
3. Size and Extraction
4. Cohesion Inside a Function
5. Cohesion Inside a Module
6. Arity and the Fourth Parameter
7. Parameter Objects
8. Keyword-Only Arguments
9. Defaults and the Mutable Trap
10. Boolean Flags
11. Command-Query Separation
12. "Not Found" Is Not a Value
13. Reassigning Parameters
14. Return Types That Say What Happened
15. Purity, Effects and Boundaries
16. Type Hints as Documentation
17. Protocols and Structural Typing
18. Validation at the Boundary
19. Coupling Between Modules
20. Dependency Direction
21. Testability as Feedback
22. Refactoring a Signature in Order
23. Migrating Call Sites
24. Case Study: Five Arguments to One Object
25. The Analyser You Built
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

- Read a signature and say how many callers will misuse it.
- Collapse a repeated argument group into a parameter object.
- Write keyword-only arguments that keep call sites readable.
- Separate commands from queries, and prove it in a review.
- Decide whether a module is cohesive or is three modules wearing one filename.
- Refactor a public signature without breaking callers.

---

# 2. THE CONTRACT A FUNCTION PUBLISHES

The body is read by you. The **signature** is read by everyone else, at every call site,
forever.

```python
def price(rows, tax, service, discount, currency): ...
```

Six months later, a caller writes `price(rows, 0.16, "KES", 0.1, 0.05)` and ships a bug that
type checking cannot catch, because everything is a number except one string.

Three properties make a signature honest:

| Property | Question | Failure looks like |
|---|---|---|
| Arity | how many things must I remember? | five positional parameters |
| Cohesion | do the parameters belong together? | `(rows, tax, service, discount, currency)` |
| Direction | does it return, or does it act? | returns a total and also sends an email |

---

# 3. SIZE AND EXTRACTION

Day 07 set the target: under 20 lines. The reason is not aesthetics — it is that length is
the surface area for missing names:

```python
def build_report(rows):
    visible = filter_visible(rows)
    grouped = group_by_day(visible)
    totals = sum_by_day(grouped)
    return render(totals)
```

Four lines, four names, four testable units. The same logic in forty lines has one name and
one test, which is why it is never tested properly.

Extraction rule: extract by **step**, never by line count. A function of eight lines that
performs two ideas is worse than one of twenty-five that performs one.

---

# 4. COHESION INSIDE A FUNCTION

A function is cohesive when everything in it serves the same purpose. Two tests:

1. **The one-sentence test.** Describe it without "and".
2. **The parameter test.** Every parameter is used, and used for the same reason.

```python
# two ideas and one unused argument
def process(rows, retries, legacy):
    cleaned = [row for row in rows if row["value"]]
    return write_csv(cleaned)

# cohesive
def clean_rows(rows):
    return [row for row in rows if row["value"]]
```

Unused parameters are a special case: they are a promise the function does not keep.
Delete them, or use them.

---

# 5. COHESION INSIDE A MODULE

A module is cohesive when its functions speak the same vocabulary and change for the same
reason.

```python
# report.py — cohesive: everything is about rendering a report
def line_total(...)
def render_total(...)
def receipt_row(...)

# helpers.py — not cohesive: nothing binds these together
def parse_date(...)
def send_email(...)
def fix_encoding(...)
def build_cache_key(...)
```

The test that works in practice: **would these change together?** If a new tax rule touches
three of them and nothing else, they belong together. If they change for unrelated reasons,
they belong apart.

Module cohesion is the seed of Day 11's SOLID discussion; today, just notice it.

---

# 6. ARITY AND THE FOURTH PARAMETER

| Positional arguments | Readability |
|---|---|
| 1–2 | excellent |
| 3 | fine if the meaning is obvious |
| 4 | start asking questions |
| 5+ | almost always a missing type |

Positional arguments are order-sensitive and invisible at the call site:

```python
price(rows, 0.16, 0.1, 0.05, "KES")
```

Nothing here tells the reader which number is tax. Three parameters is the practical limit
for positional use; beyond that, either group them or require keywords.

---

# 7. PARAMETER OBJECTS

When the same group of arguments travels through several functions, that group is a type
that has not been written down yet:

```python
@dataclass(frozen=True)
class Rates:
    tax: float
    service: float
    discount: float
    currency: str

def line_total(rows, rates: Rates) -> float: ...
def render_total(rows, rates: Rates) -> str: ...
```

What this buys:

- one place to validate (`__post_init__`),
- one place to add a field, instead of editing six signatures,
- call sites that read like English: `line_total(rows, rates)`,
- a name to put in a type hint.

The signal in code review: three or more functions sharing three or more parameter names.
That is what `S002` flags for you.

---

# 8. KEYWORD-ONLY ARGUMENTS

Python lets you force clarity at the call site:

```python
def render(rows, *, compact=False, currency="KES"): ...

render(rows, currency="USD")     # readable
render(rows, True)               # TypeError: good
```

Use `*` when:

- a boolean or a bare flag is involved,
- two parameters share a type (`start`, `end`),
- the function is public and likely to gain parameters.

Cost: slightly more typing at call sites. Benefit: nobody swaps two arguments silently.

---

# 9. DEFAULTS AND THE MUTABLE TRAP

```python
def add_row(rows=[]):        # one list shared by every call
    rows.append(1)
    return rows

def add_row(rows=None):      # fixed
    rows = [] if rows is None else rows
    rows.append(1)
    return rows
```

Defaults are evaluated **once**, at definition time. Lists, dicts and sets as defaults are a
bug waiting for the second call.

Other default rules:

- Defaults should mean "the common case", not "the configurable one".
- A default that changes behaviour (`compact=True`) is a flag in disguise (section 10).
- Never use `None` to mean both "missing" and "explicitly empty" unless you document it.

---

# 10. BOOLEAN FLAGS

```python
# two functions in a trench coat
def export(rows, as_csv=True): ...

# honest
def export_csv(rows): ...
def export_json(rows): ...
```

A boolean parameter means the function has two behaviours and one name. Symptoms: `if flag:`
at the top, two test suites for one function, call sites nobody can read
(`export(rows, False)`).

If the behaviour is genuinely a mode with more than two values, use an enum; if it is a
capability, pass a function; if it is two behaviours, write two functions.

---

# 11. COMMAND-QUERY SEPARATION

> A function either **answers a question** (returns a value, changes nothing visible) or
> **executes a command** (changes state, returns nothing meaningful). Never both.

```python
# mixed: surprising twice
def save_and_total(rows):
    write_csv(rows)
    return sum(rows)

# separated
def total(rows):
    return sum(rows)

def save(rows):
    write_csv(rows)
```

Why it matters: callers who only want the number now have a side effect; tests need mocks
to check arithmetic; retries duplicate writes.

This is `S004` in the analyser: a function that returns a value *and* prints, writes or
sends.

---

# 12. "NOT FOUND" IS NOT A VALUE

```python
def find_row(rows, key):
    for row in rows:
        if row["key"] == key:
            return row
    # falls through: returns None
```

Two problems: the name promises a row, and `None` silently means "missing" — which callers
will treat as a row.

Options, in order of preference:

```python
def find_row(rows, key) -> Row | None:      # documented and typed
def find_row(rows, key) -> Row:             # raises KeyError when missing
def find_row(rows, key) -> tuple[Row, bool] # explicit, no exceptions
```

Pick one per codebase. Mixing all three is how `AttributeError: 'NoneType'` becomes a
production incident. This is `S005`: `get_`/`find_`/`load_` that can fall through.

---

# 13. REASSIGNING PARAMETERS

```python
def total(rows, currency):
    currency = currency.upper()     # caller's value is gone
```

Reassigning a parameter destroys the reader's ability to trust the name — the value they
passed is not the value used three lines later.

```python
def total(rows, currency):
    code = currency.upper()
```

`S006` flags this. The exception is a deliberate normalisation at the very top of the
function, and even then a new name is clearer.

---

# 14. RETURN TYPES THAT SAY WHAT HAPPENED

The return type is part of the contract:

| Return | Says |
|---|---|
| `float` | always a number |
| `float \| None` | might be missing — every caller must handle it |
| `Result[float, Error]` | success or a reason |
| raising | failure is exceptional |

Rules that hold up:

- A function that can fail in an expected way should say so in its type, not in a comment.
- Do not return sentinels (`-1`, `""`, `[]`) to mean failure — `0` is a legitimate total.
- Be consistent: if `load_*` raises, `find_*` should not return `None` for the same kind of
  absence unless the semantics genuinely differ.

---

# 15. PURITY, EFFECTS AND BOUNDARIES

A pure function is one where the output depends only on the arguments and nothing outside
changes. Pure functions are trivially testable, cacheable and parallelisable.

```python
# pure core
def totals(rows, rates) -> float:
    return sum(rows) * (1 + rates.tax + rates.service - rates.discount)

# impure shell
def build_report(path, rates):
    rows = read_rows(path)
    value = totals(rows, rates)
    write_csv(path.with_suffix(".csv"), value)
```

The pattern: **pure core, thin shell**. I/O lives at the edges (Day 09 will formalise where
errors belong), and the arithmetic in the middle can be tested without a filesystem.

---

# 16. TYPE HINTS AS DOCUMENTATION

```python
def line_total(rows: Sequence[float], rates: Rates) -> float:
```

Type hints are read more often than docstrings, checked by machines, and survive
refactoring. They are not optional for public functions in this programme.

Two rules:

- Hint the boundary (`mypy src/` in Day 12's gate), not every local variable.
- If a hint is hard to write, the design is unclear — that is the hint doing its job.

---

# 17. PROTOCOLS AND STRUCTURAL TYPING

You rarely need inheritance to accept "anything that behaves like a repository":

```python
from typing import Protocol

class RowSource(Protocol):
    def rows(self) -> list[float]: ...

def total_from(source: RowSource) -> float:
    return sum(source.rows())
```

Any object with `rows()` works — no base class, no import of your module in the test. This
is the smallest useful form of dependency inversion, and it is what makes fakes trivial
(Day 15).

---

# 18. VALIDATION AT THE BOUNDARY

Validate where data enters, not everywhere it travels:

```python
def line_total(rows, rates: Rates) -> float:
    """Trust the types: validation happened before this call."""
```

Boundaries are: HTTP handlers, CLI arguments, file parsing, database rows, environment
variables. Inside, trust your own types — re-validating every layer doubles the code and
hides which layer is actually responsible.

`__post_init__` on a frozen dataclass is a good place to enforce a parameter object's
invariants once.

---

# 19. COUPLING BETWEEN MODULES

Coupling is how much one module must know about another. Some is necessary; the question is
which kind you accept.

| Kind | Example | Cost |
|---|---|---|
| Data coupling (good) | passing a `Rates` object | low |
| Stamp coupling | passing a whole `Order` to read one field | medium |
| Control coupling | passing a flag that changes behaviour | high |
| Global coupling | reading a module-level mutable | high |
| Content coupling | reaching into `order._items` | worst |

Rule of thumb: **pass what is needed, not what is available.**

---

# 20. DEPENDENCY DIRECTION

The arrow that matters is *who knows whom*:

```text
cli  ──►  application  ──►  domain
                             ▲
infrastructure ──────────────┘   (implements, does not lead)
```

- `domain` knows nothing about the database, the web, or the clock.
- `application` orchestrates domain objects.
- `infrastructure` implements the interfaces the inner layers define.

When `domain` imports `infrastructure`, every test of the domain needs a database. That is
the design telling you the arrow is wrong. Day 11 turns this into SOLID; today, notice it
in the imports.

---

# 21. TESTABILITY AS FEEDBACK

A function is hard to test when it does too much. The friction is information:

| Symptom | Design problem |
|---|---|
| needs a database to test arithmetic | I/O mixed with logic |
| needs five mocks | too many collaborators |
| asserts on stdout | returns nothing meaningful (CQS) |
| must patch `datetime.now()` | time is read deep inside |

Use the test as a design review: if writing it is unpleasant, the signature is asking for
company.

---

# 22. REFACTORING A SIGNATURE IN ORDER

Never change a public signature and its call sites in one sweeping edit. Order:

```bash
# 1. characterise the behaviour (Day 07: tests first)
python -m pytest -q

# 2. introduce the parameter object alongside the old function
# 3. migrate call sites one commit at a time
git commit -m "refactor(pricing): take a Rates object in line_total"

# 4. delete the old signature when the last caller is gone
git commit -m "refactor(pricing): drop the five-argument forms"
```

Each commit is green and revertable (Day 04). The PR stays reviewable (Day 05) because the
migration is mechanical and the description says so.

---

# 23. MIGRATING CALL SITES

Practical tactics:

- **Keyword-only first.** Add `*` so new call sites must be explicit.
- **Deprecation shim.** Keep the old name as a thin wrapper with a warning, then delete it
  after the grace period.
- **Search by signature, not by name:** `grep -rn "line_total("` finds callers; the type
  checker finds the ones you missed.
- **One call site per commit** when the migration is large; reviewers can follow it.

If you cannot find all call sites, you do not have types — another signal (section 16).

---

# 24. CASE STUDY: FIVE ARGUMENTS TO ONE OBJECT

Before:

```python
def price_line(rows, tax_rate, service_rate, discount_rate, currency):
    total = sum(rows)
    return total * (1 + tax_rate + service_rate - discount_rate)

def render_line(rows, tax_rate, service_rate, discount_rate, currency, compact=True):
    line = price_line(rows, tax_rate, service_rate, discount_rate, currency)
    print(line)
    return f"{line} {currency}"
```

Eleven things wrong, in the order a reviewer would meet them:

1. `S001` five and six positional parameters.
2. `S002` the same five names repeated in three functions.
3. `S003` the `compact` flag.
4. `S004` render both prints and returns.
5. `S005`-adjacent: no type hints, so the contract is a rumour.

After:

```python
@dataclass(frozen=True)
class Rates:
    tax: float
    service: float
    discount: float
    currency: str

def line_total(rows, rates: Rates) -> float:
    factor = 1 + rates.tax + rates.service - rates.discount
    return sum(rows) * factor

def render_total(rows, rates: Rates) -> str:
    return f"{line_total(rows, rates):.2f} {rates.currency}"
```

What changed for the caller:

| Before | After |
|---|---|
| `price_line(rows, 0.16, 0.1, 0.05, "KES")` | `line_total(rows, rates)` |
| order of numbers matters | one object, named fields |
| add a field → edit 6 signatures | add a field → edit the dataclass |

---

# 25. THE ANALYSER YOU BUILT

`lesson_08.py` reads signatures rather than bodies.

| Code | Finding |
|---|---|
| `S001` | five or more positional parameters |
| `S002` | the same three names appear in three functions |
| `S003` | boolean default parameter |
| `S004` | returns a value and also acts |
| `S005` | `get_`/`find_`/`load_` that can fall through to `None` |
| `S006` | parameter reassigned inside the body |
| `S007` | five or more functions in a module sharing no vocabulary |
| `S008` | mutable default argument |
| `S009` | `*args` / `**kwargs` in a public signature |

Real output from the built-in before/after modules:

```text
BEFORE · pricing_signatures.py: 9 finding(s)
  WARN  S001  line 4    price_line() takes 5 positional parameters
  WARN  S001  line 9    render_line() takes 6 positional parameters
  WARN  S003  line 9    render_line() flag parameter 'compact'
  WARN  S004  line 9    render_line() returns a value and also acts
  WARN  S005  line 20   get_receipt() promises a value but never returns one
  WARN  S008  line 24   normalise() has a mutable default for 'rows'
  WARN  S002  line 4    parameter cluster repeated in 3 functions: …
  WARN  S007  line 4    7 functions share no name vocabulary

AFTER · pricing.py: 0 finding(s)

PASS   messy module raised 9 finding(s)
PASS   found the expected codes
PASS   clean module raised 0 finding(s)
```

```bash
python lesson_08.py --path src/
```

When I wrote it, `S007` first fired on the *clean* module because three functions happened
to share no token. I fixed the rule, not the module: a heuristic that accuses good code is
worse than no heuristic. Keep that instinct when you write checks of your own.

---

# 26. ANTI-PATTERNS

| Anti-pattern | Cost | Fix |
|---|---|---|
| Six positional parameters | silent argument swaps | parameter object |
| Flag parameter growing a third mode | unreadable call sites | enum or separate functions |
| Function returns and writes | untestable arithmetic | command-query separation |
| `get_*` returning `None` silently | `NoneType` incidents | raise, or say `\| None` in the type |
| Reassigning a parameter | reader distrust | new local name |
| `**kwargs` on a public API | contract unknown | explicit parameters |
| `helpers.py` | unbounded coupling | name the operation |
| Validating in every layer | duplicated rules, unclear owner | validate at the boundary |

---

# 27. CHEAT SHEET

```python
# parameter object
@dataclass(frozen=True)
class Rates:
    tax: float
    service: float
    discount: float
    currency: str

# keyword-only
def render(rows, *, compact=False): ...

# command / query
def total(rows) -> float: ...
def save(rows) -> None: ...

# explicit absence
def find_row(rows, key) -> Row | None: ...
def get_row(rows, key) -> Row:   # raises KeyError
```

```bash
python lesson_08.py --path src/        # scan signatures
grep -rn "def .*(.*,.*,.*,.*,.*)" src/ # five-argument suspects
```

---

# 28. EXERCISES

1. **Count the arguments.** List every function in your capstone with more than three
   positional parameters, and group the ones that share names.
2. **One object.** Turn the largest group into a frozen dataclass with `__post_init__`
   validation, and migrate three call sites.
3. **Flags out.** Find a boolean parameter and split the function in two. Note which call
   sites become clearer.
4. **CQS pass.** Find a function that both returns and writes, split it, and confirm the
   arithmetic can now be tested without mocks.
5. **Absence.** Pick a `find_*` that returns `None` and decide: type it `| None`, or raise.
   Write the docstring one-liner either way.
6. **Scan.** Run `lesson_08.py --path` on your code and fix the two findings you judge most
   expensive.

---

# 29. ASSESSMENT

1. Why is the fourth positional parameter the point where readability drops?
2. What evidence in code tells you a parameter object is missing?
3. What does `*` in a signature do, and when is it worth the extra typing?
4. Explain the mutable default bug in one sentence.
5. State command-query separation and one concrete cost of breaking it.
6. Name three ways to express "not found", and the risk of mixing them.
7. Why does a `domain` module importing `infrastructure` hurt testing?
8. Which finding code flags `def find_user(rows, key)` that can return `None`?

---

# 30. WHAT COMES NEXT

Day 09 — **Error handling at boundaries: exception taxonomy and fail-fast rules.**
Today's "not found is not a value" becomes a decision table: which failures raise, which
return, where they are translated, and what the caller is allowed to catch.

---

# 31. REVISION NOTES

## The Rules in Nine Lines

```text
three positional parameters is the practical limit
a repeated argument group is a missing type
`*` makes call sites honest
defaults are evaluated once
a flag means two functions
commands change state, queries answer questions — never both
"not found" must be expressed, not implied
pure core, thin shell
validate at the boundary, trust inside
```

## The Two Questions Before Adding a Parameter

1. Would a parameter object hold this and its neighbours?
2. Does this parameter change behaviour (flag) or configure output (option)?

---

# 32. COMPLETION CHECKLIST

- [ ] No public function I own takes more than four positional parameters.
- [ ] I can spot a parameter cluster and turn it into a frozen dataclass.
- [ ] I use keyword-only arguments where a call site could be misread.
- [ ] No mutable defaults remain in my code.
- [ ] My functions are commands or queries, not both.
- [ ] Every "might be missing" return says so in its type.
- [ ] I know which module is allowed to import which.
- [ ] `python lesson_08.py` exits 0 on my machine.
- [ ] I scanned my own code and fixed two findings.
- [ ] `python lesson_07.py` and the CI gates still pass.

---

<div align="center">

# FEW ARGUMENTS. ONE JOB. HONEST RETURN.

### Day 08 — Function Design

*A signature is the only part of your function
that every caller is forced to read.*

</div>
