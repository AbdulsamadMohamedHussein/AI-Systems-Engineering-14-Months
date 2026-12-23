<div align="center">

<img src="https://img.shields.io/badge/MONTH_02-SOFTWARE_ENGINEERING-2563EB?style=for-the-badge" />

# DAY 02 — COMMIT HYGIENE

### ATOMIC COMMITS · CONVENTIONAL MESSAGES · ENFORCEMENT

<img src="https://img.shields.io/badge/GIT-2.45-F05032?style=for-the-badge&logo=git&logoColor=white" />
<img src="https://img.shields.io/badge/WEEK-01_VERSION_CONTROL-8B5CF6?style=for-the-badge" />
<img src="https://img.shields.io/badge/MONTH-02-DAY_02-16A34A?style=for-the-badge" />

<br>

**SMALL · EXPLAINED · ENFORCED**

*A commit is a message to the person who will debug this in six months.
Today you make sure that person is not angry with you.*

</div>

---

# TABLE OF CONTENTS

1. Learning Objectives
2. Why History Is Written for Humans
3. The Cost of a Bad Commit
4. What "Atomic" Actually Means
5. Staging Deliberately
6. Splitting One Big Change
7. Anatomy of a Commit Message
8. The 50/72 Rule
9. Imperative Mood
10. Words That Weaken a Commit
11. Conventional Commits
12. The Type Table
13. Choosing a Scope
14. Breaking Changes
15. Trailers
16. The Body: Why, Not What
17. Amending Before You Push
18. Interactive Rebase
19. Autosquash Workflow
20. The Golden Rule of Rewriting
21. Enforcing With a `commit-msg` Hook
22. The Linter You Build Today
23. Installing and Testing the Hook
24. Templates and Tooling
25. Measuring Your Own Hygiene
26. Common Anti-Patterns
27. Cheat Sheet
28. Exercises
29. Assessment
30. What Comes Next
31. Revision Notes
32. Completion Checklist

---

# 1. LEARNING OBJECTIVES

By the end of today you can:

- Explain what makes a commit atomic, and split a mixed change into atomic commits.
- Write a subject line that survives `git log --oneline` and a body that explains intent.
- Apply Conventional Commits without arguing about it in every review.
- Rewrite unpushed history safely with `--amend`, `rebase -i` and `--autosquash`.
- Install and use a `commit-msg` hook that rejects messages you would regret.
- Read your own history and measure whether it is getting better or worse.

---

# 2. WHY HISTORY IS WRITTEN FOR HUMANS

Git stores snapshots; it does not need your message. You could commit the word `x`
ten thousand times and Git would be perfectly happy.

The message exists for three readers:

| Reader | Question | Cost when the answer is missing |
|---|---|---|
| Future you | "Why is this line here?" | An afternoon of archaeology |
| A reviewer | "What am I being asked to approve?" | A review that misses the real change |
| Tooling | "Is this a feature or a fix?" | Wrong changelog, wrong version number |

Day 01 showed that a commit is immutable. That is exactly why the message matters:
you cannot quietly fix it after it is shared and fetched by others.

---

# 3. THE COST OF A BAD COMMIT

```
2f9c1a4 wip
b71d0e2 fix
9a3c88f changes
```

Three problems, each with a price:

1. **Untraceable.** `git log --oneline` cannot tell a reader anything, so they open every
   diff by hand.
2. **Unrevertable.** Reverting `fix` reverts three unrelated things at once.
3. **Unbisectable.** `git bisect` finds the offending commit instantly; the message then
   tells you nothing about intent, only that something changed.

A good test: read only your `--oneline` output a month later. If you cannot say what
shipped and why, the history is decoration, not documentation.

---

# 4. WHAT "ATOMIC" ACTUALLY MEANS

An atomic commit does **one logical thing** and can be described without the word *and*.

| Not atomic | Atomic |
|---|---|
| `add tests and rename the parser and bump deps` | `test(parser): cover empty input` · `refactor(parser): rename read_input` · `chore(deps): bump pytest to 8.2` |
| `fix login` (three bugs) | three `fix` commits, each revertable alone |

Two tests to apply before committing:

- **The revert test.** If this commit were reverted alone, would the project still be
  consistent? If reverting it also breaks an unrelated feature, it was not atomic.
- **The sentence test.** Can you finish "This commit…" in one sentence without "and"?
  If not, it is two commits.

Atomic does **not** mean small for its own sake. A single commit may touch forty files if
the change is one rename. The unit is intent, not line count.

---

# 5. STAGING DELIBERATELY

The index is what makes atomic commits possible. Day 01 introduced it as a staging area;
today you use it as a scalpel.

```bash
git add -p app/service.py     # stage hunk by hunk, y/n/s/e
git add -N new_file.py        # intent-to-add, so -p can see it
git diff                      # unstaged: what is NOT going in
git diff --staged             # exactly what will be committed
git status -s                 # short form you will read a thousand times
```

Inside `git add -p`:

| Key | Meaning |
|---|---|
| `y` | stage this hunk |
| `n` | skip this hunk |
| `s` | split into smaller hunks |
| `e` | edit the hunk by hand |
| `q` | quit staging |

The habit: never `git commit -a` on a day of mixed work. Stage one idea, commit it,
repeat.

---

# 6. SPLITTING ONE BIG CHANGE

You spent the afternoon on the Study Tracker and everything is in the working tree:

```
M  tracker/cli.py        (new flag + renamed function)
M  tracker/service.py    (bug fix + reformatting)
M  tests/test_cli.py     (test for the flag)
?? tracker/formatting.py (new module)
```

Split by intent, in this order:

```bash
git add -p tracker/service.py       # only the bug-fix hunks
git commit -m "fix(service): stop dropping the last study session"

git add -p tracker/cli.py           # only the rename hunks
git commit -m "refactor(cli): rename parse_args to build_parser"

git add tracker/formatting.py tracker/cli.py tests/test_cli.py
git commit -m "feat(cli): add --format json to the report command

Scripts consumed the table output by scraping columns, which broke
whenever a course name grew. JSON gives them a stable contract."
```

Notice the order: fix first, refactor second, feature last. Each commit leaves the suite
green, so `git bisect` stays useful and review stays possible commit by commit.

---

# 7. ANATOMY OF A COMMIT MESSAGE

```text
feat(budget): add per-day cost breakdown        <- header (type, scope, subject)
                                                <- one blank line
Travellers could see the total but not which     <- body: why it changed
part grew. Splitting the figure by stay, food
and transport makes the trade-off visible.

Refs: #42                                       <- trailer(s)
Co-authored-by: Amina Yusuf <amina@example.com>
```

Four rules that cover most of it:

1. Header first, max 72 characters, no trailing full stop.
2. Blank line, then body wrapped at 72.
3. Body explains **why**; the diff already explains what.
4. Trailers last, one per line, `Key: value`.

---

# 8. THE 50/72 RULE

- Subject: aim for **50**, never exceed **72**.
- Body: wrap at **72**.

Why those numbers, in 2026? Because they set the width of the places your message is
actually read: `git log --oneline`, terminal panes split in three, GitHub's commit list,
and `git shortlog` for release notes. A 90-character subject is truncated in every one of
them, and the informative half is the half that disappears.

```bash
git log --oneline -5
# 2f9c1a4 feat(budget): add per-day cost breakdown
# b71d0e2 fix(calendar): keep the month when days change
```

---

# 9. IMPERATIVE MOOD

Git's own generated messages are imperative: *Merge branch…*, *Revert "…"*.
Follow the same grammar so the log reads as a list of instructions:

- ✅ `add`, `fix`, `remove`, `rename`, `return`, `keep`, `stop`
- ❌ `added`, `adds`, `adding`, `fixed`, `fixes`

Read the subject as the completion of: *"If applied, this commit will…"*

> If applied, this commit will **add per-day cost breakdown**. ✓
> If applied, this commit will **added per-day cost breakdown**. ✗

---

# 10. WORDS THAT WEAKEN A COMMIT

| Word | Problem | Replace with |
|---|---|---|
| `update`, `change` | Says nothing about direction or reason | `raise the buffer default to 10%` |
| `fix` alone | Which bug? | `fix(calendar): keep the month when days change` |
| `wip`, `temp`, `stuff` | Promises future work that never arrives | squash it before pushing |
| `minor`, `small` | Size is not information | say what changed |
| `refactor` with behaviour change | Hidden behaviour change | split into two commits |

Rule of thumb: if the subject could describe a different commit, it is too vague.

---

# 11. CONVENTIONAL COMMITS

A shared grammar for the header:

```text
<type>(<scope>)!: <subject>
   │       │  │
   │       │  └── breaking change marker (optional)
   │       └───── area of the code (optional)
   └───────────── what kind of change (required)
```

Why bother:

- Changelogs and version bumps can be generated from history.
- Reviewers can triage by type.
- A linter can enforce it mechanically, so nobody argues in code review.
- `git log --grep '^feat'` answers "when did this capability appear?".

---

# 12. THE TYPE TABLE

| Type | Use for | Example |
|---|---|---|
| `feat` | New user-visible capability | `feat(report): add csv export` |
| `fix` | Corrects wrong behaviour | `fix(service): keep the last session` |
| `docs` | Documentation only | `docs(readme): document the make targets` |
| `style` | Formatting, no behaviour | `style: apply ruff format` |
| `refactor` | Restructure, behaviour unchanged | `refactor(cli): extract build_parser` |
| `perf` | Faster or lighter, same behaviour | `perf(query): index session_date` |
| `test` | Tests only | `test(cli): cover --format json` |
| `build` | Build system, dependencies | `build(deps): bump pytest to 8.2` |
| `ci` | Pipeline configuration | `ci: cache pip downloads` |
| `chore` | Housekeeping, no product change | `chore: delete unused fixtures` |
| `revert` | Reverts an earlier commit | `revert: feat(report): add csv export` |

If you cannot choose a type, the commit is probably doing two things.

---

# 13. CHOOSING A SCOPE

Scope names the part of the system that changed, in the vocabulary of the repository —
not the file path.

```
feat(calendar): show the trip day label
fix(budget): keep the buffer out of per-day cost
docs(month-02): add day 02 lesson
```

Rules:

- Lower case, one word where possible, `kebab-case` if needed.
- Consistent across the repo (`cli`, not `CLI`/`command-line`/`args`).
- Optional for repo-wide changes.

---

# 14. BREAKING CHANGES

Two markers, and they mean the same thing:

```text
feat(api)!: return totals in KES only

BREAKING CHANGE: callers that expected USD must convert themselves.
```

The `!` is visible in `git log --oneline`; the footer is readable by tooling and by
humans scanning the body. Use both. A breaking change without explanation is a support
ticket waiting to happen.

---

# 15. TRAILERS

Trailers are `Key: value` lines at the end of the body, separated by a blank line.

| Trailer | Purpose |
|---|---|
| `Refs: #42` | Related issue, does not close it |
| `Closes: #42` | Closes the issue when merged |
| `Co-authored-by: Name <email>` | Shared authorship, required for pair commits |
| `Signed-off-by: Name <email>` | DCO sign-off (`git commit -s`) |
| `Reviewed-by: Name <email>` | Records review outside the forge |

`git interpret-trailers` parses and adds them, which is how tooling reads your history
reliably instead of guessing.

---

# 16. THE BODY: WHY, NOT WHAT

The diff shows what changed. The body earns its space by recording what the diff cannot:

- the symptom that triggered the change,
- the alternatives you rejected,
- the constraint that shaped the solution,
- how the change was verified.

```text
fix(service): keep the last study session

The parser skipped the final record because the loop stopped at
len(lines) - 1, which was correct before blank lines were stripped.
Removing the sentinel fixed it; a regression test now covers a file
with no trailing newline.

Closes: #57
```

Three sentences. A future reader no longer has to reconstruct the reasoning.

---

# 17. AMENDING BEFORE YOU PUSH

```bash
git commit --amend -m "fix(service): keep the last study session"
git commit --amend --no-edit                 # keep the message, add staged files
git commit --amend --author="Name <email>"   # fix authorship
```

`--amend` **replaces** the commit: new object, new hash, same parent. It is safe only
while the commit is local. Once pushed to a shared branch, amending forces everyone else
to reconcile a history that no longer matches what they have.

---

# 18. INTERACTIVE REBASE

The tool for cleaning a branch before it is shared:

```bash
git rebase -i HEAD~5
```

```text
pick   2f9c1a4 feat(budget): add per-day cost breakdown
squash b71d0e2 wip
reword  9a3c88f fix typo
fixup   c31a7e0 test: cover the breakdown
drop    77aa001 debug print
```

| Verb | Effect |
|---|---|
| `pick` | keep as is |
| `reword` | keep the change, edit the message |
| `edit` | stop so you can amend the content |
| `squash` | merge into the previous commit, combine messages |
| `fixup` | merge into the previous commit, discard this message |
| `drop` | delete the commit |

A clean branch usually reads: one `feat`, one or two `test`, one `docs`, one `chore`.

---

# 19. AUTOSQUASH WORKFLOW

Stop writing "wip" and start writing intent:

```bash
git commit --fixup=2f9c1a4        # message becomes "fixup! feat(budget): …"
git commit --squash=2f9c1a4       # keeps the text for you to merge
git rebase -i --autosquash HEAD~6 # fixups land automatically
```

Set it once so you never think about it again:

```bash
git config --global rebase.autosquash true
```

This is the professional version of "I will clean it up later": the cleanup is queued
at the moment you notice the problem.

---

# 20. THE GOLDEN RULE OF REWRITING

> **Rewrite only what nobody else has pulled.**

```bash
git status -sb          # ahead 3, behind 0: your commits are local, rewriting is safe
```

If a branch is shared:

- `git revert` (new commit that undoes the change) is the honest tool.
- `--force-with-lease` is the only acceptable force, and only on your own feature branch.
- Never force-push `main`.

---

# 21. ENFORCING WITH A `commit-msg` HOOK

A `commit-msg` hook receives the path to the message file and can reject the commit with
a non-zero exit code.

```bash
#!/bin/sh
python "$(git rev-parse --show-toplevel)/MONTH-02-SOFTWARE-ENGINEERING/02-PYTHON-CODE/lesson_02.py" "$1"
```

```bash
chmod +x .git/hooks/commit-msg
```

Hooks live in `.git/hooks`, so they are **not** versioned. Two ways to share them:

- commit the hook to `hooks/commit-msg` and install with `git config core.hooksPath hooks`;
- run `pre-commit` (Day 12) and let it manage hooks like any other dependency.

---

# 22. THE LINTER YOU BUILD TODAY

`lesson_02.py` reads the message and returns findings with a severity and a rule code.

The header is parsed with one regular expression:

```python
HEADER = re.compile(
    r"^(?P<type>[a-z]+)(?:\((?P<scope>[a-z0-9._/-]+)\))?(?P<breaking>!)?: (?P<subject>.+)$"
)
```

| Code | Severity | Rule |
|---|---|---|
| `E000` | error | empty message |
| `E010` | error | `wip`, `fixup!`, `squash!`, `amend!` in the final message |
| `E011` | error | header is not `type(scope): subject` |
| `E012` | error | unknown type |
| `E020` | error | subject longer than 72 |
| `W020` | warning | subject longer than 50 |
| `E021` | error | subject ends with a full stop |
| `E030` | error | subject is not imperative (`added`, `fixes`, …) |
| `E040` | error | missing blank line before the body |
| `W041` | warning | body line longer than 72 |
| `W050` | warning | `BREAKING CHANGE` footer without `!` in the header |
| `W051` | warning | `!` without a `BREAKING CHANGE` footer |

Merge commits and `Revert "…"` headers are exempt from the grammar checks, because Git
writes them itself.

```bash
python lesson_02.py .git/COMMIT_EDITMSG
python lesson_02.py --strict .git/COMMIT_EDITMSG   # warnings fail too
python lesson_02.py --self-test                    # 14 cases, exit 0
```

---

# 23. INSTALLING AND TESTING THE HOOK

```bash
python lesson_02.py --install
```

Then prove it works — a rejected commit is the success condition:

```bash
echo "changed stuff" > notes.txt
git add notes.txt
git commit -m "update stuff"
# ERROR E011 header must read "type(scope): subject" …
# error: failed to commit due to a failing hook
git commit -m "docs: record the day 02 linter run"
```

Do not remove the hook to "quickly commit". Use `--no-verify` deliberately, and treat
each use as a signal that the rule is wrong or the message needs five more seconds.

---

# 24. TEMPLATES AND TOOLING

A template is the cheapest quality gate after the linter:

```bash
git config --global commit.template ~/.gitmessage
```

```text
# type(scope): subject   (max 72, imperative, no full stop)
#
# Why this change is needed:
#
# Refs:
```

Ecosystem tools, in order of cost:

| Tool | Role |
|---|---|
| `git commit --fixup` + `rebase --autosquash` | no dependency, covers most needs |
| `commitizen` | guided message writing (`cz commit`) |
| `commitlint` | Node-based CI linting of the same rules |
| `git-cliff`, `semantic-release` | changelogs and version bumps from history |

The linter you wrote today is enough for this repository; adopt a dependency when a team
needs shared configuration, not before.

---

# 25. MEASURING YOUR OWN HYGIENE

History quality is measurable:

```bash
git log --oneline | wc -l                       # commits
git log --shortstat --oneline | head -6         # size of recent commits
git log --format='%s' | awk '{ print length }' | sort -n | tail -5
git log --format='%s' | grep -Ei '^(wip|fix$|update)' | wc -l
```

What good looks like after a week:

- No commit over ~200 changed lines unless it is a rename or a generated file.
- Zero `wip`/`fix`/`update` subjects.
- Every subject under 72, most under 50.
- A `feat` is accompanied by `test` and often `docs`.

---

# 26. COMMON ANTI-PATTERNS

| Anti-pattern | Why it hurts | Fix |
|---|---|---|
| `git commit -am "stuff"` all day | Mixed intents, untraceable | stage hunk by hunk |
| Committing commented-out code | Becomes permanent | delete it; Git remembers |
| `fix typo` in a feature commit | Hides review-worthy change | separate `docs`/`style` commit |
| "Temporary" debug prints | Leak data, confuse readers | `print` → logger, or drop before push |
| Force-push to shared branch | Breaks everyone's clone | `revert`, or `--force-with-lease` on your branch |
| Rewriting after review | Reviewers lose the diff they approved | add commits, squash at merge time |
| Empty "trigger CI" commits | Noise in permanent history | rebase them away before merging |

---

# 27. CHEAT SHEET

```bash
# stage by intent
git add -p file
git add -N new_file

# inspect what is about to be recorded
git diff --staged
git status -sb

# write and fix the message
git commit -m "feat(scope): subject"
git commit                        # editor + template
git commit --amend --no-edit
git commit --fixup=HEAD
git rebase -i --autosquash HEAD~5

# enforcement
python lesson_02.py --install
python lesson_02.py --self-test
git config rebase.autosquash true
git config commit.template ~/.gitmessage

# audit
git log --oneline -10
git log --format='%s' | awk '{ print length }' | sort -n | tail -5
```

Message template:

```text
type(scope): imperative subject under 72

Why the change is needed, in prose, wrapped at 72.

Refs: #123
```

---

# 28. EXERCISES

1. **Rename pass.** Take one vague subject from your Month 01 capstone history and rewrite
   it as a Conventional Commit. Note what information you had to recover from the diff.
2. **Split three.** Pick a commit that touched more than three files. Recreate it in a
   scratch branch as three atomic commits using `git add -p`, each leaving tests green.
3. **Linter, real use.** Install the hook, then try to commit `wip`, a 90-character
   subject, and `added the parser`. Record the three rejections in your learning log.
4. **Fixup flow.** Make a commit, then `--fixup` it twice, then `rebase -i --autosquash`.
   Confirm the branch ends with exactly one clean commit.
5. **Breaking change.** Write a `feat!` commit with a `BREAKING CHANGE` footer. Run the
   linter with and without `--strict` and explain the difference in one sentence.
6. **Audit.** Run the audit commands in section 25 on this repository. Write down two
   numbers: your longest subject and your count of weak subjects.

---

# 29. ASSESSMENT

Answer without looking back:

1. Give the revert test and the sentence test for atomic commits.
2. Why 50/72 and not 80/100?
3. Two ways a subject stops being imperative — name the words.
4. Which marker makes a breaking change visible in `--oneline`?
5. What does `--fixup` produce, and which command folds it in automatically?
6. When is `git commit --amend` unsafe?
7. Where does a `commit-msg` hook live, and why is that a sharing problem?
8. Which linter rule would catch `fix(parser): added empty input handling` and why?

---

# 30. WHAT COMES NEXT

Day 03 — **Branching: merge versus rebase, and resolving conflicts.**
You will build a feature branch, resolve the same conflict twice — once by merging and
once by rebasing — and keep a history you would show a reviewer.

Today's linter becomes part of the capstone: it is the first gate in the CI pipeline you
write on Day 06.

---

# 31. REVISION NOTES

## The Rules in Seven Lines

```text
one commit = one intent, revertable alone
subject  = type(scope): imperative, < 72 characters
body     = why, wrapped at 72
footer   = BREAKING CHANGE, Refs, Closes, trailers
history  = rewrite before push, revert after
hooks    = enforce, do not remind
audit    = measure, do not guess
```

## The Two Questions Before Every Commit

1. What is the single sentence this commit completes?
2. Reverted alone, does the project stay consistent?

## The Habit

Commit **by intent, not by file**. The index is the tool; `git add -p` is the gesture.

---

# 32. COMPLETION CHECKLIST

- [ ] I can define atomic commits with the revert test and the sentence test.
- [ ] I can stage hunks with `git add -p` and describe what `-N` is for.
- [ ] I can split a mixed working tree into three ordered, green commits.
- [ ] I can write a Conventional Commit header with scope and `!`.
- [ ] I can explain the 50/72 rule and where those widths come from.
- [ ] I know why subjects are imperative and can spot the wrong forms.
- [ ] I can add trailers and know the difference between `Refs` and `Closes`.
- [ ] I can amend and rebase safely, and say when not to.
- [ ] I installed the `commit-msg` hook and saw it reject a bad message.
- [ ] `python lesson_02.py --self-test` exits 0 on my machine.
- [ ] I ran the hygiene audit and wrote down my two numbers.

---

<div align="center">

# SMALL. EXPLAINED. ENFORCED.

### Day 02 — Commit Hygiene

*Nobody reads the diff twice.
Everybody reads the subject once.*

</div>
