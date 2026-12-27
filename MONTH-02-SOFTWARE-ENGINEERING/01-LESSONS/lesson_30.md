<div align="center">

<img src="https://img.shields.io/badge/MONTH_02-SOFTWARE_ENGINEERING-2563EB?style=for-the-badge" />

# DAY 30 — RELEASE v1.0.0

### THE AUDIT · THE CHANGELOG · THE FINAL ASSESSMENT

<img src="https://img.shields.io/badge/RELEASE-v1.0.0-0F172A?style=for-the-badge" />
<img src="https://img.shields.io/badge/WEEK-05_SQL_RELEASE-003B57?style=for-the-badge" />
<img src="https://img.shields.io/badge/MONTH-02-DAY_30-16A34A?style=for-the-badge" />

<br>

**30 LESSONS · 30 SCRIPTS · 6 GATES · 29 CAPABILITIES · 1 TAG**

*A release is a claim.
This one is a program that checks its own claims.*

</div>

---

# TABLE OF CONTENTS

1. Learning Objectives
2. What a Release Actually Is
3. Semantic Versioning
4. Why 1.0.0 and Not 0.30
5. The Release Checklist
6. The Definition of Done, Per Day
7. The Audit as Code
8. The Manifest
9. Compilation and Lint Gates
10. History Hygiene
11. A Changelog Written From History
12. Keep a Changelog Format
13. Annotated Tags
14. What the Tag Points At
15. Reproducing the Release
16. Versions in Code
17. Release Notes for Humans
18. The Final Assessment
19. How the Assessment Is Scored
20. What This Month Did Not Cover
21. Honest Weaknesses
22. The Capstone Then and Now
23. The Month in Numbers
24. What to Carry Forward
25. What to Leave Behind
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

- Explain what a tag promises and what it does not.
- Choose a version number with SemVer's rules rather than by feel.
- Generate a changelog from the real history, and prove it matches.
- Write an audit that checks a repository's claims instead of trusting them.
- Score your own month against artefacts rather than against feelings.

---

# 2. WHAT A RELEASE ACTUALLY IS

A release is **a named moment in history that someone else can check out, build and run**.

Four words there are doing the work:

| Word | Means | Fails when |
|---|---|---|
| named | a tag, a version | "the version from last Tuesday" |
| moment | an immutable commit | a branch that keeps moving |
| someone else | reproducible on another machine | "works on my laptop" |
| run | the artefacts execute | a README nobody executed |

Note what a release is *not*: a zip file, a deployment, an announcement. Those follow from the tag.
The tag is the claim; everything else is a consequence.

---

# 3. SEMANTIC VERSIONING

`MAJOR.MINOR.PATCH`, and the rules that make the number meaningful:

| Change | Version | Meaning for the user |
|---|---|---|
| incompatible API change | `2.0.0` | upgrade deliberately, read the notes |
| a new feature, compatible | `1.3.0` | upgrade and use it if you want |
| a fix, compatible | `1.3.1` | upgrade without thinking |

The rule for `0.x`: **anything may change at any time**. That is not a promise of instability, it is
a statement that the author has not committed to compatibility.

Applied honestly, SemVer is a **customer-facing contract**, not a decoration. Which is why
`MAJOR` must change when you rename a column, remove an endpoint or change a return type — the three
things that break callers silently.

---

# 4. WHY 1.0.0 AND NOT 0.30

Three reasons, in order of weight:

1. **The contract is stated.** Version 1.0.0 says: this is the shape, and future changes follow
   SemVer. Teaching material deserves that promise, because readers build on it.
2. **The month is a unit of the programme.** Month 01 taught building; Month 02 taught being
   trusted with it. The 1.0 here is the second event, and numbering it `0.30` would hide that.
3. **It is checkable.** `v1.0.0` is a tag that resolves to a commit where thirty scripts exit 0.
   A version nobody can verify is a slogan.

What would make it a lie: a lesson whose script fails, a README whose commands do not run, a claim
of "tested" with no test. Hence today's audit.

---

# 5. THE RELEASE CHECKLIST

```text
[ ] every day's deliverable exists and is substantive
[ ] every script runs, and exits 0
[ ] the lint gate passes
[ ] the history follows the convention the repository claims
[ ] the changelog was generated, not remembered
[ ] the README's commands have been executed
[ ] CI is green on the release commit
[ ] the tag is annotated, and points at that commit
[ ] the tag is pushed
```

Nine items, and the last one is the one people forget: **a tag that exists only on your machine is
not a release.** `git push origin v1.0.0` is part of the definition.

---

# 6. THE DEFINITION OF DONE, PER DAY

From the README, and enforced by today's audit:

1. `lesson_NN.md` written in the standard lesson format.
2. Runnable `lesson_NN.py`, executed with exit code 0.
3. Files committed and pushed.
4. Completion checklist in the lesson ticked.
5. One sentence added to the daily learning log.

Two of the five are mechanical (a file exists, a script exits 0), one is social (pushed), one is
judgement (the lesson is worth reading), one is reflective (the log). The audit can check the
mechanical ones, and the fact that it cannot check the other three is exactly why they are written
down.

---

# 7. THE AUDIT AS CODE

The lab is not a checklist; it is a program that checks the checklist:

```python
for title, checks in [
    (f"MANIFEST — {LESSONS} lessons", manifest_checks()),
    ("COMPILATION", compile_checks()),
    ("LINT", lint_checks()),
    ("HISTORY", history_checks(400)),
    ("CHANGELOG", changelog_checks()),
    ("WEEKLY GATES", gate_checks(quick)),
    ("RELEASE", release_checks()),
]:
```

The design rule that makes it trustworthy: **three outcomes, and `SKIP` is never `PASS`.**

| Outcome | Means |
|---|---|
| `PASS` | checked, and true |
| `FAIL` | checked, and false |
| `SKIP` | could not check (no ruff, no tag, `--quick`) |
| `NOTE` | a fact worth stating that is not a verdict |

A checker that silently treats "could not check" as success is the most expensive kind of green.

---

# 8. THE MANIFEST

```text
  PASS  lesson 01 has a lesson and a script  22395 bytes / 17526 bytes
  PASS  lesson 02 has a lesson and a script  23009 bytes / 10571 bytes
  ...
  PASS  daily logs exist for days 02 to 30  29 expected, missing: none
  NOTE  DAY-001 has no log, and this audit says so  pre-existing gap, not hidden
  PASS  the README banner reads day 30 of 30
  PASS  all five weeks are marked complete  5 of 5
```

Three decisions worth naming:

1. **the check is on size, not existence** — a 200-byte stub would pass an existence check. 8,000
   bytes of Markdown and 2,000 bytes of Python is a low bar, but it is a bar.
2. **Day 01's missing log is printed, not hidden.** It is a real gap from the first day of the month.
   An audit that hides its own history is worse than no audit — and the `NOTE` line is the honest
   alternative to quietly widening the range.
3. **the banner is checked as a string**, because that is how a reader experiences it.

---

# 9. COMPILATION AND LINT GATES

```text
  PASS  lesson_01.py compiles
  ...
  PASS  lesson_23.py compiles
  PASS  ruff reports no findings
```

Two cheap gates, one expensive argument:

- **compilation** catches syntax that CI would have caught, in one second, offline;
- **ruff** catches the class of bug the compiler ignores (unused imports, shadowed names, mutable
  defaults, `%` formatting).

Note the honest detail: without ruff installed the audit prints `SKIP`, not `PASS`. That is Day 12's
gate config earning its keep — the tool is pinned in `pyproject.toml`, so `SKIP` should never happen
on a machine that ran `pip install -r requirements-dev.txt`.

---

# 10. HISTORY HYGIENE

```text
  PASS  commit subjects follow Conventional Commits  31 commits; offenders: none
  PASS  types are used deliberately  docs 30, chore 1
  NOTE  automation commits are excluded, and said so  1 bot commit(s)
```

The check reads `git log`, skips merge commits, and applies the same regex the Day 02 linter uses. A
repository whose history follows a convention can be:

- turned into a changelog mechanically (§11);
- released with a version inferred from the types;
- bisected, because each commit is one intention.

The `NOTE` line about bot commits is the honest part: one commit in the history was written by
GitHub Actions, and rather than loosening the regex until it passed, the audit excludes that author
**and says how many it excluded**. A silent exclusion is indistinguishable from a broken check.

---

# 11. A CHANGELOG WRITTEN FROM HISTORY

```python
for subject in subjects(limit):
    kind = subject.split("(")[0].split(":")[0].strip()
    body = subject.split(": ", 1)[-1]
    day = DAY_TAG.search(body)
    label = f"day {day.group(1)} — {body}" if day else body
    buckets[sections.get(kind, "Other")].append(label)
```

```text
### Documentation

- day 29 — add day 29 lesson on migrations
- day 28 — add day 28 lesson on query performance
- day 27 — add day 27 lesson on transactions and locking
```

Three properties of a generated changelog:

1. **it cannot lag the code** — it is derived from the same history that produced the code;
2. **it cannot invent** — every line is a commit that exists;
3. **it is reviewable as a diff** — regenerating shows what changed since the last release.

The alternative — a hand-written changelog — is a summary written from memory, which drifts the
moment someone forgets. It is also the reason Day 02 spent an hour on commit subjects: **history
hygiene is changelog infrastructure.**

---

# 12. KEEP A CHANGELOG FORMAT

```markdown
# Changelog

## [1.0.0] - 2026-12-28

### Added
### Changed
### Documentation
```

Four conventions from [keepachangelog.com](https://keepachangelog.com):

- **for humans, not machines** — "fixed the login loop", not `gh-1134`;
- **newest first**;
- **the date on every version**, ISO format;
- **grouped by kind** (`Added`, `Changed`, `Fixed`, `Removed`, `Security`), which maps neatly onto
  Conventional Commit types.

One more that matters for trust: a `[Unreleased]` section at the top, so the next release has a
place to accumulate.

---

# 13. ANNOTATED TAGS

```bash
git tag -a v1.0.0 -m "Month 02 — Software Engineering"
```

| | Annotated | Lightweight |
|---|---|---|
| Object in the database | yes (tag object) | no (a ref) |
| Has a message, tagger, date | yes | no |
| `git describe` uses it | yes | yes, but less useful |
| Appropriate for a release | **yes** | no |

A lightweight tag is a bookmark. An annotated tag is a **statement with an author and a date** — and
for a release, "who said this was 1.0.0 and when" is exactly the metadata you want in an incident
review.

Note that the tag does not include the tree; it points at a commit that does. Which is why §14
matters.

---

# 14. WHAT THE TAG POINTS AT

```text
  PASS  tag v1.0.0 exists  points at 8f31c2a
```

The audit resolves the tag to a commit and prints the short hash. Three things that commit must
satisfy:

1. it is on `main` (a merged, reviewed state);
2. CI is green on it;
3. the changelog inside it already lists `1.0.0`.

Point 3 is the subtle one: if the changelog entry is committed *after* the tag, then checking out
`v1.0.0` gives you a repository that does not know it is a release. Hence the order in §5: regenerate,
commit, then tag.

---

# 15. REPRODUCING THE RELEASE

```bash
git clone <repo> && cd <repo>
git checkout v1.0.0
python MONTH-02-SOFTWARE-ENGINEERING/02-PYTHON-CODE/lesson_30.py
```

If that command exits 0 on a fresh machine, the release is real. If it needs "install this first",
"set that variable", or "use my other branch", it is not a release — it is a memory of one.

This is Day 23's reproducibility argument, applied to the whole repository: **the release is only as
reproducible as its least documented step.**

---

# 16. VERSIONS IN CODE

A version number exists in at least four places, and they drift:

1. the tag;
2. `CHANGELOG.md`;
3. the package metadata (`pyproject.toml`);
4. the README badge.

The only sustainable rule: **one of them is authoritative, and the rest are generated or checked.**
Here the tag is authoritative and the changelog is generated from the history; the badge is checked
by the audit; `pyproject.toml` holds the package version, which is not the curriculum version and
should not pretend to be.

Version drift is boring, common and embarrassing — four numbers, one of which is wrong, and a reader
who now distrusts all four.

---

# 17. RELEASE NOTES FOR HUMANS

A changelog lists what changed. Release notes explain **what it means**:

```markdown
## v1.0.0 — Month 02 complete

Thirty lessons, thirty runnable scripts, one project grown from a single file into a tested,
documented, migrated service.

Start with `01-LESSONS/lesson_01.md`.

Verify anything in this release with:
    python MONTH-02-SOFTWARE-ENGINEERING/02-PYTHON-CODE/lesson_30.py
```

The differences that matter:

| Changelog | Release notes |
|---|---|
| complete | curated |
| every commit | the three things that matter |
| for people tracking the project | for people arriving now |
| generated | written |

Both, always. The generated one proves nothing was forgotten; the written one tells a stranger where
to start.

---

# 18. THE FINAL ASSESSMENT

Not a quiz — an **inventory of capabilities, each proved by an artefact**.

Two questions at the end of a month: *can I do this?* and *how would anyone know?* A quiz answers the
first. The audit answers the second.

```
  capability                                                proved by       demonstrates
  · rebuild a commit from plumbing commands                 lesson_01.py    objects, trees, refs, index
  · write a commit message that survives a linter            lesson_02.py    fourteen accepted and rejected cases
  · resolve a conflict with merge and with rebase            lesson_03.py    both histories produced and compared
  · recover work after a bad reset                           lesson_04.py    reflog walk back to the lost commit
  · review a pull request against a checklist                lesson_05.py    pre-flight findings on a real diff
  · explain what CI catches that a local run does not        lesson_06.py    workflow validated and simulated
  · name a function so a stranger can call it                lesson_07.py    renames measured on the capstone
  · split a long function along its responsibilities         lesson_08.py    signature pressure before and after
  · put a failure boundary in the right place                lesson_09.py    error taxonomy at the edges
  · refactor without changing behaviour                      lesson_10.py    before/after held equal by tests
  · apply SOLID where it pays                                lesson_11.py    repository, service, strategy
  · configure ruff, mypy and pre-commit as gates             lesson_12.py    configs generated and validated
  · choose the level a test belongs at                       lesson_13.py    unit, contract, integration, e2e
  · find boundary values that matter                         lesson_14.py    mutants killed by design
  · replace a mock with a fake                               lesson_15.py    the refactor a mock suite failed
  · test a real HTTP boundary                                lesson_16.py    real server, real client
  · read a coverage report as a to-do list                   lesson_17.py    three suites at 100%, three kill counts
  · run a red-green-refactor cycle                           lesson_18.py    three stages replayed, with an oracle
  · write a README whose commands actually run               lesson_19.py    quickstart executed and compared
  · write an ADR a newcomer can act on                       lesson_20.py    status, consequences, OpenAPI
  · reason about permissions and signals                     lesson_21.py    render octals, real subprocesses
  · write a script that fails loudly                         lesson_22.py    exit codes for five failure modes
  · make an environment reproducible                         lesson_23.py    venv, pins, lock drift, layers
  · make the common tasks one command                        lesson_24.py    make semantics, hooks, budget
  · design a schema the database defends                     lesson_25.py    six anomalies, five refusals
  · answer a question with a window function                 lesson_26.py    streaks, ranks, the frame trap
  · explain a lost update and fix it twice                   lesson_27.py    two threads, two fixes
  · read a query plan and act on it                          lesson_28.py    279x, 12.8x, 1551x, measured
  · change a schema without losing data                      lesson_29.py    checksums, batches, rebuilds
```

Twenty-nine rows, and the thirtieth is the audit itself: *check your own claims.*

---

# 19. HOW THE ASSESSMENT IS SCORED

The scoring rule is deliberately unglamorous:

| Score | Meaning |
|---|---|
| the script exists | the capability was attempted |
| the script exits 0 | the capability is demonstrated |
| the script's own assertions pass | the demonstration is real |

Which is why every lesson script in this month **asserts its own behaviour** and exits non-zero when
the world disagrees. That decision was made on Day 03 and applied thirty times; today it pays off,
because the exam and the work are the same artefact.

What this scoring cannot measure, stated plainly:

- whether you can do it **without** the script open;
- whether you can explain the trade-off to a colleague;
- whether you would notice the problem in unfamiliar code.

Those need a person. The audit gives them something to review, which is the best a repository can do.

---

# 20. WHAT THIS MONTH DID NOT COVER

| Not covered | Where it belongs |
|---|---|
| async and concurrency beyond database locks | Month 03+ |
| HTTP service design, authentication | later months |
| ORMs in depth (SQLAlchemy) | when a real service needs one |
| Docker actually built and run | partially: Day 23 lint and layers |
| performance of the application layer | Month 03 |
| property-based testing with Hypothesis | named in Day 14, not installed |
| observability, logging, tracing | later |
| front-end and API contracts | later |

Naming what a month did not cover is not modesty; it prevents the false confidence that makes people
skip the next month's first two weeks.

---

# 21. HONEST WEAKNESSES

Four, written down because they are the parts I would fix first:

1. **Day 01 has no learning log.** The series starts at `DAY-002.md`; the audit prints a `NOTE`
   rather than hiding it.
2. **Windows-only verification for everything.** Every run in this month is on Windows with Python
   3.14, while CI uses 3.12 on Linux. The permission lesson (Day 21) says so explicitly, but the rest
   are not proven cross-platform.
3. **No third-party test framework.** Week 3 teaches the ideas with a hand-built harness rather than
   pytest, so `pytest` muscle memory is not built — it is named, not installed.
4. **Docker is linted, not built.** Day 23's Dockerfile is validated by rules; no image was built in
   this environment, so "it builds" is unproven here.

Each of these is a real gap between what the month claims and what it proved. Writing them down is
the difference between a curriculum and marketing.

---

# 22. THE CAPSTONE THEN AND NOW

| | Day 01 | Day 30 |
|---|---|---|
| code | one file | package with repository, service, CLI |
| tests | none | four levels, contract suite, 25 checks |
| lint | none | ruff + mypy + pre-commit gates |
| CI | none | two jobs, six gates, commit hygiene |
| docs | none | README with four quadrants, three ADRs, OpenAPI |
| tasks | manual commands | `make test lint run` |
| data | a text file | normalised schema, transactions, migrations |
| release | none | tagged `v1.0.0`, audited |

Thirty days, and the artefact at the end can be handed to a stranger — which is the definition the
month opened with: *code that works → code others can trust*.

---

# 23. THE MONTH IN NUMBERS

Every number below was measured in this repository, not estimated:

| Measurement | Value | Day |
|---|---|---|
| index on a foreign key | 279x faster | 28 |
| N+1 collapsed to one query | 12.8x faster | 28 |
| one transaction instead of 5,000 | 1551x faster | 28 |
| cost of three indexes on writes | 4.91x slower | 28 |
| selective versus half-table index | 164x | 28 |
| suites at 100% coverage, mutants killed | 0 / 2 / 4 of 5 | 17 |
| refactor survived by behaviour tests | 6/6, mocks 2/4 red | 15 |
| migration refusals measured | 6 | 29 |
| schema anomalies measured | 6 anomalies, 5 refusals | 25 |
| lost update reproduced | 110 instead of 120 | 27 |
| steps in a rollback with savepoints | 1 note kept of 2 | 27 |
| lessons, scripts, logs | 30 / 30 / 29 | 30 |

The pattern in that table is the month's thesis: **a claim without a number is an opinion.**

---

# 24. WHAT TO CARRY FORWARD

Five habits, in the order they pay off:

1. **Make the artefact prove itself.** Every script here exits non-zero when its own documentation is
   wrong. That single rule found defects on Days 13, 14, 19, 20, 21, 23, 26, 28 and 29.
2. **Assert the shape, not the string.** Plan text, permissions, badges: assert on structure.
3. **Fixtures must contain the feature you are testing** — the gap, the tie, the bad row. Without it,
   the test passes for the wrong reason.
4. **Hand-compute expectations.** An expectation copied from the output is a mirror.
5. **Say what you skipped.** `SKIP` is not `PASS`, and a `NOTE` about a known gap is worth more than
   a quietly widened range.

---

# 25. WHAT TO LEAVE BEHIND

Four things this month did that you should not keep doing:

- **writing a test harness instead of using pytest** — it was the right call for teaching the levels,
  and it is the wrong call now;
- **stdout as a test report** — `print("PASS ...")` taught the discipline; from here, a test runner
  should own reporting;
- **one script per concept** — fine for a lesson, wrong for a service; concepts become modules with
  tests;
- **manual release steps** — today's audit was written by hand once; the next release should run it
  in CI and never be typed.

The rule: **keep the reasoning, replace the scaffolding.**

---

# 26. THE LAB YOU RAN

`lesson_30.py` audits the repository it lives in.

```text
MONTH 02 — SOFTWARE ENGINEERING
repository: ai-se-m2
audit date: 2026-12-28
mode:       full

MANIFEST — 30 lessons
  PASS  lesson 01 has a lesson and a script  22395 bytes / 17526 bytes
  ...
  PASS  daily logs exist for days 02 to 30  29 expected, missing: none
  NOTE  DAY-001 has no log, and this audit says so  pre-existing gap, not hidden
  PASS  the README banner reads day 30 of 30
  PASS  all five weeks are marked complete  5 of 5

COMPILATION
  PASS  lesson_01.py compiles
  ... 30 of 30

LINT
  PASS  ruff reports no findings

HISTORY
  PASS  commit subjects follow Conventional Commits  31 commits; offenders: none
  PASS  types are used deliberately  docs 30, chore 1
  NOTE  automation commits are excluded, and said so  1 bot commit(s)

CHANGELOG
  PASS  CHANGELOG.md exists for v1.0.0
  PASS  the changelog names the verification command
  PASS  the changelog has no placeholder text

WEEKLY GATES
  PASS  week 1: the commit-message linter's own cases  14/14 cases behaved as expected
  PASS  week 2: the three configs render and validate  The gates are ready to run before the reviewer sees anything.
  PASS  week 3: the four test levels and their shape  Every level did its own job, and the cheap levels carry the weight.
  PASS  week 4: the README's quickstart steps still run  A quickstart that has never been run is a guess with formatting.
  PASS  week 5: the normalised schema and its constraints  If the database cannot say no, nothing does.
  PASS  week 5: the migration runner's six refusals  A migration is a commit. Write it once, then write another.

RELEASE
  PASS  tag v1.0.0 exists  points at <hash>

FINAL ASSESSMENT — 29 of 29 capabilities have a script
```

Six gates, one per week: the audit **re-runs the month** rather than trusting it. That is the whole
design — the release note says "tested", and the audit is the test.

**Three defects this lab found in its own construction:**

1. **`TypeError: unsupported operand type(s) for +: 'WindowsPath' and 'int'`** — `LESSONS` was both
   the count and the directory. Renaming the path to `LESSON_DIR` fixed it, and the lesson is that a
   name carrying two meanings fails at the first arithmetic.
2. **The convention check failed on a bot commit** (`Update GitHub statistics cards`). The tempting
   fix is to loosen the regex until it passes. The honest fix is to exclude that author and **print
   how many were excluded**, which is why the audit has a `NOTE` line instead of a silent skip.
3. **The first run reported `60 passed, 7 failed`** — and every failure was true: no lesson 30, no
   log, banner at 29, week 5 in progress, no changelog, no tag. A checker that goes green on a
   repository with no release would have been worthless. **The audit had to fail before it could
   mean anything** — the same rule as Day 14's red phase, applied to a whole month.

---

# 27. ANTI-PATTERNS

| Anti-pattern | Cost | Fix |
|---|---|---|
| a tag with no green CI | the release is a guess | tag the audited commit |
| a tag not pushed | a release only you have | `git push origin v1.0.0` |
| a hand-written changelog | drifts immediately | generate from history |
| changelog committed after the tag | `v1.0.0` does not know it is a release | regenerate, commit, then tag |
| lightweight tag for a release | no author, no date, no message | `git tag -a` |
| version numbers in four places | one of them is wrong | one authoritative, rest generated |
| a checklist nobody executes | theatre | audit as code, in CI |
| `SKIP` counted as `PASS` | false green | three outcomes, reported separately |
| widening a check until it passes | the check stops existing | exclude explicitly and say so |
| a release with no "how to verify" | unverifiable claim | one command, in the notes |
| hiding a known gap | distrust of every other claim | a `NOTE` line |
| conflating package version and curriculum version | both become meaningless | state which is which |

---

# 28. CHEAT SHEET

```bash
# the release, in order
python MONTH-02-SOFTWARE-ENGINEERING/02-PYTHON-CODE/lesson_30.py --write   # regenerate changelog
git add -A && git commit -m "docs(month-02): release v1.0.0"
git tag -a v1.0.0 -m "Month 02 — Software Engineering"
git push origin main && git push origin v1.0.0
python MONTH-02-SOFTWARE-ENGINEERING/02-PYTHON-CODE/lesson_30.py           # audit, gates included
```

```text
semver: MAJOR breaks, MINOR adds, PATCH fixes; 0.x promises nothing
annotated tag: a statement with an author and a date
the changelog lives in the tagged commit, not after it
generate the changelog from history; never from memory
PASS / FAIL / SKIP / NOTE - and SKIP is never PASS
exclude a bot commit loudly, never silently
one command must verify the release on a fresh clone
write down what the month did not cover
```

---

# 29. EXERCISES

1. **Verify the release from scratch.** Clone into a clean directory, check out `v1.0.0`, run the
   audit. Record anything you had to install first.
2. **Break it deliberately.** Edit an applied lesson, remove a log, drop the tag, and watch each
   check fail with a specific message. Then restore.
3. **Convert a gate to CI.** Add `lesson_30.py --quick` to the workflow and open a pull request that
   fails it.
4. **Write the release notes.** One page for a stranger: what this is, where to start, how to verify.
5. **Score yourself honestly.** Take the 29 capabilities and mark each as *can do unaided* /
   *can do with the script* / *cannot*. The audit cannot do this for you.
6. **Plan Month 03.** From §20, pick the three gaps you will close first, and write the reason each
   matters for the kind of software you want to build.

---

# 30. ASSESSMENT

1. What four properties make something a release?
2. What does `0.x` promise, and why is `1.0.0` a different kind of statement?
3. Why does the changelog have to be in the tagged commit?
4. What does an annotated tag carry that a lightweight one does not?
5. Why must `SKIP` never be counted as `PASS`?
6. Why is the manifest check on file size rather than existence?
7. How does the audit treat the bot commit, and why that way?
8. Why did the first audit run fail, and why is that a good sign?
9. What can this assessment not measure, and who must measure it?
10. What are the three gaps in this month that matter most to you, and why?

---

# 31. WHAT COMES NEXT

**Month 03 — Data and Machine Learning Engineering.**
Month 01 taught building; Month 02 taught being trusted with the code. Month 03 turns the Data
Engineering month into something that survives contact with real data: pipelines, schemas at scale,
and the evaluation discipline that separates a demo from a system.

The habits carry over unchanged: every claim gets a script, every script asserts itself, every
number in the notes is measured.

---

# 32. REVISION NOTES + CHECKLIST

## The Rules in Ten Lines

```text
a release is a named, immutable, reproducible moment
semver is a contract with the caller, not decoration
annotated tags: author, date, message
the changelog lives in the tagged commit
generate the changelog from history, never from memory
audit as code, in the release process and in CI
PASS / FAIL / SKIP / NOTE; SKIP is never PASS
exclude loudly, never silently
one command must verify the release on a fresh clone
write down what you did not cover
```

## The Two Questions Before Tagging

1. Does the audit pass on a clean clone of this commit, with nothing but Python?
2. What does the release note claim, and which line of the audit proves it?

## Checklist

- [ ] Thirty lessons, thirty scripts, all substantive.
- [ ] Every script exits 0 on a fresh run.
- [ ] Lint gate passes with the pinned config.
- [ ] History follows the convention the repository claims.
- [ ] `CHANGELOG.md` generated from history, committed before the tag.
- [ ] CI green on the release commit.
- [ ] Annotated tag `v1.0.0` created and pushed.
- [ ] `lesson_30.py` prints `0 failed` after the tag.
- [ ] Release notes tell a stranger where to start.
- [ ] The month's gaps are written down.
- [ ] `ruff check` and every script still pass.
- [ ] README banner reads `DAY 30 OF 30` and `RELEASE v1.0.0`.

---

<div align="center">

# A RELEASE IS A CLAIM.

### Day 30 — Month 02 Complete

*Month 01 proved you can build it.
Month 02 proved you can be trusted with it.*

**v1.0.0**

</div>
