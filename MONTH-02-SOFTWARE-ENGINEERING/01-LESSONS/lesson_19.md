<div align="center">

<img src="https://img.shields.io/badge/MONTH_02-SOFTWARE_ENGINEERING-2563EB?style=for-the-badge" />

# DAY 19 — READMES THAT WORK

### DIATAXIS · AN EXECUTED QUICKSTART · LINKS THAT RESOLVE

<img src="https://img.shields.io/badge/PYTHON-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white" />
<img src="https://img.shields.io/badge/WEEK-04_DOCS_TOOLING-F59E0B?style=for-the-badge" />
<img src="https://img.shields.io/badge/MONTH-02-DAY_19-16A34A?style=for-the-badge" />

<br>

**4 QUADRANTS · 3 REAL COMMANDS EXECUTED · 1 BROKEN LINK FOUND**

*Week 3 proved the code works.
Week 4 starts with the question nobody asks: can a stranger start it?*

</div>

---

# TABLE OF CONTENTS

1. Learning Objectives
2. The Problem With READMEs
3. What Documentation Is For
4. The Diátaxis Four
5. Tutorial: Learning-Oriented
6. How-To: Task-Oriented
7. Reference: Information-Oriented
8. Explanation: Understanding-Oriented
9. Why Four and Not One
10. The Quickstart as an Executable
11. Anatomy of a Testable Block
12. Testing the Quickstart
13. What Slipped Through
14. Time to Hello World
15. Prerequisites and Version Claims
16. Broken Links
17. The Installation Section
18. Tables That Lie
19. Docs in the Pull Request
20. Docs in CI
21. Which Part Comes First
22. Two Readers, Two Entrances
23. README vs CONTRIBUTING vs ADR
24. What Does Not Belong
25. Keeping It Honest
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

- Classify any documentation into one of the four Diátaxis quadrants, and write the missing one.
- Write a quickstart whose every command is executed by a script, not trusted by a human.
- Measure time-to-hello-world in steps, and keep it small on purpose.
- Find and fix broken relative links mechanically.
- Decide what belongs in a README, a CONTRIBUTING file, and an ADR — and what belongs nowhere.

---

# 2. THE PROBLEM WITH READMES

A README is the only document that has to serve four unrelated needs at once:

- a newcomer who wants to run something in five minutes;
- a user who needs the exact flag name, right now;
- someone who must do one specific task, like resetting a database;
- a reader deciding whether the architecture is sane before trusting it.

Most READMEs are written for the second reader — the author — and end up as a pile of notes in
chronological order: install steps, then a changelog, then a screenshot, then a paragraph about
"why we chose Postgres" halfway down.

The failure is not laziness. It is that **four kinds of writing were compressed into one file
with one voice**, and each one damaged the others.

---

# 3. WHAT DOCUMENTATION IS FOR

Documentation is not a description of the code. The code already does that, exactly and
unambiguously. Documentation exists for the things code cannot say:

| Question the reader has | What answers it |
|---|---|
| "How do I get this running?" | a tutorial |
| "How do I do X?" | a how-to guide |
| "What does this argument accept?" | reference |
| "Why is it built like this?" | explanation |

Notice that none of these is "what the functions are". That is what the type hints and names
are for — and Day 12 made them mandatory.

---

# 4. THE DIÁTAXIS FOUR

Daniele Procida's framework, and the most useful documentation idea in practice: split by
**what the reader needs**, not by what the author knows.

| | Tutorial | How-to | Reference | Explanation |
|---|---|---|---|---|
| Oriented to | learning | a task | information | understanding |
| Reader | beginner | competent | anyone, hurried | anyone, curious |
| Shape | a story with one path | a recipe with steps | a lookup table | a discussion |
| Must be | complete and working | goal-directed | accurate and exhaustive | honest about trade-offs |
| Fails when | it explains | it teaches | it omits a value | it instructs |

The lab's check is deliberately crude — a heading regex — and it is enough, because the real
work is the writer's decision, not the classifier's.

---

# 5. TUTORIAL: LEARNING-ORIENTED

A tutorial is a **lesson with one guaranteed path**. It makes the reader do something, and it
works if they follow it exactly.

Rules that make tutorials work:

1. **One path only.** No "alternatively, you could…" — alternatives belong in a how-to.
2. **Every step shows its expected output.** If the reader cannot tell whether it worked, the
   tutorial failed.
3. **No explanation.** "We need this because of X" is a footnote at most; understanding is the
   explanation quadrant's job.
4. **It must actually run.** Not "should", not "in our environment".

The lab's `## Quickstart` section is a tutorial compressed to its minimum: version, add, total.

---

# 6. HOW-TO: TASK-ORIENTED

A how-to assumes competence and answers one question: "how do I do X?"

```markdown
## How to reset your data

Delete the database file, then run the quickstart again.
```

Three properties:

- **Named after the goal**, in the reader's words ("reset your data", not "database management").
- **No teaching.** The reader already knows what a database is; they want the steps.
- **Completable in one sitting**, with the end state obvious.

A how-to that starts with "first, let us understand what a database is" has become a tutorial,
and will be skipped by exactly the reader who needed it.

---

# 7. REFERENCE: INFORMATION-ORIENTED

Reference is a lookup table. It is read in fragments, out of order, under time pressure.

```markdown
## Reference

| Command | Effect |
|---|---|
| `add MINUTES` | logs a session |
| `total` | prints the sum |
```

Rules:

- **Complete**, including boring arguments and default values;
- **Consistent in structure**, so a reader learns the pattern once and can scan;
- **No narrative** — prose in reference is noise at 2 a.m.;
- **Generated where possible** (Day 20's OpenAPI is the machine-readable version).

A reference is judged by whether a hurried reader finds the value in five seconds, which is why
tables beat paragraphs and alphabetical order beats narrative order.

---

# 8. EXPLANATION: UNDERSTANDING-ORIENTED

Explanation answers "why", and it is the quadrant almost every project forgets:

```markdown
## Why it is built this way

The CLI owns no state of its own: every command reads the database and writes
once, which keeps it safe to run twice and trivial to test.
```

It is the only quadrant where caveats, trade-offs and history belong. It is also the only place
a future maintainer finds out that the odd design was a deliberate response to a constraint —
rather than an accident they are about to "fix".

Without explanation, every design decision looks arbitrary, and every arbitrary-looking decision
gets rewritten by the next person every eighteen months.

---

# 9. WHY FOUR AND NOT ONE

Because the four needs **damage each other when merged**:

- Put explanation in the tutorial and the reader gets lost before running anything.
- Put tutorial steps in reference and the table becomes unreadable.
- Put reference detail in a how-to and the reader cannot find the one command they came for.
- Put steps in explanation and nobody can follow an argument.

The Diátaxis insight is not "write four documents" — it is that **each piece of writing has one
job**, and mixing jobs is what produces the 900-line README nobody reads.

In a small project all four can live in one README as four clearly labelled sections, which is
exactly what the lab's README does.

---

# 10. THE QUICKSTART AS AN EXECUTABLE

The strongest documentation rule in this course:

> **If the README shows a command and its output, a script should run both and compare.**

The lab extracts every fenced `console` block, splits it into `$ command` / expected-output
pairs, runs the command in a real directory, and compares stdout.

```console
$ python study_tracker.py add 30
logged 30 minutes
```

That block is no longer prose. It is a test case with a `$` prefix.

---

# 11. ANATOMY OF A TESTABLE BLOCK

Making a console block testable requires only that it be honest about three things:

| Requirement | Why |
|---|---|
| the prompt character (`$ `) separates command from output | the parser needs to know which lines to run |
| the output is exactly what the command prints | otherwise the comparison is a guess |
| the working directory is stated or obvious | a command that only works in one folder must say so |

Deliberately vague output (`...` or `output here`) makes a block untestable, which makes it
decorative. If the exact output matters, print it. If it genuinely does not, say so in the
surrounding text instead of faking it inside the block.

---

# 12. TESTING THE QUICKSTART

```python
def run_quickstart(markdown: str, cwd: Path) -> list[tuple[str, bool, str]]:
    results = []
    for block in console_blocks(markdown):
        for command, expected in steps(block):
            completed = subprocess.run(
                command.split(), cwd=cwd, capture_output=True, text=True, timeout=30, check=False
            )
            actual = completed.stdout.strip()
            ok = completed.returncode == 0 and actual == expected
            results.append((command, ok, "" if ok else f"expected {expected!r}, got {actual!r}"))
    return results
```

Three details that matter:

- **`check=False`**, so a failing command becomes a finding instead of an exception — the same
  "errors are data" decision as Day 16's HTTP client.
- **`timeout=30`**, so a documentation test can never hang a CI job.
- **`returncode` matters as much as output**: a command that exits 2 while printing something
  plausible is still a broken quickstart.

---

# 13. WHAT SLIPPED THROUGH

The lab's first README has a version string that says `2.0.0` while the code prints `1.0.0`:

```text
      python study_tracker.py --version
        expected 'study-tracker 2.0.0', got 'study-tracker 1.0.0' (exit 0)
```

This is the single most common documentation defect in existence, and it is invisible to every
human review: the block looks perfectly fine, the command is right, only the number is stale.

The broader lesson: **documentation rots precisely where it duplicates a fact the code already
owns** — version numbers, flag names, exit codes, error messages. Every such duplication is
either generated or tested. There is no third option that survives.

---

# 14. TIME TO HELLO WORLD

A measurable number for a README: how many commands must a newcomer run before they see output
that proves the thing works?

```text
    quickstart steps:  3  (0 failing)
```

Three steps (version, add, total) is a healthy target. Ten is a sign that either installation is
too complicated or the tutorial is teaching instead of getting the reader to a result.

Measure it, report it in the PR, and treat an increase as a design smell — the same way you
treat a new dependency.

---

# 15. PREREQUISITES AND VERSION CLAIMS

Every quickstart depends on assumptions worth writing down once:

- **Python version** — and it should match `pyproject.toml` and the `target-version` in ruff's
  configuration (Day 12);
- **operating system quirks** — a Windows path separator, a POSIX-only command;
- **external services** — a database, an API key, a network.

The lab's fixed README states the prerequisite in one line: "Requires Python 3.10 or newer.
There is nothing to install."

The rule: **a claim in the docs is a claim in the repository.** If the README says Python 3.10,
`pyproject.toml` says 3.10, and CI runs 3.12, one of the three is lying, and the reader will find
out the hard way.

---

# 16. BROKEN LINKS

```python
def broken_links(markdown: str, base: Path) -> list[str]:
    missing = []
    for _, target in LINK.findall(markdown):
        if target.startswith(("http://", "https://", "#", "mailto:")):
            continue
        path = target.split("#")[0]
        if path and not (base / path).exists():
            missing.append(target)
    return missing
```

Relative links break when files move, and nothing in a normal review catches it. The lab's bad
README links to `docs/resetting.md` while the file is `docs/reset.md` — one letter away, and
completely dead.

The fix is not vigilance. It is `lychee`, `markdown-link-check`, or twenty lines of your own,
running on every pull request.

---

# 17. THE INSTALLATION SECTION

Installation is where documentation and environment collide, so it deserves its own rules:

1. **Give the shortest working path first.** `pip install x` before the seven-line virtualenv
   ceremony.
2. **Show the check.** `--version` is a one-line proof the install worked.
3. **No optional extras in the main path.** Putting Docker, Poetry, `uv` and conda in the same
   block makes every reader skip all four.
4. **Pin nothing you do not have to.** A version pinned in docs and not in `pyproject.toml` is a
   future contradiction.

---

# 18. TABLES THAT LIE

Reference tables decay silently. A command is renamed, and the row keeps promising the old name
— and because tables are scanned rather than read, nobody notices for a year.

Three defences:

- **Generate the table** from the CLI's own argument parser (Day 20's OpenAPI does this for
  HTTP; `argparse`'s help does it for commands).
- **Test one representative row.** If `add MINUTES` is documented, run `add 30` in the quickstart
  and the row is at least half-verified.
- **Keep the table short.** Twenty rows get maintained; two hundred get abandoned.

---

# 19. DOCS IN THE PULL REQUEST

The cheapest structural fix: make documentation part of the change, not a follow-up task.

In the PR template (Day 5):

```markdown
- [ ] If behaviour changed, the README/reference is updated in this PR.
- [ ] If a decision was made, an ADR is added.
- [ ] Quickstart still runs (CI checks it).
```

Documentation debt is created by the gap between "merged" and "documented later". Closing that
gap in the template is more effective than any docs sprint.

---

# 20. DOCS IN CI

Three checks, all cheap, all mechanical:

```yaml
- name: Quickstart runs
  run: python tools/check_quickstart.py README.md
- name: Links resolve
  run: python tools/check_links.py README.md docs/
- name: Docs quadrants
  run: python tools/check_quadrants.py README.md
```

The lab is those three tools in one file. Once they exist, documentation becomes **falsifiable**:
a stale version string is a red build, not a reader's wasted afternoon.

This is the same move as Day 12 (static analysis) and Day 18 (the gate): turn a convention into
a check, so it stops depending on memory.

---

# 21. WHICH PART COMES FIRST

Practical order for a new project:

1. **Reference skeleton** — decide the interface, even if the values are `TODO`.
2. **Quickstart** — write it before the code works; it is the acceptance test for "usable".
3. **How-tos** — as tasks appear, one file each.
4. **Explanation** — write it when a decision becomes non-obvious, which is usually week three.

Writing the quickstart *first* is the highest-leverage move: it forces the interface to be
simple enough to demonstrate, and it gives you an executable target (Day 18's red).

---

# 22. TWO READERS, TWO ENTRANCES

Any README serves at least two people at once, and they enter at different points:

| Reader | Enters at | Needs |
|---|---|---|
| Evaluator | top: name, one-line purpose, status | to decide in 15 seconds whether to care |
| User | quickstart | to run it |
| Maintainer | reference + explanation | to change it safely |

So the top of the file must answer "what is this and does it work" before anything else: a title,
one sentence, a status, and a working command. Anything before that is decoration.

---

# 23. README VS CONTRIBUTING VS ADR

Three documents, three jobs:

| Document | Answers | Changes |
|---|---|---|
| README | what it is, how to run it, where to look next | as the interface changes |
| CONTRIBUTING | how to work on it: setup, tests, style, PR rules | rarely |
| ADR | why a specific decision was made, and what it cost | never — superseded, not edited |

Mixing them produces a README that explains the branching strategy to a user who only wanted to
run the thing. Move, don't merge.

---

# 24. WHAT DOES NOT BELONG

- **Badges you do not maintain** — a build badge that has been red for months is worse than none.
- **Changelogs** — they belong in releases (Day 30), not in the front door.
- **The full architecture** — one paragraph, then a link to the explanation section.
- **Screenshots as documentation of behaviour** — they decay with every CSS change; keep them for
  marketing, not for proving a command works.
- **Wishes** — "TODO: add authentication" in a README reads as a promise to a user who will
  never read your issue tracker.

---

# 25. KEEPING IT HONEST

Documentation is honest when every claim is either generated, tested, or explicitly dated.

- **Generated**: the command table from the parser, the API spec from the routes (Day 20).
- **Tested**: the quickstart, the links, the version string.
- **Dated**: "as of v1.2, this requires…" — a claim with an expiry can be checked; a timeless
  claim quietly becomes false.

Everything else is a story you are telling about your own code. Stories are allowed in the
explanation quadrant, and only there.

---

# 26. THE LAB YOU RAN

`lesson_19.py` writes a runnable CLI into a temp directory, tests two versions of its README
against four quadrant patterns, executes every console block, and resolves every relative link.
Standard library only.

```text
THE SAME README, BEFORE AND AFTER

  as written
    quadrants present: how-to, reference, tutorial
    missing:           explanation
    quickstart steps:  3  (1 failing)
      python study_tracker.py --version
        expected 'study-tracker 2.0.0', got 'study-tracker 1.0.0' (exit 0)
    broken links:      docs/resetting.md

  after the fixes
    quadrants present: explanation, how-to, reference, tutorial
    quickstart steps:  3  (0 failing)

9/9 documentation checks passed
A quickstart that has never been run is a guess with formatting.
```

**The defect in the lab itself, and it is instructive.** My first version created
`docs/reset.md` so the *fixed* README's link would resolve — which also made the *broken*
README's link to `docs/reset.md` valid. The "broken link" check passed against a README that was
supposed to be broken, and the suite failed for the right reason: the fixture, not the checker,
was wrong. Changing the bad README's link to `docs/resetting.md` restored the demonstration.

This is Day 14's rule again, one level up: **a fixture that accidentally satisfies the assertion
silently disables the test.** The version-string failure was real; the link failure was theatre
until the fixture was fixed.

---

# 27. ANTI-PATTERNS

| Anti-pattern | Cost | Fix |
|---|---|---|
| Quickstart nobody has run | stale version, wrong flag, dead command | execute it in CI |
| Four voices in one section | every reader skims and leaves | split by quadrant |
| `...` as expected output | the block cannot be tested | print the real output |
| Explanation inside the tutorial | newcomer lost before running anything | move it to the explanation section |
| Reference table maintained by hand | silently promises renamed commands | generate or test a row |
| Links unchecked | dead docs a year later | link checker in CI |
| Version claims not matching `pyproject.toml` | reader hits an error the author never saw | one source of truth, checked |
| Screenshots as proof of behaviour | decays with the UI | commands and outputs |
| Changelog in the README | the front door becomes a diary | releases page |
| "Docs later" as a policy | the gap never closes | PR template checkbox |

---

# 28. CHEAT SHEET

```markdown
## Installation
Requires Python 3.10+. Nothing to install.

```console
$ python study_tracker.py --version
study-tracker 1.0.0
```

## Quickstart
## How to <task>
## Reference
## Why it is built this way
```

```python
# the three mechanical checks
present, missing = quadrants(readme)                 # diataxis coverage
results = run_quickstart(readme, cwd)                # every $ command, executed
dead = broken_links(readme, root)                    # every relative target exists
```

```text
one quadrant per section, one job per paragraph
every console block: prompt, exact output, stated directory
time-to-hello-world in steps, measured and kept small
claims are generated, tested, or dated — nothing else
```

---

# 29. EXERCISES

1. **Audit a real README.** Classify every section into a quadrant. Name what is mixed and what
   is missing.
2. **Execute your quickstart.** Write the twenty lines that run every console block and compare
   output. Fix whatever it finds.
3. **Count hello-world steps.** Measure your project's number, then reduce it by one without
   removing functionality.
4. **Find your dead link.** Run a link checker on your docs and fix every relative target.
5. **Write the missing quadrant.** Add the explanation section: three paragraphs on why the
   design is what it is, including one trade-off.
6. **Wire it into CI.** Add the quickstart, link and quadrant checks as a job, and make a
   deliberate version-string mistake to confirm the build goes red.

---

# 30. ASSESSMENT

1. Which Diátaxis quadrant is missing from most projects, and what does it cost?
2. Why must a tutorial have exactly one path?
3. What three things make a console block testable?
4. Why is a stale version string the most common documentation defect?
5. What does time-to-hello-world measure, and what does an increase mean?
6. Why are relative links more fragile than external ones in a repository?
7. What is the difference between how-to and reference, in one sentence each?
8. Where should "we chose SQLite because…" live, and where must it not live?
9. What belongs in CONTRIBUTING but not in the README?
10. How do you make a documentation claim honest — three mechanisms?

---

# 31. WHAT COMES NEXT

Day 20 — **ADRs, OpenAPI, docstrings.**
Yesterday made the front door testable. Tomorrow makes the three documents that rot fastest
testable: decision records with required sections, an API spec compared against the routes the
code actually serves, and docstrings checked against the real signature with `ast`.

---

# 32. REVISION NOTES + CHECKLIST

## The Rules in Ten Lines

```text
documentation splits by what the reader needs, not by what the author knows
tutorial teaches, how-to achieves, reference states, explanation discusses
mixing quadrants is what produces the 900-line README
every console block: prompt, exact output, stated directory
a command shown in the README is a test case with a $ prefix
time-to-hello-world is a number; keep it small
claims are generated, tested, or dated — nothing else
relative links rot silently; check them in CI
documentation in the PR template beats documentation as a follow-up
move, don't merge: README, CONTRIBUTING and ADRs are three jobs
```

## The Two Questions Before Publishing a README

1. Could a stranger, following only this file, see it work?
2. Which claim in here will be false in six months, and what will catch it?

## Checklist

- [ ] All four quadrants are present and clearly separated.
- [ ] Every console block has a prompt, exact output and a stated directory.
- [ ] The quickstart runs in CI on every push.
- [ ] Time-to-hello-world is measured and small.
- [ ] Prerequisites match `pyproject.toml` and CI.
- [ ] Relative links are checked automatically.
- [ ] The reference table is generated or spot-tested.
- [ ] Explanation exists, with at least one trade-off named.
- [ ] PR template asks for docs and ADRs.
- [ ] No changelog, no unmaintained badges, no wishes.
- [ ] `python lesson_19.py` exits 0 on my machine.
- [ ] `ruff check` and every earlier lesson script still pass.

---

<div align="center">

# IF A COMMAND IS SHOWN, IT SHOULD BE RUN.

### Day 19 — READMEs That Work

*A quickstart that has never been executed is a guess with formatting.*

</div>
