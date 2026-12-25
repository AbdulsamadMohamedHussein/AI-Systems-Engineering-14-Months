<div align="center">

<img src="https://img.shields.io/badge/MONTH_02-SOFTWARE_ENGINEERING-2563EB?style=for-the-badge" />

# DAY 20 — ADRs, OPENAPI AND DOCSTRINGS

### THREE DOCUMENTS THAT ROT · THREE MECHANICAL CHECKS

<img src="https://img.shields.io/badge/PYTHON-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white" />
<img src="https://img.shields.io/badge/WEEK-04_DOCS_TOOLING-F59E0B?style=for-the-badge" />
<img src="https://img.shields.io/badge/MONTH-02-DAY_20-16A34A?style=for-the-badge" />

<br>

**2 ADR FINDINGS · 4 SPEC DRIFTS · 3 DOCSTRING LIES**

*Documentation decays where it duplicates the code.
The fix is to compare the duplicate to its source, mechanically.*

</div>

---

# TABLE OF CONTENTS

1. Learning Objectives
2. Three Documents That Rot
3. What an ADR Is
4. The Template
5. Status Is the Whole Point
6. Context, Decision, Consequences
7. Immutability and Superseding
8. Numbering and Naming
9. The Generated Index
10. What Belongs in an ADR
11. What Does Not
12. The ADR Review
13. OpenAPI: A Contract, Not a Brochure
14. Generating the Spec
15. Drift in Both Directions
16. `operationId` and the Handler
17. Response Codes Are the Contract
18. Schemas and Required Fields
19. OpenAPI in CI
20. Docstrings: The Smallest Document
21. Google Style, Briefly
22. The Docstring That Lies
23. Checking With `ast`
24. Args, Returns, Raises
25. Docstrings Versus Types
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

- Write an ADR with the four parts that matter, and explain why status is not decoration.
- Generate an ADR index instead of maintaining one.
- Compare an OpenAPI spec against the routes the code serves, in both directions.
- Detect `operationId` drift, missing status codes, and documented-but-unimplemented paths.
- Check docstrings against the real signature — missing parameters, invented parameters, missing
  `Returns` — using `ast`.

---

# 2. THREE DOCUMENTS THAT ROT

| Document | Duplicates | Rots because |
|---|---|---|
| ADR | a decision and its constraints | nobody re-reads it, so the reasoning drifts from reality |
| OpenAPI spec | the API your handlers serve | it is written by hand and the handlers change |
| docstring | the function's signature | a parameter is added and the prose is not |

All three share one property: **they restate something the code already knows.** That is exactly
why they can be checked automatically — and exactly why they go stale.

The strategy for the day: for each, find the machine-comparable core and compare it.

---

# 3. WHAT AN ADR IS

An **Architecture Decision Record** is a short file that captures one decision, the situation
that forced it, and what it cost. Not a design document; not a tutorial; not a meeting note.

The properties that make ADRs valuable:

- **Numbered** — so decisions can be referenced in code comments and commits;
- **Immutable** — a decision is never edited; it is superseded;
- **Local** — one decision per file, so a reader can find the one that matters;
- **Honest about cost** — the Consequences section is where projects admit trade-offs.

An ADR answers a question that code cannot: *"why is it like this, and what would break if we
changed it?"*

---

# 4. THE TEMPLATE

```markdown
# 2. Use SQLite for storage

- Status: Accepted
- Date: 2026-12-21

## Context

One user, one machine, no server to operate.

## Decision

SQLite, through the standard library, no ORM.

## Consequences

No network dependency; migrations must be written by hand.
```

Four elements: heading with a number, a status line, three sections. The lab's validator checks
exactly these — heading number against filename, status against an allowed set, and each section
present and non-trivial.

A template this small is a feature: an ADR takes ten minutes, so it actually gets written.

---

# 5. STATUS IS THE WHOLE POINT

```python
ALLOWED_STATUS = {"Proposed", "Accepted", "Deprecated", "Superseded", "Rejected"}
```

The status line is what makes an ADR a living record instead of an essay:

| Status | Means |
|---|---|
| Proposed | under discussion, not yet binding |
| Accepted | this is how it works |
| Deprecated | still true, but do not build on it |
| Superseded | replaced — the replacement is linked |
| Rejected | considered and declined, which is often the most useful record |

The lab's defective ADR says `Status: Pending`, which is not in the set — and the checker names
it:

```text
      docs/adr/0003-add-a-cache.md: status 'Pending' is not one of
      ['Accepted', 'Deprecated', 'Proposed', 'Rejected', 'Superseded']
```

A free-text status field means half the ADRs say "done", "agreed", "maybe" and "old". A closed
set means a filter you can actually query — and a `Rejected` list that saves the next person
from re-proposing the idea you already killed.

---

# 6. CONTEXT, DECISION, CONSEQUENCES

Each section has one job, and the discipline is to keep them apart:

**Context** — the forces: constraints, requirements, existing systems, the thing that would be
easy to forget. Written in the present tense of the moment the decision was made. No options
yet.

**Decision** — one sentence, active voice: "We use SQLite." If it needs three paragraphs, it is
three decisions in one file.

**Consequences** — what becomes easy, what becomes hard, what you now owe. This is the section
that makes an ADR worth reading in two years: *"migrations must be written by hand"* is a debt
someone will pay.

The lab treats a section shorter than 20 characters as missing, because `## Consequences\n\nNone.`
is the most common way to pretend the third section exists.

---

# 7. IMMUTABILITY AND SUPERSEDING

An ADR is never edited after it is Accepted. Changing it destroys the record of what you believed
at the time — which is the only thing that explains the code you are about to inherit.

To change a decision, write a new ADR:

```markdown
# 12. Move to PostgreSQL

- Status: Accepted
- Supersedes: 0002

## Context

Multiple users now share a database, and SQLite's single-writer lock is the bottleneck.

## Decision

PostgreSQL 16, accessed through the same repository interface.

## Consequences

A service to operate; migrations become a real workflow; ADR 0002 becomes Superseded.
```

The old ADR then gets exactly one edit: its status becomes `Superseded` (with a link). The chain
`0002 → 0012` is the project's memory of why the storage layer looks the way it does.

---

# 8. NUMBERING AND NAMING

```python
ADR_NAME = re.compile(r"^(\d{4})-([a-z0-9-]+)\.md$")
```

- **Zero-padded, sequential, never reused.** `0007` is permanent; a deleted ADR leaves a gap,
  and the gap is honest.
- **Slug from the decision**, not the technology: `0002-use-sqlite-for-storage` beats
  `0002-database`.
- **The heading number must match the filename** — otherwise the index, the links and the
  references in commits disagree, and none of them can be trusted.

The lab checks that match, because it is the one error a generator cannot fix for you.

---

# 9. THE GENERATED INDEX

```text
    | ADR | Status |
    |---|---|
    | [1. Record architecture decisions](docs/adr/0001-record-decisions.md) | Accepted |
    | [2. Use SQLite for storage](docs/adr/0002-use-sqlite.md) | Accepted |
    | [3. Add a read cache](docs/adr/0003-add-a-cache.md) | Pending |
```

A hand-maintained index is a second source of truth, and the two versions drift within a month.
Generate it from the files whenever the docs build runs; the index is then a view, not a
document.

Note what the generated table exposes immediately: `Pending` is visible in the status column,
which is precisely how the invalid status got caught in the first place.

Writing a generator is also self-checking: if a file cannot be parsed, the index build fails,
and the broken ADR is found by the tool instead of by a reader.

---

# 10. WHAT BELONGS IN AN ADR

- a **decision** that would be expensive to reverse;
- the **constraints** that made it necessary (team size, deadline, existing stack);
- the **alternatives** considered, and why they lost;
- the **consequences**, including the uncomfortable ones;
- links to the code, issues and follow-on ADRs.

Rule of thumb: if nobody would ever ask "why is it like this?", it does not need an ADR.

---

# 11. WHAT DOES NOT

| Not an ADR | Where it goes |
|---|---|
| "How to run the tests" | README / CONTRIBUTING |
| A design document with diagrams and phases | a design doc, linked from the ADR |
| A meeting summary | the issue tracker |
| A style preference nobody will argue about | the linter config (Day 12) |
| A decision with no consequences worth naming | nowhere — it was not a decision |

That last row is the useful filter: **if there is nothing to lose, there was nothing to decide.**

---

# 12. THE ADR REVIEW

An ADR review has four questions, and they are quick:

1. **Is the Context enough for a stranger?** Would someone outside the team understand the
   forces without asking?
2. **Is the Decision one sentence?** If it needs "and", it is two ADRs.
3. **Are the Consequences honest?** Is there at least one item the author does not enjoy?
4. **Is the Status right?** Proposed while it is still being argued; Accepted once merged.

A review that only checks spelling has missed all four.

---

# 13. OPENAPI: A CONTRACT, NOT A BROCHURE

An OpenAPI document is not documentation for humans who happen to like YAML. It is the
**machine-readable contract** that generates clients, validates requests, and — as of today —
can be compared to the code.

Two very different ways to obtain one:

| | Hand-written spec | Generated spec |
|---|---|---|
| Source of truth | the YAML | the code |
| Can drift | yes, silently | no |
| Expresses intent | yes, richly | only what the code says |
| Effort | high, continuous | once, then free |

The professional answer is usually **generated, then reviewed**: derive the spec from the routes
and hand-write only the descriptions. Today's lab builds the generator, then demonstrates what a
hand-written spec looks like after six months.

---

# 14. GENERATING THE SPEC

```python
def spec_from(routes: list[Route]) -> dict:
    spec = {"openapi": "3.1.0", "info": {...}, "paths": {}}
    for route in routes:
        spec["paths"].setdefault(route.path, {})[route.method] = {
            "operationId": route.handler,
            "responses": {str(route.status): {"description": "ok"}},
        }
    return spec
```

The routes are a small table the code already contains:

```python
ROUTES = [
    Route("post", "/sessions", "log_session", 201),
    Route("get", "/sessions", "list_sessions", 200),
    Route("get", "/total", "get_total", 200),
]
```

A generated spec cannot drift, because it *is* the routes. What it cannot do is explain — which
is why the descriptions stay hand-written, and why the generator is the boring part.

---

# 15. DRIFT IN BOTH DIRECTIONS

```text
  POST /sessions: operationId 'createSession', handler is 'log_session'
  POST /sessions: no 201 response documented
  GET /total: implemented but missing from the spec
  GET /stats: documented but not implemented
```

Four findings, and note that they point in **opposite directions**:

- three are the spec being wrong about the code;
- one is the code not matching the spec (`/stats` documented, never implemented).

The second kind is the dangerous one for consumers: a client was generated from that spec, and it
calls an endpoint that returns 404. Checking only "every route is documented" would have missed
it entirely.

**A contract check must be symmetric**, or it only guards one direction of the lie.

---

# 16. `operationId` AND THE HANDLER

`operationId` is not decorative: generated clients name their methods after it. If the spec says
`createSession` and the handler is `log_session`, then:

- the generated SDK has a method nobody can find in the code;
- logs and traces use a different name from the client;
- a refactor that renames the handler silently breaks the SDK's naming contract.

The lab treats the mismatch as a finding. The fix is not to rename either one by hand every time
— it is to generate `operationId` from the handler name, exactly as `spec_from` does.

---

# 17. RESPONSE CODES ARE THE CONTRACT

The lab's hand-written spec documents `200` for a create endpoint that returns `201`:

```text
  POST /sessions: no 201 response documented
```

Clients branch on status codes (Day 16, §17). A spec that promises 200 teaches every generated
client the wrong branch — and the bug appears in *someone else's* repository, which is the worst
place to debug.

Response codes belong in the same category as the ADR status: a closed, explicit set that says
what the system promises, checked mechanically rather than remembered.

---

# 18. SCHEMAS AND REQUIRED FIELDS

Beyond paths and codes, the schema is where drift hurts silently:

- a field becomes required and the spec still says optional → clients omit it → 422s in
  production;
- a field is renamed → clients send the old name → the handler ignores it → data loss;
- an enum gains a value → generated clients drop it → the new case is unreachable for SDK users.

The check is the same shape as today's docstring check: iterate the declared fields, compare to
the real ones, report both missing and extra. Where the schema is generated from dataclasses or
Pydantic models, this happens for free — which is the argument for generating it.

---

# 19. OPENAPI IN CI

```yaml
- name: Spec matches the routes
  run: python tools/check_openapi.py --routes src/routes.py --spec openapi.json
- name: Client generation still works
  run: npx @openapitools/openapi-generator-cli validate -i openapi.json
```

Two checks, two different failures:

1. **drift** — the spec and the routes disagree (the lab's four findings);
2. **invalidity** — the spec is stale or malformed, so client generation fails.

Both are cheap and both prevent the failure mode where the docs are wrong in a way that only
appears in a consumer's build.

---

# 20. DOCSTRINGS: THE SMALLEST DOCUMENT

A docstring has one reader: someone reading the code, often in a debugger, often at speed. It
should answer three things in a few lines:

- what this does, in one sentence;
- what the arguments mean (not their types — the types are in the signature);
- what comes back, or what it raises.

```python
def total_minutes(sessions):
    """Sum the minutes in a list of sessions.

    Args:
        sessions: a list of session dictionaries.

    Returns:
        The total number of minutes.
    """
```

The type hints carry the shapes; the docstring carries the intent. Duplicating the types in prose
is how docstrings become wrong (`:type sessions: list` after it became a generator).

---

# 21. GOOGLE STYLE, BRIEFLY

```python
def add_session(minutes: int, day: date) -> None:
    """Add one study session.

    Args:
        minutes: how long the session lasted.
        day: the day it happened on.

    Raises:
        ValueError: if minutes is negative.
    """
```

Why this style, for this course: it is plain text, it parses with a regex, and it reads well in a
terminal. Sphinx and NumPy styles are equally fine; the important thing is that **one style is
chosen and enforced**, because a docstring checker needs a language to check.

---

# 22. THE DOCSTRING THAT LIES

The lab's defective module produces exactly three findings:

```text
  add_session: does not document minutes, day
  total_minutes: documents tz, which is not a parameter
  longest_streak: returns a value but has no Returns: section
```

These are the three failure modes, and each one is worse than no docstring at all:

1. **Silent omission** — a parameter with no explanation; the reader guesses.
2. **Invented parameter** — `tz` documented but never existed; the reader writes code against a
   feature that does not exist. This is the most expensive kind, because it *sounds* authoritative.
3. **Missing return** — the function returns a value and the docstring says nothing; the reader
   assumes `None` or guesses the shape.

A wrong docstring is worse than a missing one, because a missing one prompts a question and a
wrong one answers it falsely.

---

# 23. CHECKING WITH `ast`

```python
def docstring_findings(source: str) -> list[str]:
    findings = []
    for node in ast.walk(ast.parse(source)):
        if not isinstance(node, ast.FunctionDef) or node.name.startswith("_"):
            continue
        doc = ast.get_docstring(node)
        if not doc:
            findings.append(f"{node.name}: missing docstring")
            continue
        params = [a.arg for a in node.args.args if a.arg not in ("self", "cls")]
        documented = documented_args(doc)
        missing = [p for p in params if p not in documented]
        extra = [d for d in documented if d not in params]
        ...
```

Three details that make this work in practice:

- **`ast.get_docstring`** gives the cleaned string, so indentation and quotes are not your
  problem;
- **skip private functions** by name prefix — an internal helper's docstring is a comment, not a
  contract;
- **`returns_a_value`** walks for `ast.Return` nodes with a value, so `None`-returning functions
  are not asked for a `Returns:` section.

No dependencies, no plugin, no docstring parser — `ast` is the stdlib's answer to "compare the
prose to the signature".

---

# 24. ARGS, RETURNS, RAISES

| Section | Required when | Checked how |
|---|---|---|
| Summary line | always | non-empty first line |
| `Args:` | the function has parameters | every parameter named, no extras |
| `Returns:` | the function returns a value | at least one `return x` exists |
| `Raises:` | the function raises deliberately | each `raise` has a documented type |

`Raises:` is the one people skip and the one users need most — it is how a caller learns that
`ValueError` means "bad input" rather than "bug in the library". Day 9's taxonomy is what that
section documents.

A reasonable gate: summary and `Args:` required for public functions; `Returns:` and `Raises:`
required when the code actually does those things. The lab implements exactly that, because it
can be verified from the AST instead of argued in review.

---

# 25. DOCSTRINGS VERSUS TYPES

The division of labour, stated once:

| Question | Answered by |
|---|---|
| What shape is this argument? | type hints (checked by mypy, Day 12) |
| What does this argument *mean*? | docstring |
| Can it be `None`? | type hints (`int | None`) |
| What is a valid value? | docstring, or a runtime check |
| What does it raise? | docstring, and the code |

Corollary: a docstring that repeats the types is either redundant (when correct) or a lie (when
not). The prose is for meaning, the types are for shape, and mixing them is how both go stale.

---

# 26. THE LAB YOU RAN

`lesson_20.py` validates three ADRs, generates an index, compares a hand-written OpenAPI spec
against the real routes in both directions, and checks docstrings against signatures with `ast`.
Standard library only.

```text
ADR 1 — SECTIONS AND STATUS

  0001-record-decisions.md        ok
  0002-use-sqlite.md              ok
  0003-add-a-cache.md             2 finding(s)
      status 'Pending' is not one of ['Accepted', 'Deprecated', 'Proposed', 'Rejected', 'Superseded']
      missing ## Consequences

OPENAPI 2 — THE SPEC VERSUS THE ROUTES

  POST /sessions: operationId 'createSession', handler is 'log_session'
  POST /sessions: no 201 response documented
  GET /total: implemented but missing from the spec
  GET /stats: documented but not implemented

  the generated spec has 0 findings

DOCSTRINGS 3 — SIGNATURE VERSUS PROSE

  add_session: does not document minutes, day
  total_minutes: documents tz, which is not a parameter
  longest_streak: returns a value but has no Returns: section

  the fixed module has 0 findings

14/14 documentation checks passed
```

One defect in the lab, caught by reading the output rather than by a check: the generated index
first printed `[1.. Record architecture decisions]` — a doubled full stop, because the heading
regex captured `1.` and the formatter appended its own `.`. The checks all passed (they counted
links, not punctuation), which is the reminder that a green suite is not the same as a correct
output. Fixed by extracting the number separately.

---

# 27. ANTI-PATTERNS

| Anti-pattern | Cost | Fix |
|---|---|---|
| Editing an accepted ADR | destroys the record of what was believed | supersede it |
| Free-text status | "done", "maybe", "old" — unfilterable | closed set, checked |
| One ADR per technology | no decision, no consequences | one decision per file |
| Hand-maintained ADR index | two sources of truth | generate it |
| Hand-written spec, never checked | clients generated from a lie | compare to routes in CI |
| Checking one direction only | documented-but-missing endpoints ship | symmetric check |
| `operationId` unrelated to the handler | SDK names nobody can trace | generate from handler |
| Docstring repeating the types | wrong after the first refactor | meaning only, types in hints |
| Documenting a parameter that does not exist | readers code against a phantom | AST check both ways |
| No docstring on a public function | reader guesses the contract | require summary + Args |

---

# 28. CHEAT SHEET

```markdown
# 7. Use SQLite for storage

- Status: Accepted
- Date: 2026-12-21

## Context
## Decision
## Consequences
```

```python
# ADR: heading number, status, three sections
findings = adr_findings(path, text)

# OpenAPI: compare spec and routes in both directions
findings = spec_findings(ROUTES, spec)
spec = spec_from(ROUTES)          # generated specs cannot drift

# docstrings: signature versus prose
findings = docstring_findings(source)   # ast, no dependencies
```

```text
status is a closed set, not a word
decisions are superseded, never edited
the index is generated from the files
a contract check must be symmetric
docstrings carry meaning; type hints carry shape
document, or delete the duplication — never maintain it twice
```

---

# 29. EXERCISES

1. **Write three ADRs** for decisions already made in your project. Give each one honest
   consequences, including a cost.
2. **Supersede one.** Take an old decision, write the replacement, and change the old status.
   Note what the chain now explains that neither file says alone.
3. **Generate your index.** Replace any hand-written ADR list with a script and run it in CI.
4. **Find your drift.** Extract your real routes and compare them to your spec. Count the
   findings in each direction.
5. **Document the invented parameter.** Find a docstring in your code mentioning a parameter that
   no longer exists, and delete or fix the whole section.
6. **Gate it.** Add the docstring check to CI for public functions only, and confirm a deliberately
   undocumented parameter turns the build red.

---

# 30. ASSESSMENT

1. Why is an ADR immutable, and what exactly do you edit when a decision changes?
2. What does a closed status set buy you that free text does not?
3. Why is `## Consequences` the section that makes an ADR worth reading later?
4. Why must the ADR index be generated rather than maintained?
5. Which direction of spec drift is more dangerous for consumers, and why?
6. What breaks in the outside world when `operationId` does not match the handler name?
7. Why is a documented-but-never-implemented path worse than an undocumented implemented one?
8. Which three docstring failure modes does the lab detect, and which is the most expensive?
9. How does the checker avoid demanding `Returns:` from a function that returns nothing?
10. Why do docstrings carry meaning while type hints carry shape — and what goes wrong when they
    are mixed?

---

# 31. WHAT COMES NEXT

Day 21 — **Linux I: files, permissions, pipes, processes.**
Documents are now checkable. Tomorrow moves to the environment they run in: the filesystem and
its permission bits, pipes and redirection, processes and signals — the layer under every command
your README asks a reader to type.

---

# 32. REVISION NOTES + CHECKLIST

## The Rules in Ten Lines

```text
an ADR records one decision, its forces, and what it cost
status is a closed set; decisions are superseded, never edited
the index is generated from the files
a hand-written spec drifts; generate it, then add descriptions
contract checks run in both directions
operationId and status codes are the client's contract
docstrings carry meaning, type hints carry shape
documented parameters must equal real parameters, both ways
a wrong docstring is worse than a missing one
if a document restates the code, compare them mechanically
```

## The Two Questions Before Merging a Document

1. Which claim here will be false first, and what check catches it?
2. Is this a decision, a task, or an explanation — and is it in the right file?

## Checklist

- [ ] Every ADR has a number matching its filename, a valid status, and three sections.
- [ ] At least one ADR records a rejected alternative.
- [ ] The ADR index is generated in CI, not hand-edited.
- [ ] My spec is generated from routes, or checked against them in both directions.
- [ ] `operationId` matches the handler name.
- [ ] Documented response codes match what the handlers return.
- [ ] Every public function has a summary and documented arguments.
- [ ] No docstring documents a parameter that does not exist.
- [ ] `Returns:` and `Raises:` are present exactly when the code does those things.
- [ ] Docstrings do not restate type hints.
- [ ] `python lesson_20.py` exits 0 on my machine.
- [ ] `ruff check` and every earlier lesson script still pass.

---

<div align="center">

# IF A DOCUMENT RESTATES THE CODE, COMPARE THEM.

### Day 20 — ADRs, OpenAPI and Docstrings

*Rot is not prevented by care.
It is prevented by a check that runs without you.*

</div>
