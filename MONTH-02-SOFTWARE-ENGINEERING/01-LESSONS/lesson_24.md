<div align="center">

<img src="https://img.shields.io/badge/MONTH_02-SOFTWARE_ENGINEERING-2563EB?style=for-the-badge" />

# DAY 24 — TASK AUTOMATION

### MAKEFILES · TIMESTAMPS · PHONY TARGETS · GIT HOOKS

<img src="https://img.shields.io/badge/MAKE-GRAPH-6D8086?style=for-the-badge" />
<img src="https://img.shields.io/badge/WEEK-04_DOCS_TOOLING-F59E0B?style=for-the-badge" />
<img src="https://img.shields.io/badge/MONTH-02-DAY_24-16A34A?style=for-the-badge" />

<br>

**1 PARSED GRAPH · 3 BUILDS · 1 REBUILD · 2 HOOK VERDICTS**

*A Makefile is a graph. A hook is the same command, earlier.*

</div>

---

# TABLE OF CONTENTS

1. Learning Objectives
2. Why Automate the Commands You Already Know
3. A Makefile Is a Graph
4. Targets, Prerequisites, Recipes
5. The Tab
6. `.PHONY`
7. `.DEFAULT_GOAL`
8. Variables: `=`, `:=`, `?=`
9. What Actually Triggers a Rebuild
10. The Measured Build
11. Phony Versus File Targets
12. Missing Intermediate Files
13. `make -C` and Recursive Make
14. Silent Recipes and `@`
15. Each Recipe Line Is Its Own Shell
16. make, just, task, or a Script
17. Hooks: The Same Command, Earlier
18. Framework or Hand-Rolled
19. What a Hook Must Never Do
20. Hooks Are Not a Gate
21. Bypassing a Hook
22. The Hook That Runs What CI Runs
23. The Latency Budget
24. Windows Notes
25. Makefile Hygiene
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

- Read a Makefile as a dependency graph and predict the order of execution.
- Explain exactly why a second `make` does nothing, and what makes it rebuild.
- Write a self-documenting Makefile that a newcomer can use without reading it.
- Write a git hook that runs the same commands CI runs, inside a latency budget.
- Argue why a hook is a convenience and CI is the gate — not the other way round.

---

# 2. WHY AUTOMATE THE COMMANDS YOU ALREADY KNOW

By now this project has five commands nobody can remember exactly:

```bash
python -m pytest --cov=src --cov-branch
python -m ruff check .
python -m mypy src
python -m compileall -q src
python -m src.app
```

Automation is not about laziness. It buys four specific things:

1. **One spelling.** Everyone runs the same flags, so "works on my machine" shrinks to "works".
2. **Discoverability.** `make` with no arguments lists what is available — better than a wiki page
   that was last edited in March.
3. **Ordering.** The dependency graph encodes what must happen before what, so CI cannot skip a
   step by being edited by hand.
4. **Speed.** Timestamps mean the second `make` does nothing, which makes it cheap enough to run
   on every save.

---

# 3. A MAKEFILE IS A GRAPH

```make
all: lint test
lint:
	python -m ruff check .
test: build/app.out
	@echo "tests passed"
build/app.out: src/app.py
	@mkdir -p build && cp src/app.py build/app.out
```

```text
        all
       /     \
    lint     test
               |
        build/app.out
               |
         src/app.py
```

`make` walks this depth-first, left to right, and runs each recipe once. That is the entire
algorithm; everything else is syntax.

Consequences you can predict from the graph alone:

- changing `src/app.py` rebuilds `build/app.out`, then `test`, then `all`;
- `lint` runs before `test` because it is listed first;
- running `make test` skips `lint` entirely;
- adding a prerequisite to `test` inserts it into the path.

---

# 4. TARGETS, PREREQUISITES, RECIPES

```make
target: prerequisite1 prerequisite2
	recipe line 1
	recipe line 2
```

Three things people get wrong:

- **the target may be a file or a name.** If a file with that name exists, `make` compares
  timestamps; if not, it always runs (which is why `.PHONY` exists).
- **recipes run only if a prerequisite is newer.** This is the caching mechanism, and it is the
  reason a build tool is worth having.
- **a target with no recipe is a grouping node.** `all:` is exactly that: a name for "everything".

---

# 5. THE TAB

```text
  line 2: recipe indented with spaces; make requires a tab
```

A recipe line **must** start with a tab character. Not four spaces, not two — a tab, `\t`, `0x09`.
This is the single most common reason a Makefile fails on someone else's machine, because their
editor converted tabs to spaces on save.

Three defences:

- `.editorconfig` with `[Makefile] indent_style = tab` (Day 12's file, one more section);
- a lint step that catches spaces in recipes (this lab's);
- never paste recipe lines from a web page without checking.

The historical reason (make predates consistent indentation conventions) is not interesting. The
practical rule is: **tabs in Makefiles, spaces everywhere else, enforced by config.**

---

# 6. `.PHONY`

```make
.PHONY: all lint test clean
```

`.PHONY` says "this target is a name, not a file". Without it:

- a directory or file called `test` makes `make test` report "up to date" and do nothing;
- a file called `clean` means `make clean` never cleans;
- `make` may skip a target the developer expected to run.

The lab flags exactly this:

```text
  no .PHONY: `clean` and `test` break when a file of that name exists
  `test` is a target but is not declared .PHONY
  `lint` is a target but is not declared .PHONY
```

The rule: **declare every target that does not produce a file of the same name.** If you are
unsure, you are not producing the file — declare it.

---

# 7. `.DEFAULT_GOAL`

```make
.DEFAULT_GOAL := all
```

Without it, `make` runs the first target in the file. That works until someone adds a target above
`all` — a `help`, a `venv`, a `fmt` — and now `make` does something unexpected for everyone.

Explicit is better, and the same line makes the file self-documenting:

```make
.DEFAULT_GOAL := help
help:
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  %-12s %s\n", $$1, $$2}'
```

`make` alone then prints the menu, which is the cheapest documentation a project can have
(Day 19's discoverability argument, made executable).

---

# 8. VARIABLES: `=`, `:=`, `?=`

| Form | Evaluation | Use |
|---|---|---|
| `PY = python` | recursive, expanded at use | late binding, rare |
| `PY := python` | immediate, expanded now | the default choice |
| `PY ?= python` | set only if undefined | letting the environment or CLI override |

The pattern that makes a Makefile portable:

```make
PY ?= python
```

Then `make PY=python3.12 test`, or an exported `PY`, overrides it without editing the file — which
is what Day 22's "config resolution order" called an explicit argument winning over a default.

`$(...)` is a reference; an undefined reference expands to nothing, silently. That silence is why
the lab flags it:

```text
  $(UNDEFINED) is used but never defined
```

`make` will not tell you. A lint step will.

---

# 9. WHAT ACTUALLY TRIGGERS A REBUILD

A file target rebuilds when **any prerequisite is newer than the target**, compared by
modification time. Nothing else:

- editing content without saving (no mtime change) → no rebuild;
- `touch` with no content change → rebuild;
- a prerequisite that does not exist → `make` tries to build it, or fails with "no rule";
- clock skew between machines → "up to date" lies (a real problem on shared filesystems).

That is the whole model, and it explains the classic mysteries:

| Symptom | Cause |
|---|---|
| "nothing to do" after you changed a file | the file is not a prerequisite of the target |
| rebuilds every time | the target file is never created, and it is not `.PHONY` |
| half the project rebuilds | a generated file is a prerequisite of everything |

---

# 10. THE MEASURED BUILD

First run of `make all`:

```text
  [lint] python lint.py  ->  (silent)
  [build/app.out] mkdir -p build  ->  (silent)
  [build/app.out] cp src/app.py build/app.out  ->  (silent)
  [test] echo "tests passed"  ->  tests passed
  [all] phony, no recipe  ->  (silent)
```

Second run, nothing changed:

```text
  [lint] python lint.py  ->  (silent)
  [build/app.out] up to date  ->  (silent)
  [test] echo "tests passed"  ->  tests passed
```

Three facts in two tables:

1. **the graph order was respected** — `lint` first, then the file target, then `test`;
2. **the file target was skipped** because `build/app.out` is newer than `src/app.py`;
3. **the phony targets ran again** because "up to date" is meaningless for a name.

Third run, after editing `src/app.py`: `build/app.out` rebuilt, `test` ran again, and the artifact
matches the new source. That is the whole value proposition of a build tool, in one measurement.

---

# 11. PHONY VERSUS FILE TARGETS

| | Phony | File |
|---|---|---|
| Meaning | a name for an action | an artefact |
| Skipped when up to date | never | yes |
| Example | `test`, `lint`, `clean`, `help` | `build/app.out`, `dist/x.whl` |
| Wrong declaration | a file target declared phony → rebuilds every time | a phony target not declared → silently skipped |

Both mistakes are common and both are invisible until a stale artefact ships. The check is
mechanical: **does the recipe write a file named like the target?** If yes, it is a file target.
If no, declare it `.PHONY`.

---

# 12. MISSING INTERMEDIATE FILES

`build/app.out: src/app.py` fails if `build/` does not exist, because `cp` cannot create the
directory. Two solutions:

```make
build/app.out: src/app.py
	@mkdir -p build
	@cp src/app.py build/app.out
```

or an order-only prerequisite:

```make
build/app.out: src/app.py | build
build:
	mkdir -p build
```

The `|` means "build this first, but do not rebuild me because it changed" — the distinction
between *must exist* and *is an input*. That single character prevents a class of
rebuild-everything bugs.

---

# 13. `make -C` AND RECURSIVE MAKE

```make
# wrong
subsystem:
	cd lib && make

# right
subsystem:
	$(MAKE) -C lib
```

Three reasons `$(MAKE) -C` is the correct form:

- `$(MAKE)` propagates flags (`-n`, `-j`, `-k`) to the child, so `make -n` actually previews;
- `cd x && make` leaves the wrong directory in the error message, confusing every reader;
- job control (`-j`) cannot coordinate nested invocations that are not via `$(MAKE)`.

The lab flags both forms. Recursive make has known limitations at scale (it hides the global
dependency graph), which is why large builds move to Bazel or Ninja — but for a project this size,
`$(MAKE) -C` is correct and sufficient.

---

# 14. SILENT RECIPES AND `@`

```make
test:
	@echo "tests passed"
```

`@` suppresses echoing the command, not its output. Use it when the command is noise and the
output is the information.

The failure mode: `@` on everything, so the build log shows results with no idea what produced
them. The rule used here: **`@` on echo/mkdir/cp; no `@` on anything a reader might need to
reproduce.**

Related: `make -n` prints without executing, which is the fastest way to check a new target.

---

# 15. EACH RECIPE LINE IS ITS OWN SHELL

```make
bad:
	cd build
	python build.py     # still in the original directory!
```

Every recipe line runs in a **separate shell**, so `cd` does not persist. Two consequences:

- chain with `&&` when a line depends on the previous one: `cd build && python build.py`;
- `set -e` inside a recipe line does not affect the next line, and **a failing line does stop
  make** (each line's exit status is checked), which is why recipes are safer than scripts
  without `set -e`.

This is also where Day 22 meets Day 24: the shell you write in a recipe is `sh`, with no
`pipefail`, so a pipeline that fails in the middle still looks successful unless you write
`bash -o pipefail -c '...'` explicitly.

---

# 16. MAKE, JUST, TASK, OR A SCRIPT

| Tool | Strength | Weakness |
|---|---|---|
| `make` | everywhere, timestamps, graph | tabs, cryptic errors, shell quirks |
| `just` | better syntax, no tabs, arguments | extra install |
| `task` (Taskfile) | YAML, cross-platform | YAML, extra install |
| a `scripts/` folder | no dependency at all | no graph, no timestamps, no menu |

Recommendation for this course: **`make` when a build graph matters, a `scripts/` folder when it
does not.** A `Makefile` with three targets and no file prerequisites is a menu, and that is a
legitimate use — but then say so, and keep it under twenty lines.

---

# 17. HOOKS: THE SAME COMMAND, EARLIER

A git hook runs a script at a lifecycle point: `pre-commit`, `commit-msg`, `pre-push`. The point
of `pre-commit` is not extra checking — it is **the same checking, sooner**:

```text
  a clean change:      exit 0 (0 = allowed)
  a print() in src/:   exit 1 (1 = blocked)
```

The economics are simple: a lint error costs ten seconds before the commit and ten minutes after
CI fails, because now it is a pushed commit, a red build, a notification, and a fix-up commit. The
hook does not find new problems; it moves the discovery earlier, where it is cheap.

---

# 18. FRAMEWORK OR HAND-ROLLED

| | `pre-commit` (the framework) | hand-rolled `.git/hooks/pre-commit` |
|---|---|---|
| Install | `pre-commit install` | write the file yourself |
| Sharing | config committed, everyone gets it | each clone must copy it |
| Versions | pinned per hook | yours to manage |
| Speed | caches environments | whatever you wrote |
| Escape hatch | `SKIP=hook git commit` | `--no-verify` |

The framework's real advantage is that `.pre-commit-config.yaml` is **committed**, so a new clone
gets the same hooks (Day 12 configured exactly this). A hand-rolled hook lives in `.git/hooks/`,
which is not versioned — so it silently differs on every machine.

The lab hand-rolls one for the same reason every other lab hand-rolls: so you can see the
mechanism before adopting the wrapper.

---

# 19. WHAT A HOOK MUST NEVER DO

| Never | Why |
|---|---|
| take more than a few seconds | people will disable it |
| require the network | commits on a train will fail |
| modify staged files | the diff you reviewed is not the diff you commit |
| run the full test suite | that is CI's job, and it makes commits unbearable |
| print nothing on failure | a silent block is indistinguishable from a broken repo |

The last one is the most important. A hook that fails must say **which file, which line, which
rule** — the same standard as Day 18's gate reasons.

---

# 20. HOOKS ARE NOT A GATE

```text
local hook  →  fast, optional, bypassable, inconsistent between machines
CI gate     →  slow, mandatory, identical for everyone, the actual authority
```

A hook you can bypass with `--no-verify` cannot be the thing that protects `main`. It is a
convenience that reduces wasted pushes. The authority is the gate (Day 18), and the hook exists to
keep the gate green.

Said the other way: **CI must not depend on hooks having run.** Any check that matters is a CI
check; the hook is the same check, earlier, as a courtesy.

---

# 21. BYPASSING A HOOK

```bash
git commit --no-verify -m "wip"
```

This is legitimate in exactly three cases:

- a work-in-progress commit you will squash before pushing;
- an emergency revert where the hook itself is what is broken;
- a commit that intentionally changes a file the hook formats (and would loop).

It is illegitimate as a habit, and the diagnosis is usually that the hook is too slow or too noisy
(§19, §23). If people routinely bypass, the hook is the problem.

The gate still catches everything, which is precisely why bypassing is survivable.

---

# 22. THE HOOK THAT RUNS WHAT CI RUNS

The rule that keeps hooks honest:

> **A hook may only call commands that CI also calls.**

```bash
#!/usr/bin/env bash
set -euo pipefail
python lint.py
python -m pytest -q
```

Why: a hook with its own private rules creates two definitions of "correct", and the developer
learns the wrong one — green locally, red in CI, every time. Sharing the commands (a `make lint`
target, ideally) means one definition with two entry points.

This is the same argument as Day 18's gate and Day 23's lock: **one source of truth, checked in
two places.**

---

# 23. THE LATENCY BUDGET

A pre-commit hook should finish in about **two seconds** for a small change, and never more than
ten. The budget forces the right design:

| Inside the hook | Outside (CI) |
|---|---|
| formatting on changed files | full lint run |
| lint on changed files | full test suite |
| a smoke test | integration and e2e |
| commit-message check (Day 2) | mutation and coverage gates |

The technique: **run on changed files only.** `git diff --cached --name-only` gives the list, and
linters accept it directly. The lab's hook lints `src/` because the project is three files; at
scale it takes the staged list.

---

# 24. WINDOWS NOTES

Practical differences this course has hit repeatedly:

| Concept | Linux/macOS | Windows |
|---|---|---|
| `make` | usually installed | often absent; `choco install make` or WSL |
| `bash` on PATH | real bash | the WSL stub, which fails |
| hook scripts | `chmod +x` | git runs them if there is a shebang |
| tabs | enforced by `.editorconfig` | editors convert to spaces more eagerly |
| path separators in recipes | `/` | `/` works in Git Bash, `\` does not |

The lab discovers bash by **probing** rather than by `shutil.which`, exactly because of the WSL
stub — and it says `MAKE: not installed (this lab implements the semantics)` rather than pretending
it ran `make`.

---

# 25. MAKEFILE HYGIENE

```make
.DEFAULT_GOAL := help
.PHONY: help all lint test clean

PY ?= python

help:            ## show this help
	@grep -E '^[a-zA-Z_-]+:.*?## ' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  %-10s %s\n", $$1, $$2}'

all: lint test   ## everything CI runs

lint:            ## ruff, mypy, compileall
	$(PY) -m ruff check .
	$(PY) -m mypy src

test:            ## the test suite
	$(PY) -m pytest -q

clean:           ## remove build artefacts
	rm -rf build .pytest_cache .ruff_cache
```

Five properties: an explicit default goal, every target phony, a `PY ?=` override, one-line help
comments, and `all` mirroring CI exactly.

---

# 26. THE LAB YOU RAN

`lesson_24.py` parses a Makefile into a graph, lints it, executes it with real timestamps, and runs
a pre-commit hook against a clean and a dirty tree. It implements the make semantics rather than
calling `make`, so it works where make is absent.

```text
HOST: nt  (python 3.14.7)
MAKE: not installed (this lab implements the semantics)
BASH: C:\Program Files\Git\bin\bash.exe

LINT
  line 2: recipe indented with spaces; make requires a tab
  no .PHONY: `clean` and `test` break when a file of that name exists
  `test` is a target but is not declared .PHONY
  `lint` is a target but is not declared .PHONY
  no .DEFAULT_GOAL: `make` runs whatever comes first
  $(UNDEFINED) is used but never defined
  the good Makefile has 0 findings

FIRST BUILD: make all
  [lint] python lint.py  ->  (silent)
  [build/app.out] mkdir -p build  ->  (silent)
  [build/app.out] cp src/app.py build/app.out  ->  (silent)
  [test] echo "tests passed"  ->  tests passed

SECOND BUILD, NOTHING CHANGED
  [lint] python lint.py  ->  (silent)
  [build/app.out] up to date  ->  (silent)
  [test] echo "tests passed"  ->  tests passed

THIRD BUILD, src/app.py EDITED
  build/app.out rebuilt: True

PRE-COMMIT HOOK
  a clean change:      exit 0 (0 = allowed)
  a print() in src/:   exit 1 (1 = blocked)

14/14 automation checks passed
```

**Two defects found while writing it:**

1. **`shutil.which("bash")` returned the WSL stub** (`C:\Windows\system32\bash.exe`), which fails
   with `execvpe(/bin/bash)`. Every recipe returned non-zero and the build failed on `lint` — with
   an error message that looked like a lint failure. Day 22 already taught me to probe rather than
   trust the path; I trusted it anyway, and the fix is the same `find_bash()` probe. The lesson is
   not the function, it is that **a default that looks like a working tool is the most expensive
   kind of default.**
2. **My assertion counted targets, not recipe lines.** `build/app.out` has two recipe lines
   (`mkdir`, `cp`), so "every target ran once" was false while the build was perfectly correct.
   The check now asserts that no *(target, command)* pair repeats — which is what "ran once"
   actually means in a dependency graph.

---

# 27. ANTI-PATTERNS

| Anti-pattern | Cost | Fix |
|---|---|---|
| spaces in recipes | "missing separator" on other machines | tabs, enforced by `.editorconfig` |
| no `.PHONY` | `make test` silently does nothing | declare every non-file target |
| no `.DEFAULT_GOAL` | `make` runs whatever is first | set it explicitly |
| recipes that change directory | wrong directory, confusing errors | `$(MAKE) -C dir` |
| `cd x && make` | flags and job control lost | `$(MAKE) -C x` |
| undefined variables | expand to nothing, silently | lint for references |
| `@` on everything | unreproducible logs | `@` on echo/mkdir only |
| a file target not writing its file | rebuilds forever | write it, or mark phony |
| `| build` missing for output dirs | `cp: no such directory` | order-only prerequisite |
| hook that runs the full suite | everyone uses `--no-verify` | changed files only, 2 seconds |
| hook that modifies staged files | you commit a diff you never saw | format before staging |
| hook as the gate | one `--no-verify` defeats it | CI gate; hook is a courtesy |
| hook with private rules | two definitions of correct | call the same commands CI calls |

---

# 28. CHEAT SHEET

```make
.DEFAULT_GOAL := help
.PHONY: help all lint test clean

PY ?= python

help:            ## show this help
	@grep -E '^[a-zA-Z_-]+:.*?## ' $(MAKEFILE_LIST) | cut -d: -f1 | sort

all: lint test   ## what CI runs

lint:
	$(PY) -m ruff check .

test: build/app.out
	$(PY) -m pytest -q

build/app.out: src/app.py | build
	cp src/app.py $@

build:
	mkdir -p build
```

```bash
make -n            # preview without running
make -j4           # parallel where the graph allows
make PY=python3.12 test
make -C subdir     # never `cd x && make`
```

```bash
# the hook, and how it is bypassed
.pre-commit-config.yaml   → committed, shared, pinned
git commit --no-verify    → for WIP only, never as a habit
```

```text
a make target below the first = "up to date"; .PHONY fixes it
timestamps are the cache: newer prerequisite, rebuild
each recipe line is its own shell
the hook runs the same commands CI runs, on changed files, in two seconds
hooks are a courtesy; CI is the authority
```

---

# 29. EXERCISES

1. **Predict, then run.** Given a Makefile, write the execution order before running `make -n`.
   Compare. Repeat until you are always right.
2. **Break `.PHONY`.** Create a file named `test`, then run `make test` with and without the
   `.PHONY` declaration. Record both behaviours.
3. **Add a `help` target** to a project so `make` with no arguments prints a menu. Show it to
   someone who has never seen the repo.
4. **Time the hook.** Measure your pre-commit hook on a one-file change, then on a ten-file
   change. Get both under two seconds using `git diff --cached --name-only`.
5. **Unify the commands.** Make the hook call `make lint` and `make test` so CI and the hook cannot
   drift. Then break a rule and confirm both go red.
6. **Find the rebuild bug.** In a project of yours, find a target that rebuilds every time and
   explain why from the timestamp rule.

---

# 30. ASSESSMENT

1. What makes `make` skip a target, and what are the two ways that decision goes wrong?
2. Why does `make test` do nothing when a file named `test` exists?
3. What is the difference between `.PHONY` on a file target and a phony target without it?
4. What does `| build` mean, and what bug does it prevent?
5. Why is `$(MAKE) -C lib` preferred over `cd lib && make`?
6. Why does `cd build` not affect the next recipe line, and how do you chain them?
7. What should a pre-commit hook never do, and why is "print nothing on failure" on the list?
8. Why must a hook only call commands that CI also calls?
9. Why is a hook not a gate? What is the actual gate?
10. Where does the two-second hook budget come from, and what design does it force?

---

# 31. WHAT COMES NEXT

Week 4 is complete: documentation, the Linux layer, shell discipline, reproducible environments,
and now automation. The repository can be started, tested, gated, containerised and driven by one
command.

Day 25 opens **Week 5 — SQL depth and release**: relational design and normalisation. The Study
Tracker gets a schema someone else can read: keys, constraints, the three normal forms, and the
denormalisations you will be asked to justify.

---

# 32. REVISION NOTES + CHECKLIST

## The Rules in Ten Lines

```text
a Makefile is a graph: targets, prerequisites, recipes
tabs in recipes, spaces everywhere else, enforced by config
every non-file target is .PHONY, and .DEFAULT_GOAL is explicit
timestamps are the cache; newer prerequisite means rebuild
each recipe line is its own shell; chain with &&
`$(MAKE) -C`, never `cd x && make`
the hook runs what CI runs, on changed files, in about two seconds
a hook you can bypass is a convenience, never the gate
a hook that fails silently is worse than no hook
one definition of correct, with two entry points
```

## The Two Questions Before Committing a Makefile

1. Will `make` alone do the right thing on a fresh clone, with no arguments?
2. If I edit one source file, which steps does this file think must re-run?

## Checklist

- [ ] `.DEFAULT_GOAL` is set, and `make` with no arguments is useful.
- [ ] Every non-file target is in `.PHONY`.
- [ ] Recipes use tabs, and `.editorconfig` enforces it.
- [ ] `PY ?=` (or equivalent) lets the interpreter be overridden.
- [ ] No undefined variables; a lint step checks.
- [ ] File targets write their file, or are declared phony.
- [ ] Output directories are order-only prerequisites.
- [ ] `all` mirrors exactly what CI runs.
- [ ] The hook finishes in about two seconds on a small change.
- [ ] The hook calls the same commands as CI, not its own rules.
- [ ] `python lesson_24.py` exits 0 on my machine.
- [ ] `ruff check` and every earlier lesson script still pass.

---

<div align="center">

# ONE COMMAND. ONE DEFINITION. TWO ENTRY POINTS.

### Day 24 — Task Automation

*A Makefile is a graph.
A hook is the same command, earlier.*

</div>
