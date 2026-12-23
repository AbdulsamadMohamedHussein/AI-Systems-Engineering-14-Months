<div align="center">

<img src="https://img.shields.io/badge/MONTH_02-SOFTWARE_ENGINEERING-2563EB?style=for-the-badge" />

# DAY 03 — BRANCHING AND INTEGRATION

### MERGE · REBASE · CONFLICT RESOLUTION

<img src="https://img.shields.io/badge/GIT-2.45-F05032?style=for-the-badge&logo=git&logoColor=white" />
<img src="https://img.shields.io/badge/WEEK-01_VERSION_CONTROL-8B5CF6?style=for-the-badge" />
<img src="https://img.shields.io/badge/MONTH-02-DAY_03-16A34A?style=for-the-badge" />

<br>

**DIVERGE · INTEGRATE · EXPLAIN**

*A branch is a pointer. A merge is a decision. A conflict is a question
Git politely refuses to answer for you.*

</div>

---

# TABLE OF CONTENTS

1. Learning Objectives
2. A Branch Is a Pointer
3. The Three Shapes of Integration
4. Fast-Forward
5. Three-Way Merge and the Merge Base
6. What the Merge Commit Records
7. Reading the Graph
8. `--no-ff`: Forcing a Merge Commit
9. Squash Merge
10. Rebase: Replaying Commits
11. What Rebase Actually Rewrites
12. Rebase or Merge: The Decision Table
13. The Golden Rule, With Consequences
14. `fetch`, `pull`, and `pull.rebase`
15. Conflicts: What Git Writes
16. Reading a Conflict Hunk
17. Resolving Well
18. Aborting and Continuing
19. Proving the Resolution
20. Branch Naming and Lifetime
21. Short-Lived Branches
22. Cherry-Pick
23. Remote Branches
24. Worktrees
25. The Lab You Just Ran
26. Common Mistakes
27. Cheat Sheet
28. Exercises
29. Assessment
30. What Comes Next
31. Revision Notes
32. Completion Checklist

---

# 1. LEARNING OBJECTIVES

By the end of today you can:

- Predict which of the three merge shapes a given branch pair will produce.
- Explain the difference between a merge commit and a rebased commit in terms of the
  object graph, not the vibes.
- Choose merge or rebase deliberately, and justify the choice in a review.
- Read conflict markers without panic and resolve them so both intents survive.
- Use `--abort`, `--continue` and `--skip` correctly under pressure.
- Notice when a conflict resolution has silently broken the code around it.

---

# 2. A BRANCH IS A POINTER

Day 01 established the model: a commit is an immutable object with a parent pointer, and
a branch is a 41-byte file holding one hash.

```bash
cat .git/refs/heads/main       # 9b0ab11c… one hash, nothing more
git switch -c feature/report   # copy that hash into a new file
git switch main                # HEAD points at a different file
```

Two consequences follow, and everything today is built on them:

1. **Branches are free.** Creating one copies a hash. No files move, nothing is compiled.
2. **Switching rewrites your working tree** to match the commit the branch points at,
   which is why uncommitted work can block a switch.

---

# 3. THE THREE SHAPES OF INTEGRATION

When you bring branch B into branch A, Git produces one of three shapes:

| Shape | When | Result |
|---|---|---|
| **Fast-forward** | A has not moved since B split off | pointer slides, no new commit |
| **Three-way merge** | both sides moved | new commit with two parents |
| **Rebase** | you ask for it | B's commits are replayed on A, new hashes, linear history |

Squash merge is a fourth option offered by hosting platforms: all of B becomes **one**
commit on A with one parent, and B's individual commits are discarded from A's history.

---

# 4. FAST-FORWARD

```text
A --- B            main
      \
       C --- D     feature
```

`main` has not moved, so Git can simply move the pointer:

```bash
git switch main
git merge --ff-only feature     # refuses instead of merging if main has moved
```

```text
A --- B --- C --- D   main, feature
```

Nothing is recorded about *when* the integration happened — because nothing needed to be.
There is no merge commit, no second parent, and `git log` stays linear.

`--ff-only` is the professional spelling: it fails loudly when a real merge would be
required, so you never get an accidental merge commit in a release branch.

---

# 5. THREE-WAY MERGE AND THE MERGE BASE

```text
A --- B --- E       main
      \
       C --- D      feature
```

Both sides moved. Git finds the **merge base** — the best common ancestor, here `A` — and
compares three things:

| Side | Commit | Meaning |
|---|---|---|
| base | `A` | what both sides started from |
| ours | `E` | what main became |
| theirs | `D` | what the feature became |

A file changed only on one side: take that side. Changed on both sides: conflict. That
three-point comparison is literally why it is called a three-way merge.

```bash
git merge-base main feature      # the base hash, when you want to know "where did we split?"
git merge feature
```

---

# 6. WHAT THE MERGE COMMIT RECORDS

```text
*   M   merge: feature/report into main
|\
| * D   feat: add the report command
* | E   fix: keep the last session
|/
* A     feat: start the tracker
```

`M` has **two parents** (`E` and `D`) and a tree that contains both histories. It records:

- that an integration happened,
- when it happened,
- which two lines of development met.

This is the one thing rebase cannot give you: evidence of collaboration. Some teams want
it, some consider it noise. Both are defensible — as long as the team agrees.

---

# 7. READING THE GRAPH

```bash
git log --graph --oneline --decorate --all
git log --graph --oneline main..feature     # only what feature adds
git log --oneline main..feature             # commits on feature missing from main
git log --oneline feature..main             # the reverse
```

| Marker | Meaning |
|---|---|
| `*` | a commit on the current line |
| `|\` `|/` | where a branch left or joined |
| `HEAD -> main` | where you are |
| `tag: v0.3.0` | decorated refs |

Two-dot ranges (`main..feature`) answer "what am I about to integrate?" — the question you
should ask before every merge.

---

# 8. `--no-ff`: FORCING A MERGE COMMIT

```bash
git merge --no-ff feature -m "merge: feature/report into main"
```

Even when a fast-forward is possible, this creates a merge commit. Why:

- the feature stays visible as a unit in `git log --first-parent`,
- reverting the whole feature is one `git revert -m 1`,
- release branches keep a clean "what shipped" line.

`--ff-only` and `--no-ff` are opposites, and both exist to remove accident from the
process. Configure your default per branch type rather than typing it from memory:

```bash
git config --global merge.ff only       # safest default locally
```

---

# 9. SQUASH MERGE

```text
feature:  C --- D --- E
main:     A --- B --- S
```

`S` contains all of feature's changes in a single commit, with **one parent**. The
individual commits `C`, `D`, `E` stay reachable only through the pull request, not through
`main`.

Trade-offs:

| Gain | Cost |
|---|---|
| Tidy linear `main` | Loses per-commit reasoning and `bisect` granularity |
| Cheap revert of a whole feature | Blame points at one giant commit |
| No "fix typo" commits in history | Author attribution collapses to one author |

Squash is a good default for small PRs and a bad one for a 40-commit refactor whose
intermediate steps carry meaning. Decide by whether the steps matter later.

---

# 10. REBASE: REPLAYING COMMITS

Rebase takes each commit on your branch, computes its **patch**, and re-applies that patch
on top of another base:

```bash
git switch feature
git rebase main
```

```text
before:   A --- B --- E          main
               \
                C --- D          feature

after:    A --- B --- E --- C' --- D'    feature
```

`C'` and `D'` are **new commits** — different hashes, different parents, same content
(usually). The old `C` and `D` become unreachable and are eventually garbage-collected.

The value: history reads as if the feature had been written after the latest main, which
makes review and `bisect` simpler. The cost: you have rewritten objects that other people
may already have.

---

# 11. WHAT REBASE ACTUALLY REWRITES

| Field | Changes? |
|---|---|
| Parents | yes — now the new base |
| Commit hash | yes — hash covers parents |
| Author name/date | no — preserved |
| Committer name/date | **yes** — you are the committer now |
| Tree (content) | no, unless a conflict forced a different resolution |

That last row matters: a rebase conflict is a real decision, and the resolution you choose
becomes the content of `C'`. Two people rebasing the same branch can produce two different
histories.

---

# 12. REBASE OR MERGE: THE DECISION TABLE

| Situation | Choose | Why |
|---|---|---|
| Local branch, nobody has pulled it | **rebase** | clean history, zero cost |
| Shared branch (others have it) | **merge** or `revert` | rewriting breaks their clones |
| Long-running feature vs moving main | **merge periodically**, rebase before final integration | stay current without rewriting shared commits |
| Release branch | **merge --no-ff** | visible integration points, easy revert |
| Small PR into a squash-friendly repo | **squash merge** | one tidy commit on main |
| Emergency hotfix | **merge**, then `revert` if wrong | never rewrite a tag or release |

The honest answer in a team context: follow the repository's rule, and make the rule
written rather than tribal.

---

# 13. THE GOLDEN RULE, WITH CONSEQUENCES

> **Never rebase commits that exist outside your machine.**

What "breaks" when you do:

1. A teammate's `git pull` sees two different commits with the same content and tries to
   merge them, producing duplicates.
2. Their local branch has commits that no longer exist upstream; their next push is
   rejected or forceable.
3. Review comments and CI results are attached to hashes that no longer exist.

Safe checks before rewriting:

```bash
git status -sb          # "ahead 3" and no "behind"/shared marker
git log --oneline @{u}..HEAD   # what is local-only
```

If a shared commit must be undone, use `git revert`: a new commit that reverses the
change, leaving history intact and honest.

---

# 14. `fetch`, `pull`, AND `pull.rebase`

```bash
git fetch origin              # download, change nothing local
git pull                      # fetch + merge (default)
git pull --rebase             # fetch + rebase your local commits on top
```

`fetch` is the safe verb: it updates remote-tracking refs (`origin/main`) and leaves your
branches alone, so you can inspect before integrating.

Set the behaviour once:

```bash
git config --global pull.rebase true          # rebase your local work by default
git config --global pull.ff only              # or refuse to merge behind your back
```

Also useful:

```bash
git fetch --prune            # delete remote-tracking refs for deleted branches
git branch -vv               # which local branch tracks what, ahead/behind
```

---

# 15. CONFLICTS: WHAT GIT WRITES

A conflict is not an error; it is Git declining to guess. It writes markers into the file:

```text
<<<<<<< HEAD
buffer = 20
=======
buffer = 15
>>>>>>> feature/buffer-15
```

| Marker | Side |
|---|---|
| `<<<<<<< HEAD` | what your current branch has ("ours") |
| `=======` | separator |
| `>>>>>>> feature/…` | what you are merging in ("theirs") |
| `|||||||` | only with `merge.conflictStyle=diff3`: the common ancestor |

Once a file is conflicted, `git status` shows it under *Unmerged paths* and refuses to
commit until every path is resolved.

---

# 16. READING A CONFLICT HUNK

Read the whole hunk before editing. Three common shapes:

**Same line, two values.** Decide the value, or combine them. Often the answer is a third
option neither side wrote.

**Adjacent lines.** Both changes are compatible; Git just cannot prove it. Keep both.

**Structural conflict.** One side renamed the function, the other added a call. The text
may merge cleanly and still be wrong — this is where testing matters more than markers.

Set a more informative style once:

```bash
git config --global merge.conflictStyle zdiff3   # shows the base as well
```

---

# 17. RESOLVING WELL

```bash
git status                    # list unmerged files
# edit the file: remove markers, keep the correct intent
git add path/to/file          # marks it resolved
git commit                    # merge: uses the prepared message
git commit --no-edit          # accept the default merge message
```

Useful during resolution:

```bash
git checkout --ours path      # take your side wholesale (dangerous, fast)
git checkout --theirs path    # take their side
git diff --name-only --diff-filter=U   # only the conflicted files
```

Then, the habit that separates professionals: **run the tests before you commit the
merge**. A cleanly resolved file that fails the suite is a worse outcome than a conflict.

`rerere` (reuse recorded resolution) remembers how you fixed a hunk, which helps while
rebasing the same conflict repeatedly:

```bash
git config --global rerere.enabled true
```

---

# 18. ABORTING AND CONTINUING

| Command | Situation | Effect |
|---|---|---|
| `git merge --abort` | mid-merge | restore the pre-merge state |
| `git rebase --abort` | mid-rebase | restore the pre-rebase branch |
| `git rebase --continue` | conflict resolved with `git add` | proceed to the next commit |
| `git rebase --skip` | this commit became empty or is unwanted | drop it, continue |
| `git merge --continue` | after `git add` | commit the merge |

`--abort` is always available and always safe: it returns you to the commit you started
from. Knowing that is what makes conflicts non-scary.

---

# 19. PROVING THE RESOLUTION

A conflict resolution is code. Treat it like code:

```bash
python -m pytest -q          # or make test
git diff --staged            # the exact tree you are about to record
git log --graph --oneline -5 # confirm the shape you intended
```

For a rebase, `git range-diff main...HEAD` compares the pre- and post-rebase patch series,
so you can prove nothing was lost.

---

# 20. BRANCH NAMING AND LIFETIME

```
feature/report-json     fix/session-drop      chore/deps      docs/month-02-day-03
```

- Prefix with intent, then a short slug: `type/short-slug`.
- One branch, one purpose; delete it after merge.
- Long-lived branches are a sign of unclear ownership — the exception is a release branch.

```bash
git branch -d feature/report-json       # safe delete, refuses if unmerged
git branch -D feature/report-json       # force delete, after you are certain
git push origin --delete feature/report-json
```

---

# 21. SHORT-LIVED BRANCHES

The longer a branch lives, the more main moves, and the worse the eventual integration:

| Branch age | Typical conflict size | Merge shape |
|---|---|---|
| hours | none | fast-forward |
| days | one or two files | small three-way merge |
| weeks | many files, structural | painful resolution, risky |

Work small, integrate often. If a feature must be long, ship it behind a flag and merge
the pieces incrementally rather than keeping a branch open for a month.

---

# 22. CHERRY-PICK

```bash
git cherry-pick 9a3c88f          # copy one commit onto the current branch
git cherry-pick -x 9a3c88f       # record "(cherry picked from …)" in the message
```

Legitimate uses: backporting a hotfix to a release branch, rescuing a commit stranded on
an abandoned branch.

Smell: cherry-picking a dozen commits one by one from a branch you should simply merge.
That produces duplicate content with different hashes, which no tool can reconcile.

---

# 23. REMOTE BRANCHES

```bash
git fetch origin                     # update origin/* refs
git switch -c fix/x origin/fix/x     # start from a remote branch
git branch -u origin/main            # set upstream for the current branch
git remote show origin               # what tracks what, and what is stale
git fetch --prune                    # drop refs for branches deleted on the remote
```

Remember the model: `origin/main` is a **local cache** of the remote state, updated by
`fetch`. Nothing about your working tree changes until you merge, rebase, or switch.

---

# 24. WORKTREES

One repository, several checked-out directories — the cure for "I need to test main while
mid-feature":

```bash
git worktree add ../hotfix main      # a second directory on a different branch
git worktree list
git worktree remove ../hotfix
```

No stashing, no switching, no losing your place. Each worktree has its own index and
working tree but shares `.git` objects, so branches cannot be checked out twice.

---

# 25. THE LAB YOU JUST RAN

`lesson_03.py` builds four throwaway repositories and asserts the shape of each history:

| Lab | What it proves | Assertion |
|---|---|---|
| 1 | fast-forward | HEAD equals the feature tip, one parent, two commits |
| 2 | three-way merge | HEAD has two parents, four commits |
| 3 | rebase | one parent, three commits, feature hash rewritten, base is an ancestor |
| 4 | conflict | merge fails with markers, resolution yields two parents and the chosen value |

Run it:

```bash
python MONTH-02-SOFTWARE-ENGINEERING/02-PYTHON-CODE/lesson_03.py
```

Output, abbreviated:

```text
*   7c404d9 (HEAD -> main) merge: feature/report into main
|\
| * 3a2c2fe (feature/report) feat: add the report command
* | 7682794 fix: keep the last session
|/
* 1d0f0d2 feat: start the tracker

------------------------------------------------------------
PASS   fast-forward
PASS   three-way merge
PASS   rebase
PASS   conflict
------------------------------------------------------------
All four histories matched their expected shape.
```

The assertions are the lesson: "a merge commit has two parents" stops being trivia when a
script checks it. Read the helper functions — `parents()`, `count()`, `graph()` — they are
the same questions you should ask of your own repository.

---

# 26. COMMON MISTAKES

| Mistake | Consequence | Fix |
|---|---|---|
| Rebasing a shared branch | Everyone's clone diverges | `revert` instead; rebase only local work |
| `git checkout --ours` to "fix" a conflict | Silently drops the other side's work | resolve hunk by hunk |
| Committing a merge without running tests | Broken main from a clean-looking file | test before `git commit` |
| Letting a branch live for weeks | Structural conflicts, risky merge | short branches, merge main in regularly |
| Deleting a branch before merging | Lost work (recoverable only via reflog) | `-d` refuses; trust it |
| `pull` on a dirty tree | Confusing partial merges | commit or stash first |
| Squash-merging a 40-commit refactor | Loses the reasoning steps | merge with `--no-ff` instead |

---

# 27. CHEAT SHEET

```bash
# branches
git switch -c feature/x
git branch -vv
git branch -d feature/x

# integration
git merge --ff-only feature/x
git merge --no-ff feature/x -m "merge: feature/x into main"
git rebase main
git rebase -i HEAD~3
git cherry-pick -x <hash>

# when it goes wrong
git merge --abort
git rebase --abort
git rebase --continue
git rebase --skip

# inspect
git log --graph --oneline --decorate --all
git log --oneline main..feature/x
git merge-base main feature/x
git diff --name-only --diff-filter=U

# remotes
git fetch --prune
git pull --rebase
git config --global pull.rebase true
git config --global rerere.enabled true
git worktree add ../hotfix main
```

---

# 28. EXERCISES

1. **Predict first.** Create two branches from the same commit, commit on both, then write
   down which merge shape you expect before running `git merge`. Check yourself.
2. **Both ways.** Resolve the same conflict twice: once with `merge`, once by `rebase`.
   Compare the resulting `git log --graph --oneline --all` and write two sentences on the
   difference.
3. **`--ff-only` discipline.** Set `merge.ff only` and try to merge a diverged branch.
   Record the error message and what Git is protecting you from.
4. **Squash audit.** Squash-merge a three-commit branch, then run `git log --oneline main`
   and `git bisect` mentally: what did you lose?
5. **Proof of resolution.** Deliberately resolve a conflict wrongly (drop a needed line),
   run the tests, and note how you found it. This is the lesson inside the lesson.
6. **`range-diff`.** Rebase a branch, then run `git range-diff main...HEAD` and explain
   what the tool compared.

---

# 29. ASSESSMENT

1. Define the merge base and say why the merge is called *three-way*.
2. How many parents does a fast-forward result have, and how many does a merge commit have?
3. What exactly changes about a commit when it is rebased — name three fields.
4. When is `git merge --ff-only` the right command, and what does it refuse to do?
5. Name the four conflict states during a rebase and the command that leaves each.
6. Why is `git revert` preferred over history rewriting on a shared branch?
7. What does squash merge delete from `main`'s history, and what does it keep?
8. Which command shows only the commits `feature` has that `main` lacks?

---

# 30. WHAT COMES NEXT

Day 04 — **Undo without fear: `restore`, `reset`, `revert`, `reflog`.**
You will recover a deleted branch, unstage a wrong file, and undo a pushed commit the way
a team can live with. Today's graph reading is the prerequisite: `reset` only makes sense
once you can see where branches point.

---

# 31. REVISION NOTES

## The Model in Six Lines

```text
branch    = pointer to a commit
merge     = new commit with two parents
rebase    = replay patches onto a new base, new hashes
conflict  = Git declining to guess, not an error
rewrite   = safe locally, harmful once shared
revert    = honest undo for shared history
```

## The Two Questions Before Integrating

1. Has anyone else pulled this branch? (If yes: merge, do not rebase.)
2. Did I run the tests on the merged tree? (If no: do not commit yet.)

---

# 32. COMPLETION CHECKLIST

- [ ] I can explain the three integration shapes without notes.
- [ ] I can point at the merge base in a real graph.
- [ ] I know how many parents a merge commit has and can prove it with `rev-list`.
- [ ] I can say when `--ff-only` and `--no-ff` are the right tools.
- [ ] I can rebase a local branch and explain which hashes changed.
- [ ] I can resolve a conflict keeping both intents, then prove it with tests.
- [ ] I can abort a merge and a rebase without losing work.
- [ ] I know why rewriting a shared branch is harmful, concretely.
- [ ] `python lesson_03.py` exits 0 on my machine.
- [ ] I completed at least two exercises and logged the results.

---

<div align="center">

# DIVERGE. INTEGRATE. EXPLAIN.

### Day 03 — Branching and Integration

*A merge says two lines of work met.
A rebase says they were written one after the other.
Only one of those is true — choose the one your team can defend.*

</div>
