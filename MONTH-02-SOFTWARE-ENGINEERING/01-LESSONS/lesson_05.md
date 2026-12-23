<div align="center">

<img src="https://img.shields.io/badge/MONTH_02-SOFTWARE_ENGINEERING-2563EB?style=for-the-badge" />

# DAY 05 — PULL REQUESTS THAT GET REVIEWED

### DESCRIPTION · DIFF SIZE · REVIEW ETIQUETTE

<img src="https://img.shields.io/badge/GIT-2.45-F05032?style=for-the-badge&logo=git&logoColor=white" />
<img src="https://img.shields.io/badge/GIT_HUB-PULL_REQUESTS-181717?style=for-the-badge&logo=github&logoColor=white" />
<img src="https://img.shields.io/badge/WEEK-01_VERSION_CONTROL-8B5CF6?style=for-the-badge" />
<img src="https://img.shields.io/badge/MONTH-02-DAY_05-16A34A?style=for-the-badge" />

<br>

**SMALL DIFF · CLEAR WHY · EVIDENCE**

*A reviewer is not an obstacle between you and `main`.
They are the first reader of work you will have to maintain.*

</div>

---

# TABLE OF CONTENTS

1. Learning Objectives
2. Why Pull Requests Exist
3. What a Reviewer Actually Does
4. The One-Pass PR
5. The Mathematics of Diff Size
6. Splitting a Change That Is Already Too Big
7. The Description Template
8. Writing the "Why"
9. Test Evidence
10. Screenshots and Recordings
11. Commit Hygiene Inside a PR
12. Self-Review Before You Ask
13. Titles and Naming
14. Draft PRs
15. How to Review: Comment Vocabulary
16. How to Review: Reading Order
17. Receiving a Review
18. Latency and Batch Size
19. Merge Strategies in the Forge
20. Branch Protection and Required Checks
21. Automated Review Aids
22. Inheriting a Huge PR
23. Stacked Pull Requests
24. Case Study: Approved in One Pass
25. Anti-Patterns
26. The Pre-Flight Tool You Built
27. Cheat Sheet
28. Exercises
29. Assessment
30. What Comes Next
31. Revision Notes
32. Completion Checklist

---

# 1. LEARNING OBJECTIVES

By the end of today you can:

- Write a PR description a reviewer can act on without asking a single question.
- Keep a diff small enough to review properly, or split one that is not.
- Run a self-review that catches the mistakes reviewers hate.
- Leave review comments that distinguish blocking issues from taste.
- Choose a merge strategy deliberately and explain it.
- Recognise an unreviewable PR from the outside, in under a minute.

---

# 2. WHY PULL REQUESTS EXIST

A pull request is not a permission slip. It is a **place where a change is explained
before it becomes everyone's problem**.

Three things happen there that happen nowhere else:

1. **Context transfer.** Someone else learns why the code looks like this — permanently,
   in the description, not in a chat that scrolls away.
2. **Risk reduction.** A second pair of eyes on the part of the diff the author stopped
   seeing after the third hour.
3. **Record of intent.** Six months later, `git blame` leads to the PR, and the PR says why.

If a PR produces none of those, it is ceremony. The job today is to make sure yours always
produce all three.

---

# 3. WHAT A REVIEWER ACTUALLY DOES

The five-minute triage, in order:

| Minute | Question | Where they look |
|---|---|---|
| 1 | What is this and why now? | PR title and description |
| 2 | How big is it? | "+1,240 / −87 across 46 files" |
| 3 | Does the evidence match the claim? | test output, screenshots |
| 4 | What could break? | file list, migrations, config |
| 5 | Is anything unrelated hiding in here? | the diff, given the size |

Everything after that is detail. Fail any of those five and the review stops — either
silently (no response) or with one question that costs a day.

Your PR's job: make all five answerable without asking you.

---

# 4. THE ONE-PASS PR

The goal is a PR that can be **approved in one reading**:

- **One intent.** The title names it; the diff does it; nothing else is in the diff.
- **Under ~400 changed lines.** Past that, defect detection drops sharply — reviewers
  start skimming, and skimming is where bugs survive.
- **The description answers why.** Not a restatement of the diff.
- **Evidence is included.** The test command and its result, pasted.
- **Self-reviewed.** You have read your own diff and removed the debris.

That last point is the one that separates professionals from everyone else, and it costs
ten minutes.

---

# 5. THE MATHEMATICS OF DIFF SIZE

```text
reviewed 100 lines   → ~90% of defects found
reviewed 300 lines   → ~70%
reviewed 500 lines   → ~50%
reviewed 1000+ lines → effectively a signature, not a review
```

The exact percentages vary by study; the shape does not. Big diffs are approved, not
reviewed — which means the defects are now on `main` with a green tick next to them.

Practical targets:

| Diff | Verdict |
|---|---|
| < 100 lines | ideal, review in minutes |
| 100–400 | normal, still reviewable |
| 400–800 | split it, or justify why not (rename, generated file) |
| > 800 | unreviewable; a reviewer's approval is theatre |

A rename that touches 60 files and changes nothing else is fine — say so in the
description ("mechanical rename, no logic changes") so the reviewer reads one file sample
and trusts the rest.

---

# 6. SPLITTING A CHANGE THAT IS ALREADY TOO BIG

Three workable strategies:

1. **By layer.** `refactor:` (no behaviour change) → `feat:` (behaviour) → `test:`/`docs:`.
   Each is independently reviewable and revertable.
2. **By stack.** PR 1 adds the data model, PR 2 adds the service, PR 3 wires the UI. Each
   targets the previous branch (section 23).
3. **By flag.** Ship the code dark behind a feature flag, then enable it separately. The
   risky part becomes a one-line PR.

Order matters: land the boring mechanical work **first**, so the interesting PR is small
and readable against an already-updated `main`.

---

# 7. THE DESCRIPTION TEMPLATE

```markdown
## What
- feat(report): add csv export

## Why
Finance downloads the table and re-types it into a spreadsheet every Friday.
A CSV export removes the manual step and the transcription errors.

## How it was tested
`python -m pytest -q` → 48 passed
Manual: exported a 10-row report, opened it in Numbers, values matched.

## Risk and rollback
Read-only endpoint; no migration. Rollback: `git revert <hash>`.

Refs: #128
```

Four sections, five lines each. The template is boring on purpose: reviewers know where to
look, so they spend their attention on the code instead of the prose.

---

# 8. WRITING THE "WHY"

The "why" is the only part of the PR that cannot be reconstructed from the code.

Weak:
> Updated the report service.

Strong:
> The Friday export was copied by hand from the HTML table; a course name containing a
> comma shifted every column after it. CSV gives consumers a stable, parseable contract.

Structure that works: **symptom → consequence → decision**. Three sentences, no adjectives.

If you cannot write the "why" in three sentences, the change is probably not understood
well enough to ship yet.

---

# 9. TEST EVIDENCE

Paste the command and the result. Not "tests pass" — the actual line:

```text
$ python -m pytest -q
48 passed in 1.42s
```

For a bug fix, the evidence that matters most is the **failing test you added first**:

```text
$ git stash && python -m pytest tests/test_report.py   # without the fix
1 failed
$ git stash pop && python -m pytest tests/test_report.py
1 passed
```

That pair proves the test covers the bug. Nothing else does.

---

# 10. SCREENSHOTS AND RECORDINGS

For any change a user can see:

- **Before / after**, side by side, same viewport size.
- Light and dark if the product has both.
- A short recording for interaction changes (drag, animation, keyboard flow).

```markdown
| Before | After |
|---|---|
| ![before](https://…/before.png) | ![after](https://…/after.png) |
```

A screenshot in the description is worth more than a paragraph describing a layout.

---

# 11. COMMIT HYGIENE INSIDE A PR

Day 02 applies directly:

- Reviewers read commits in order when the PR is big. Each should stand alone.
- `fixup!` commits are fine **during** development — squash before asking for review.
- A clean series lets a reviewer read commit by commit and approve the earlier ones
  mentally, focusing on the last.

```bash
git rebase -i --autosquash origin/main
git push --force-with-lease
```

If your team squash-merges, individual commits matter less — but the PR title and body
then carry the whole burden, so keep those sharp.

---

# 12. SELF-REVIEW BEFORE YOU ASK

The ten-minute ritual that removes most review comments:

```bash
git diff --check                 # whitespace errors
git diff --stat origin/main      # size sanity check
git diff origin/main             # read it, top to bottom, as a stranger
git log --oneline origin/main..HEAD   # is the story coherent?
```

Ask yourself, in order:

1. Is anything in this diff unrelated to the title?
2. Is there a stray `print`, `TODO`, commented-out block, or temp file?
3. Would a reviewer need to ask me *why* any of this exists?
4. If I only read the description, could I predict the diff?

If the answer to 4 is no, the description is not finished.

---

# 13. TITLES AND NAMING

The PR title becomes the squash commit subject, and often the changelog line:

```text
feat(report): add csv export            ← good
Report changes                          ← what changed?
Update stuff                            ← no
```

Rules: same grammar as Day 02 (type, scope, imperative, < 72), and it must match the
**dominant** intent. If the title needs "and", the PR needs splitting.

Branch name should echo it: `feature/report-csv` for `feat(report): add csv export`.

---

# 14. DRAFT PRS

Open a draft when:

- you want early feedback on the approach before polishing,
- the branch is long-lived and you want CI running,
- you are pair-programming and want a shared link.

```text
Draft → "Ready for review" → review → merge
```

Draft also communicates "do not spend your morning on this yet" — a courtesy that saves
other people's attention.

---

# 15. HOW TO REVIEW: COMMENT VOCABULARY

Prefix comments so intent is unambiguous:

| Prefix | Meaning | Blocks merge? |
|---|---|---|
| `blocking:` | must change before merge | yes |
| `question:` | I do not understand this yet | usually yes |
| `suggestion:` | I would do it differently, your call | no |
| `nit:` | taste, trivial | no |
| `praise:` | this is good, do more of it | no |

Without prefixes, every comment reads as an order. With them, a reviewer can leave fifteen
comments and the author still knows exactly what must change.

Two rules for reviewers:

- Review the **change**, not the person; "this loop can miss the last row" beats "you
  always write off-by-one loops".
- If you would not block a merge over it, say so explicitly.

---

# 16. HOW TO REVIEW: READING ORDER

A repeatable order that finds real bugs:

1. **The description** — does the claim match the title?
2. **The tests** — what behaviour is being promised? Missing tests are a finding.
3. **The smallest file** — usually config, migrations, or an interface change; cheap to
   review and high risk.
4. **The core diff** — now with the promised behaviour in mind.
5. **The leftovers** — debug code, commented blocks, unused imports.

Also check what is *not* in the diff: error paths, empty states, permission checks.

---

# 17. RECEIVING A REVIEW

- **Do not reply to every nit.** Fix or acknowledge; the thread exists to reach agreement,
  not to keep score.
- **Batch the fixes.** Push once, then reply "all addressed in `abc1234`" rather than
  fifteen notifications.
- **Ask for clarification instead of defending.** "I chose X because Y — does that change
  your concern?" ends threads; "it works fine" starts arguments.
- **Mark resolved** only when you have actually changed something or the reviewer agreed.
- **Say thank you, specifically.** "Good catch on the empty state" costs nothing and
  trains the reviewer to keep looking.

If a review thread grows past three exchanges, it is a conversation: move it to a call,
then write the conclusion back into the PR.

---

# 18. LATENCY AND BATCH SIZE

| PR size | Review latency (typical) | Defects found |
|---|---|---|
| small, focused | hours | high |
| medium | a day or two | medium |
| large | "I'll get to it" | low |

Human attention is the scarce resource. The most effective thing you can do for your own
throughput is not writing faster — it is **asking for less at a time**.

Also: unblock the reviewer. If the PR depends on another one, say so and link it; a
reviewer who has to reconstruct the stack stops reviewing.

---

# 19. MERGE STRATEGIES IN THE FORGE

| Strategy | `main` history | Best for |
|---|---|---|
| **Merge commit** | branch shape preserved, two parents | release branches, long features |
| **Squash** | one commit per PR | small PRs, tidy changelog |
| **Rebase and merge** | each commit replayed, linear | teams that curate commits |

Day 03's model applies unchanged: squash discards the individual commits, rebase rewrites
them, merge records the collaboration.

The repository should choose one and enforce it in settings, so nobody has to negotiate
per PR. Whichever you choose, the **PR title and description survive** — make them good.

---

# 20. BRANCH PROTECTION AND REQUIRED CHECKS

What a healthy repository enforces:

- `main` cannot be pushed to directly.
- At least one approving review.
- CI must be green (Day 06).
- Linear history or squash-only, per team choice.
- Stale approvals dismissed when new commits arrive.

These are guardrails, not insults: they make the good default the only default, including
on the day you are tired.

---

# 21. AUTOMATED REVIEW AIDS

Machines handle the mechanical so humans can handle the semantic:

| Aid | Catches |
|---|---|
| formatter check | style debates (removed entirely) |
| linter | unused imports, dead code, complexity |
| unit tests + coverage diff | untested new branches |
| secret scanning | keys committed by accident (Day 04) |
| dependency audit | vulnerable packages |
| commit linter | message grammar (Day 02) |

Rule: if a human has commented on the same class of issue twice, automate it.

---

# 22. INHERITING A HUGE PR

You are asked to review 2,000 lines. Do not read them top to bottom.

1. Ask for a **description with a walkthrough** — the author's own tour.
2. Ask which **commit or file** carries the risk; start there.
3. Read the **tests** to learn the intended behaviour cheaply.
4. Propose splitting: "merge the mechanical half now, the behaviour change after".
5. Review in **sessions**, leaving blocking comments early so the author can work in
   parallel.

Refusing to rubber-stamp is not obstruction; it is the only way the approval means
anything.

---

# 23. STACKED PULL REQUESTS

```text
main ← PR 1 (data model) ← PR 2 (service) ← PR 3 (ui)
```

- Each PR targets the previous branch, so diffs stay small.
- Reviewers see only the increment.
- Merge in order; retarget the next PR as each lands.
- Real cost: when PR 1 changes, PR 2 and 3 need a rebase. Keep stacks shallow (2–3).

Use a stack when a feature genuinely has layers; do not use it to avoid splitting by
intent, which is simpler.

---

# 24. CASE STUDY: APPROVED IN ONE PASS

A real-shaped example, annotated:

```markdown
## What
- feat(report): add csv export to the report command

## Why
Finance copied the HTML table by hand every Friday; a course name containing a comma
shifted every column after it. CSV gives them a stable contract we can keep.

## How it was tested
`python -m pytest -q` → 51 passed (3 new in tests/test_report_csv.py)
Manual: exported a 10-row report with a comma in one course name; opened in Numbers;
7 columns, values aligned.

## Risk and rollback
Read-only path, no schema change. Rollback: `git revert <hash>`.

Refs: #128
```

| Reviewer's minute | What they found |
|---|---|
| 1 | title and description agree; intent is one thing |
| 2 | +118 / −4 across 4 files — readable |
| 3 | test names describe the comma case; output pasted |
| 4 | risk stated as "read-only, no migration" |
| 5 | no unrelated changes |

Approved with two `nit:` comments about naming. Total review time: six minutes. That is
what the ten minutes of self-review bought.

---

# 25. ANTI-PATTERNS

| Anti-pattern | Why it fails | Fix |
|---|---|---|
| "See commit messages" as description | Forces archaeology | write the why |
| 1,500-line "small feature" | Approved unreviewed | split by layer or stack |
| `wip` / typo commits left in | Noise, looks careless | autosquash before review |
| Screenshots missing on UI PRs | Reviewer cannot verify | add before/after |
| Reviewer redesigns the feature in comments | Scope creep, stall | file a follow-up issue |
| Author replies defensively to nits | Costs trust | acknowledge and move on |
| Merging own PR with failing flaky test | Normalises red CI | rerun, then fix the flake |
| Force-pushing during review | Reviewers lose their place | push fix commits, squash at merge |

---

# 26. THE PRE-FLIGHT TOOL YOU BUILT

`lesson_05.py` runs the five-minute triage on your branch before a human sees it.

```bash
python lesson_05.py --repo . --base main
python lesson_05.py --repo . --base main --describe   # also drafts the description
```

| Code | Severity | Checks |
|---|---|---|
| `P001` | FAIL | diff larger than 800 lines |
| `P002` | WARN | diff larger than 400 lines |
| `P003` | WARN | more than 20 files |
| `P004` | FAIL | no commits ahead of base |
| `P005` | WARN | more than 10 commits |
| `P006` | FAIL | commit message not conventional (Day 02 grammar) |
| `P007` | WARN | subject longer than 72 |
| `P008` | WARN | source changed without a test change |
| `P010` | FAIL | secret-looking string in added lines |
| `P011` | WARN | debug print, debugger, `TODO`/`FIXME` added |

Demo output, with a presentable branch next to an unreviewable one:

```text
DEMO 1 · feature/report
  +6 / -3 lines · 2 files · 2 commits
  ready for review: no findings

DEMO 2 · feature/everything
  +602 / -0 lines · 3 files · 1 commits
  WARN P002  diff is 602 lines; reviewers slow down past 400
  FAIL P006  commit message is not conventional: 'update stuff'
  WARN P008  source changed without a test change; say how it was verified
  FAIL P010  possible secret in the diff (credential-looking assignment)
  WARN P011  debug print added: +print("starting")
  → 2 blocking, 3 advisory

PASS   presentable branch has no blocking finding
PASS   messy branch is blocked
PASS   messy branch raised 2 blocking finding(s)
```

Notice what the tool is really doing: it encodes the triage table from section 3 so that
you cannot skip it. Day 06 turns this into a CI job that runs on every PR.

---

# 27. CHEAT SHEET

```bash
# self-review
git diff --check
git diff --stat origin/main
git diff origin/main
git log --oneline origin/main..HEAD

# clean up before asking
git rebase -i --autosquash origin/main
git push --force-with-lease

# pre-flight
python lesson_05.py --repo . --base main --describe

# measuring the change
git diff --numstat origin/main | awk '{ a+=$1; d+=$2 } END { print "+"a" -"d }'
```

Description skeleton:

```markdown
## What
## Why
## How it was tested
## Risk and rollback
Refs: #123
```

---

# 28. EXERCISES

1. **Rewrite a description.** Take a real PR you have opened and rewrite it with the four
   sections. Note what you had to look up — that is what the reviewer would have asked.
2. **Split one PR.** Take a change over 600 lines and divide it into a refactor PR and a
   feature PR, each independently green.
3. **Evidence pair.** For a bug fix, paste the failing test before the fix and the passing
   test after. This is the strongest evidence a description can contain.
4. **Self-review drill.** Open your own diff, read it as a stranger, and list three things
   you would comment on if a colleague wrote it. Fix them before asking.
5. **Pre-flight.** Run `lesson_05.py --repo . --base main` on your capstone branch and
   address every FAIL, then one WARN of your choice.
6. **Review practice.** Review a teammate's (or a public) PR using the five prefixes. Count
   how many comments were truly blocking.

---

# 29. ASSESSMENT

1. List the five things a reviewer decides in their first five minutes.
2. Why does defect detection collapse past a few hundred lines?
3. Name three ways to split a change that is already too large.
4. What belongs in "How it was tested" beyond the word *tested*?
5. Which comment prefixes block a merge, and which do not?
6. What is a stacked PR, and what is its main cost?
7. What does the PR title survive into after a squash merge?
8. Which pre-flight finding would have caught a committed API key?

---

# 30. WHAT COMES NEXT

Day 06 — **CI with GitHub Actions: run the checks, block the merge.**
You will turn the commit linter (Day 02), the branching lab (Day 03) and today's pre-flight
checker into a workflow that runs on every pull request and refuses to go green when the
history is not reviewable.

---

# 31. REVISION NOTES

## The Rules in Seven Lines

```text
one intents per PR
under 400 lines, or split by layer / stack / flag
describe what · why · how tested · risk
paste the command and its result
self-review before asking
prefix comments: blocking / question / suggestion / nit / praise
review the change, never the person
```

## The Two Questions Before Requesting Review

1. Would I approve this if a colleague wrote it?
2. Can a reviewer predict the diff from my description?

---

# 32. COMPLETION CHECKLIST

- [ ] I can state the five-minute triage and where each answer comes from.
- [ ] I keep my PRs under ~400 changed lines, or say why not.
- [ ] I can split a large change three different ways.
- [ ] My descriptions have what / why / how tested / risk.
- [ ] I paste the command and the result, not the word "tested".
- [ ] I run the self-review ritual before every request.
- [ ] I use `blocking:` / `nit:` / `suggestion:` in reviews.
- [ ] I know my repository's merge strategy and why it was chosen.
- [ ] `python lesson_05.py` exits 0 on my machine.
- [ ] I ran the pre-flight checker on a real branch.

---

<div align="center">

# SMALL DIFF. CLEAR WHY. EVIDENCE.

### Day 05 — Pull Requests That Get Reviewed

*An approval means someone read your work.
Everything on this page exists to make that sentence true.*

</div>
