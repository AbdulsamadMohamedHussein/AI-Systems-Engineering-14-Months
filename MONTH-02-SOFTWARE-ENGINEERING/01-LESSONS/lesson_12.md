<div align="center">

<img src="https://img.shields.io/badge/MONTH_02-SOFTWARE_ENGINEERING-2563EB?style=for-the-badge" />

# DAY 12 — STATIC ANALYSIS

### RUFF · MYPY · PRE-COMMIT

<img src="https://img.shields.io/badge/PYTHON-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white" />
<img src="https://img.shields.io/badge/WEEK-02_CLEAN_CODE-2563EB?style=for-the-badge" />
<img src="https://img.shields.io/badge/MONTH-02-DAY_12-16A34A?style=for-the-badge" />

<br>

**MACHINES DECIDE MECHANICS · HUMANS DECIDE MEANING**

*A reviewer reading about an unused import is a reviewer not reading your logic.
Today you stop paying that tax.*

</div>

---

# TABLE OF CONTENTS

1. Learning Objectives
2. Why Gates Exist
3. Three Gates and Their Jurisdiction
4. Ruff: One Tool, Three Jobs
5. Choosing the Rule Set
6. Formatting versus Linting
7. Line Length and Diff Noise
8. Justified Exclusions
9. mypy: Gradual Typing
10. The Strictness Knobs
11. Common mypy Errors and Fixes
12. Type the Boundaries First
13. Third-Party Types
14. pre-commit: What Runs When
15. Hook Order Matters
16. The commit-msg Stage
17. Keeping Hooks Fast
18. Local Must Equal CI
19. EditorConfig
20. The Composition Root of Tooling
21. What Each Gate Must Not Decide
22. When the Gate Is Wrong
23. CI Wiring: The Step That Proves It
24. The Lab You Built
25. What the Gates Found in My Own Code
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

- Explain which class of defect each gate owns, and which it must never judge.
- Configure ruff and mypy in `pyproject.toml` with justified choices.
- Install pre-commit hooks in the right order, including a `commit-msg` hook.
- Keep local checks identical to CI checks, pinned by version.
- Fix a finding, or suppress it with a written reason — never silently.
- Read a red build and know which gate to trust.

---

# 2. WHY GATES EXIST

A pull request review has a limited budget, and it is spent in order of what the reviewer
meets first:

```text
unformatted diff      → 30 seconds of annoyance
unused import         → a comment you must answer
wrong type in a call  → a bug the reviewer must spot by reading signatures
actual design problem → the thing you wanted feedback on
```

Days 02–11 taught you to write the last line. Today moves the first three to a machine so the
human budget goes where only a human can help.

The honest framing: **static analysis does not make code good. It removes the noise that
prevents good review.**

---

# 3. THREE GATES AND THEIR JURISDICTION

| Gate | Owns | Never decides |
|---|---|---|
| `ruff format` | layout: spacing, quotes, wrapping | naming, structure |
| `ruff check` | unused imports, shadowing, simplifications, bug patterns | design, performance |
| `mypy` | type consistency across call boundaries | runtime behaviour, business rules |
| `pre-commit` | running the above before the commit exists | what the code should do |
| `lesson_02.py` | commit message grammar | the code at all |

Two rules follow from the table:

1. **Do not argue with a gate about its jurisdiction.** If ruff reformats your line, the
   answer is "yes". If ruff suggests merging two `if`s, you may disagree — that is a
   readability judgement, and readability is not its job.
2. **Never let a gate decide meaning.** No gate knows your requirements.

---

# 4. RUFF: ONE TOOL, THREE JOBS

Ruff replaces `flake8`, `isort`, `pyupgrade`, `pycodestyle`, and a dozen plugins — one binary,
one config, one CI step:

```toml
[tool.ruff]
line-length = 100
target-version = "py312"

[tool.ruff.lint]
select = ["E", "F", "I", "B", "UP", "SIM", "RUF"]
ignore = ["E501"]
```

| Prefix | Covers |
|---|---|
| `E` / `W` | pycodestyle: whitespace, comparison style |
| `F` | pyflakes: unused imports/variables, undefined names |
| `I` | import sorting |
| `B` | bugbear: mutable defaults, `zip` without `strict`, loop variable capture |
| `UP` | pyupgrade: modern syntax for the target version |
| `SIM` | simplifications: mergeable `if`s, `contextlib.suppress` opportunities |
| `RUF` | ruff-specific: list concatenation, ambiguous unicode |

Speed matters because it changes behaviour: at 10 ms per file, ruff runs on every save; at
10 s, you run it "later", which means never.

---

# 5. CHOOSING THE RULE SET

Start with the rules that catch defects, not taste:

| Rule | Why it earns its place |
|---|---|
| `F` | unused imports and undefined names are always bugs |
| `B` | mutable defaults and `zip` mismatches are real bugs |
| `I` | import order is pure noise in review |
| `UP` | modern syntax shrinks diffs |
| `E` (minus `E501`) | comparison style (`== None`) affects behaviour |
| `SIM` | optional — it suggests, you judge |
| `RUF` | optional — same |

Add a family when you can name the defect it prevents. If you cannot, you are collecting
badges, and every new rule is a new argument in a pull request.

`--select` is a **contract**: raise it in a deliberate commit, never in the middle of a
feature.

---

# 6. FORMATTING VERSUS LINTING

| | `ruff format` | `ruff check` |
|---|---|---|
| Changes code | yes, rewrites | sometimes (`--fix`) |
| Debatable | no | sometimes |
| Stop the commit | no — just stage the result | yes |
| Review value | removes formatting noise | prevents defect classes |

The distinction matters for team peace: formatting is not a discussion, linting can be. A
team that argues about line wraps spends its review budget on nothing.

Rule: formatting is automatic and never mentioned in review.

---

# 7. LINE LENGTH AND DIFF NOISE

`line-length = 100` is a compromise: short enough to read side by side, long enough that
Python signatures survive. The number matters less than the consistency.

Why `E501` (line too long) is often ignored in `select` while the formatter still wraps at
100:

- the formatter already enforces the width for code it can wrap,
- `E501` fires on long strings and URLs that cannot be wrapped,
- blocking a commit on an unbreakable URL is how people learn to hate CI.

Choose one policy and write it down. Ours: the formatter owns width; `E501` is off.

---

# 8. JUSTIFIED EXCLUSIONS

Three forms, in increasing order of suspicion:

```toml
# 1. per-file ignores in config — visible, reviewable
[tool.ruff.lint.per-file-ignores]
"scripts/*.py" = ["T201"]        # scripts print on purpose
```

```python
# 2. inline with a reason
value = compute()  # noqa: E501  (URL cannot be wrapped)
```

```python
# 3. inline without a reason — a smell
value = compute()  # noqa
```

Rules:

- **Always name the code** (`noqa: E501`), never a bare `noqa`.
- **Always write why**, in the same line or the commit message.
- Prefer config-level ignores: they are visible to the whole team in one place.
- If you suppress more than twice in one file, the rule is wrong for that file — use
  `per-file-ignores`.

---

# 9. MYPY: GRADUAL TYPING

mypy on an untyped codebase reports thousands of errors, so nobody runs it. The way in is
**gradual**:

```toml
[tool.mypy]
python_version = "3.12"
warn_unused_ignores = true
warn_redundant_casts = true
check_untyped_defs = true
no_implicit_optional = true
strict_equality = true
files = ["src"]
```

| Setting | What it buys |
|---|---|
| `files = ["src"]` | gates the code you own, not the vendored world |
| `check_untyped_defs` | checks the bodies of unannotated functions too |
| `no_implicit_optional` | `def f(x: int = None)` becomes an error |
| `strict_equality` | `== 0` against `str \| None` is flagged |
| `warn_unused_ignores` | a stale `# type: ignore` is removed |

Do not start with `strict = true` on legacy code: the first run will have 400 errors, the
team will disable the gate, and you will have taught everyone that tools are noise.

Order of adoption: boundaries first (section 12), then internals, then `strict` per-module
(`[[tool.mypy.overrides]]`).

---

# 10. THE STRICTNESS KNOBS

| Knob | Flags | Use when |
|---|---|---|
| `disallow_untyped_defs` | missing annotations | new modules only |
| `disallow_any_explicit` | `Any` in signatures | library code |
| `disallow_untyped_calls` | calling untyped code | after the core is typed |
| `no_implicit_reexport` | sloppy re-exports | package `__init__` files |
| `strict = true` | all of the above | per-module, via overrides |

Per-module strictness is the professional move:

```toml
[[tool.mypy.overrides]]
module = ["src.domain.*"]
strict = true
```

The domain gets the strong guarantee; the glue stays pragmatic.

---

# 11. COMMON MYPY ERRORS AND FIXES

| Error | Real cause | Fix |
|---|---|---|
| `Incompatible types in assignment` | the variable changes type | new name, or a union |
| `Missing return statement` | a path returns `None` | explicit `return None` or raise |
| `Item "None" has no attribute` | the `\| None` you added | guard, or narrow with `if` |
| `Cannot determine type of ...` | unannotated helper | annotate the helper |
| `Unused "type: ignore"` | the error was fixed | delete the comment |
| `Argument has incompatible type "str"; expected "int"` | caller bug, caught before runtime | cast at the boundary with validation |
| `Need type annotation for ...` | empty container | `rows: list[dict] = []` |

If the fix feels ugly, the types are telling you the design is muddled — Day 08 again.

---

# 12. TYPE THE BOUNDARIES FIRST

The order that pays off fastest:

1. **Public functions** of your own modules — that is where mistakes are made.
2. **Data structures** — dataclasses and protocols (Day 11).
3. **I/O results** — what a repository returns, what an API gives you.
4. **Internals** — last, and often unnecessary.

```python
def weekly_total(repo: SessionRepository, start: date) -> int: ...
```

The boundary is where two vocabularies meet, so it is where a type error is most expensive.

---

# 13. THIRD-PARTY TYPES

```toml
[[tool.mypy.overrides]]
module = ["some_vendor.*"]
ignore_missing_imports = true
```

- Prefer packages that ship types (`py.typed`).
- Install `types-*` stubs for popular libraries.
- `ignore_missing_imports` is a **documented** compromise, not a default.
- Never put `# type: ignore` at the top of a file to silence a whole module — fix or isolate.

---

# 14. PRE-COMMIT: WHAT RUNS WHEN

pre-commit runs hooks on **staged files** before the commit object exists:

```yaml
repos:
  - repo: https://github.com/pre-commit/pre-commit-hooks
    rev: v4.6.0
    hooks:
      - id: trailing-whitespace
      - id: end-of-file-fixer
      - id: check-yaml
      - id: check-merge-conflict

  - repo: https://github.com/astral-sh/ruff-pre-commit
    rev: v0.6.9
    hooks:
      - id: ruff-format
      - id: ruff
        args: [--fix]

  - repo: https://github.com/pre-commit/mirrors-mypy
    rev: v1.11.2
    hooks:
      - id: mypy
        args: [--config-file=pyproject.toml]
        files: ^src/

  - repo: local
    hooks:
      - id: commit-message
        name: day 02 commit-message linter
        entry: python MONTH-02-SOFTWARE-ENGINEERING/02-PYTHON-CODE/lesson_02.py
        language: system
        stages: [commit-msg]
```

What each hook is for:

| Hook | Prevents |
|---|---|
| `trailing-whitespace`, `end-of-file-fixer` | diff noise that hides real changes |
| `check-yaml` | a broken workflow file committed |
| `check-merge-conflict` | `<<<<<<<` reaching main |
| `ruff-format` | formatting debates |
| `ruff --fix` | unused imports, shadowing |
| `mypy` | type errors at boundaries |
| `commit-message` | history that cannot be read (Day 02) |

---

# 15. HOOK ORDER MATTERS

The order is not cosmetic:

```text
wrong:  ruff check → ruff format   (formatting changes the file the linter just judged)
right:  ruff-format → ruff check   (lint the final layout)
```

Also, whitespace fixers must run **before** the language tools, or a formatter will
reintroduce something a whitespace hook then complains about.

Today's lab validates exactly this:

```text
HOOK ORDER FOR ONE COMMIT
  trailing-whitespace  strips 2 trailing space(s)
  ruff-format          rewrites layout, then blocks until you stage the result
  ruff                 reports unused import F401, autofix available
  mypy                 type-checks src/ with check_untyped_defs
  commit-message       rejects a message that is not type(scope): subject
```

---

# 16. THE COMMIT-MSG STAGE

A `pre-commit` hook cannot see the message: the message does not exist yet. That is why the
commit-message linter from Day 02 runs at the **`commit-msg` stage**:

```yaml
    stages: [commit-msg]
```

This is the moment the whole chain from Day 02 becomes mechanical: `E011` (bad header),
`E012` (unknown type), `E030` (not imperative) never reach your history because the hook
refuses the commit.

---

# 17. KEEPING HOOKS FAST

| Time | Consequence |
|---|---|
| < 2 s | people keep it installed |
| 2–10 s | tolerable, people start `--no-verify` |
| > 10 s | bypassed within a week |

Techniques:

- Run hooks only on **staged files** (pre-commit's default).
- Keep `mypy` scoped with `files: ^src/`.
- Put slow suites (tests, integration) in CI, not the hook.
- Never run the full test suite in `pre-commit` unless it is under two seconds.

`--no-verify` is a smell, not a workflow: if you need it regularly, the hook is wrong.

---

# 18. LOCAL MUST EQUAL CI

Two versions of a rule means two answers to "is this green?".

- Pin the action/tool versions: `rev: v0.6.9`, `ruff == 0.6.9` in CI.
- Read the config from the same file (`pyproject.toml`) in both places.
- Keep the same `select` list — no "stricter locally" experiments.
- Upgrade deliberately: one commit, one version bump, one green run.

Divergence is how "it passed on my machine" becomes a real sentence.

---

# 19. EDITORCONFIG

```ini
root = true

[*]
charset = utf-8
end_of_line = lf
insert_final_newline = true
trim_trailing_whitespace = true
indent_style = space
indent_size = 4

[*.{{yml,yaml,json,md}}]
indent_size = 2
```

This exists because Windows editors add CRLF and trailing spaces, which then appear as
whole-file diffs. `end_of_line = lf` plus `core.autocrlf` handling (Day 03) removes an entire
category of review noise before any Python tool runs.

---

# 20. THE COMPOSITION ROOT OF TOOLING

All configuration lives in **one** file, `pyproject.toml`, so a reader can answer "what does
this project enforce?" in one place:

```text
pyproject.toml   → ruff, mypy, pytest, build
.pre-commit-config.yaml → when the gates run
.editorconfig    → what the editor does
.github/workflows/ci.yml → what the world sees
```

Four files, four questions, no overlap. Scattered `setup.cfg` + `.flake8` + `mypy.ini` +
`tox.ini` means four places to drift.

---

# 21. WHAT EACH GATE MUST NOT DECIDE

| Gate | Must not |
|---|---|
| `ruff format` | reorder your logic, rename your variables |
| `ruff check --fix` | change behaviour (that is why some fixes are "unsafe") |
| `mypy` | decide whether the type is *right* — only whether it is *consistent* |
| `pre-commit` | be the only place tests run |
| `commit-message` | judge whether the change is good |

`mypy` passing means your annotations agree with each other. It does **not** mean your model
of the world is correct — a `str` typed as a `str` can still be the wrong field.

---

# 22. WHEN THE GATE IS WRONG

Sometimes the tool is wrong, or right but not worth fixing today:

1. **Fix the code** — the default, and usually cheapest.
2. **Suppress narrowly with a reason** — `# noqa: E501  (URL)`.
3. **Config-level ignore for a path** — scripts that print.
4. **Turn the rule off with an ADR** — a decision record, not a shrug.

What you never do: leave a red build, disable the gate globally, or add a bare `# noqa`.
Each of those teaches the next person that the gates are decorative.

---

# 23. CI WIRING: THE STEP THAT PROVES IT

The repo's workflow now runs the gates on every push:

```yaml
      - name: Day 12 ruff gate
        run: |
          python -m pip install --quiet ruff
          python -m ruff check MONTH-02-SOFTWARE-ENGINEERING/02-PYTHON-CODE
      - name: Day 12 config validation
        run: python MONTH-02-SOFTWARE-ENGINEERING/02-PYTHON-CODE/lesson_12.py
```

Two properties worth noticing:

- the CI step **uses the same `pyproject.toml`**, so local and remote cannot drift;
- the config itself is **validated by a script** (today's lab), so a broken `pyproject.toml`
  fails loudly instead of silently disabling rules.

A gate that can be silently disabled is not a gate.

---

# 24. THE LAB YOU BUILT

`lesson_12.py` renders the three config files, validates them, and explains the hook order.

```text
CONFIG VALIDATION
  PASS  ruff, mypy, pre-commit and editorconfig are complete and pinned

HOOK ORDER FOR ONE COMMIT
  trailing-whitespace  strips 2 trailing space(s)
  ruff-format          rewrites layout, then blocks until you stage the result
  ruff                 reports unused import F401, autofix available
  mypy                 type-checks src/ with check_untyped_defs
  commit-message       rejects a message that is not type(scope): subject

WHAT EACH GATE CATCHES (and what it must not)
  gate            catches                                       must not decide
  ruff format     layout, quotes, spacing                      logic, naming
  ruff check      unused imports, shadowing, simplifications   design
  mypy            wrong argument types, unhandled None         runtime behaviour
  pre-commit      runs everything before the commit exists     the commit message
  lesson_02.py    commit message grammar                       code at all
```

The validator checks what a reviewer would check by hand: required keys, `target-version`
matching the CI interpreter, import sorting enabled, `ruff-format` declared **before**
`ruff`, the commit-msg stage present, hooks pinned to a tag rather than a branch, and the
editorconfig essentials.

```bash
python lesson_12.py               # validate
python lesson_12.py --render      # print the configs
python lesson_12.py --write .     # write them into the repo
```

---

# 25. WHAT THE GATES FOUND IN MY OWN CODE

I did not take the config on faith. I installed ruff 0.17.8, ran it against the twelve lesson
files, and it found **thirteen** real findings — seven on the first pass, six more once the
project config enabled `SIM` and `RUF`:

| Code | File | Finding | Fix |
|---|---|---|---|
| `I001` | `lesson_01.py`, `lesson_09.py` | unsorted import block | `ruff --fix` |
| `E731` | `lesson_05.py`, `lesson_06.py` | `run = lambda ...` | converted to `def run(...)` |
| `B905` | `lesson_07/08/10.py` | `zip()` without `strict=` | added `strict=true/false` explicitly |
| `SIM105` | `lesson_02.py` | `try/except OSError: pass` | `contextlib.suppress(OSError)` |
| `RUF005` | `lesson_06.py` | list concatenation | `[*problems, "..."]` |
| `SIM102` | `lesson_07.py`, `lesson_09.py` | nested `if` | merged conditions |

Final state:

```text
$ python -m ruff check MONTH-02-SOFTWARE-ENGINEERING/02-PYTHON-CODE
All checks passed!

$ for n in 5 6 7 8 9 10 11 12; do python lesson_$n.py; done
lesson_5=0 lesson_6=0 … lesson_12=0
```

Two lessons from that exercise, both worth more than the config:

1. **Every "unsafe" fix was genuinely unsafe here.** Ruff offered to rewrite `zip(...)` with
   `strict=False` automatically, but the right answer in two files was `strict=True` —
   the tool proposed, the designer decided.
2. **Gates find real things.** `E731` in two files I had reviewed and believed clean. That is
   the argument for gates in one sentence.

---

# 26. ANTI-PATTERNS

| Anti-pattern | Cost | Fix |
|---|---|---|
| `strict = true` on day one | 400 errors, gate disabled | gradual adoption |
| Bare `# noqa` | hidden, unexplained suppression | name the code and the reason |
| Different rules locally and in CI | "passed on my machine" | one config, pinned versions |
| Hooks that take 30 s | `--no-verify` culture | staged files, scoped mypy |
| Formatter after linter | lint judges stale layout | format first |
| Formatting debates in review | wasted review budget | formatter decides, nobody else |
| `mypy` with `ignore_errors = true` | green badge, no gate | fix, or scope down honestly |
| `check-yaml` missing | broken workflow committed | include the basic hooks |

---

# 27. CHEAT SHEET

```toml
# pyproject.toml
[tool.ruff]
line-length = 100
target-version = "py312"

[tool.ruff.lint]
select = ["E", "F", "I", "B", "UP", "SIM", "RUF"]
ignore = ["E501"]

[tool.mypy]
check_untyped_defs = true
no_implicit_optional = true
strict_equality = true
files = ["src"]
```

```bash
python -m pip install ruff pre-commit
python -m ruff check .            # lint
python -m ruff format .           # format
pre-commit install               # commit stage
pre-commit install --hook-type commit-msg
pre-commit run --all-files       # first full pass
```

```text
order: whitespace → format → lint → types → tests → commit message
rule:  fix, or suppress with a named code and a reason
rule:  local config == CI config, same pinned versions
```

---

# 28. EXERCISES

1. **Run the gate.** Install ruff, run `ruff check` on your capstone, and count the findings
   per code. Fix the `F` and `B` ones first.
2. **Justify the select list.** For each family you enabled, write one defect it prevented in
   your own code. Remove any family you cannot justify.
3. **mypy on boundaries.** Annotate only the public functions of one module and run mypy with
   `check_untyped_defs = true`. Fix what it finds.
4. **Hook order.** Install pre-commit, then deliberately swap `ruff` before `ruff-format` and
   observe what happens to a badly formatted file.
5. **Commit-msg gate.** Install the Day 02 linter at `commit-msg` and try to commit
   `"update stuff"`. Capture the rejection.
6. **Version pin.** Check whether your CI and local hook versions match; record the
   difference if they do not.

---

# 29. ASSESSMENT

1. Name the jurisdiction of ruff, mypy and the commit-msg hook in one line each.
2. Why is `E501` commonly ignored while `line-length` is still set?
3. What is the difference between a safe and an unsafe autofix, with an example?
4. Why must `ruff-format` run before `ruff`?
5. Why does the commit-message linter need a different pre-commit stage?
6. What does `check_untyped_defs` actually check?
7. Why is `strict = true` a bad starting point on legacy code?
8. What makes a gate silently ineffective, and how does today's lab prevent it?

---

# 30. WHAT COMES NEXT

Day 13 — **Testing strategy: unit, integration, contract and end-to-end.**
Week 3 begins with the question the gates cannot answer: what should be tested, at which
level, and how many tests are enough. The linter proves the code is consistent; only tests
prove it is correct.

---

# 31. REVISION NOTES

## The Rules in Nine Lines

```text
gates remove noise so review can discuss meaning
ruff owns mechanics, mypy owns consistency, the hook owns the message
select rules you can justify with a defect
formatting is automatic and never debated
suppress narrowly, with a named code and a reason
start mypy gradual: boundaries, then internals, then strict per module
hook order: whitespace → format → lint → types
keep hooks under two seconds
local config and CI config must be the same file and the same versions
```

## The Two Questions Before Adding a Rule

1. Which defect in my code would this have caught?
2. Who fixes the findings, and when — hook, CI, or a human?

---

# 32. COMPLETION CHECKLIST

- [ ] `pyproject.toml` holds the ruff and mypy configuration, and I can justify each family.
- [ ] `.pre-commit-config.yaml` runs whitespace, format, lint, types and commit-msg in order.
- [ ] Hooks are pinned to tags, not branches.
- [ ] `.editorconfig` fixes line endings before any Python tool runs.
- [ ] `ruff check` passes on my code with zero findings.
- [ ] I fixed at least one real finding the gate caught in code I believed was clean.
- [ ] No bare `# noqa` exists in my code; every suppression names a code and a reason.
- [ ] CI runs the same gate, reading the same config file.
- [ ] `python lesson_12.py` exits 0 on my machine.
- [ ] All earlier lesson scripts still exit 0 after the tooling changes.

---

<div align="center">

# MACHINES DECIDE MECHANICS. HUMANS DECIDE MEANING.

### Day 12 — Static Analysis

*A gate nobody can switch off silently
is worth more than ten rules nobody reads.*

</div>
