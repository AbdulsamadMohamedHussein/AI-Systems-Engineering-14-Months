<div align="center">

<img src="https://img.shields.io/badge/MONTH_02-SOFTWARE_ENGINEERING-2563EB?style=for-the-badge" />

# DAY 04 — UNDO WITHOUT FEAR

### RESTORE · RESET · REVERT · REFLOG

<img src="https://img.shields.io/badge/GIT-2.45-F05032?style=for-the-badge&logo=git&logoColor=white" />
<img src="https://img.shields.io/badge/WEEK-01_VERSION_CONTROL-8B5CF6?style=for-the-badge" />
<img src="https://img.shields.io/badge/MONTH-02-DAY_04-16A34A?style=for-the-badge" />

<br>

**KNOW THE AREA · CHOOSE THE TOOL · KEEP THE PROOF**

*Nothing in Git is destroyed by a mistake. Things are destroyed by
not knowing which of the three areas you were pointing at.*

</div>

---

# TABLE OF CONTENTS

1. Learning Objectives
2. The Three Areas
3. The Undo Map
4. `restore`: File-Level Undo
5. `restore --source`: A File From Another Commit
6. `reset --soft`: Move the Branch, Keep Everything
7. `reset --mixed`: Move the Branch, Empty the Index
8. `reset --hard`: Move the Branch, Discard the Files
9. `revert`: The Public Undo
10. Reverting a Merge Commit
11. Choosing the Right Command
12. `reflog`: The Safety Net
13. Recovering a Deleted Branch
14. Recovering From a Bad Rebase
15. Dangling Commits and `fsck`
16. `stash`: Parking Work
17. `stash` Variants
18. `clean`: Removing Untracked Files
19. Recording Deletions
20. The Lab You Just Ran
21. Case Study: Committed to `main` by Mistake
22. Case Study: `reset --hard` Disaster
23. Case Study: A Secret in a Commit
24. Case Study: Force-Push Collision
25. Common Mistakes
26. The Emergency Playbook
27. Cheat Sheet
28. Exercises
29. Assessment
30. What Comes Next
31. Revision Notes
32. Completion Checklist

---

# 1. LEARNING OBJECTIVES

By the end of today you can:

- Name the three areas and say which one each undo command changes.
- Pick between `restore`, `reset` and `revert` in under five seconds.
- Undo a commit that is already pushed without breaking anyone else.
- Recover a commit lost to `reset --hard`, a deleted branch, or a bad rebase.
- Park and restore work with `stash` without losing an afternoon.
- Explain why "Git deleted my work" is almost never true.

---

# 2. THE THREE AREAS

Every undo question is really a question about **where** the change lives.

```text
working tree          the files you edit
     │  git add
     ▼
index (staging)       the snapshot the next commit will use
     │  git commit
     ▼
HEAD / branch         the commit the branch points at
```

| Area | What it holds | Which command touches it |
|---|---|---|
| Working tree | your unsaved edits | `restore`, `clean`, `reset --hard` |
| Index | what is staged | `restore --staged`, `reset` |
| HEAD / branch | the commit history | `reset`, `revert`, `rebase`, `commit --amend` |

Learn this diagram and the rest of today is mechanical. Guess at it and every undo feels
like a coin flip.

---

# 3. THE UNDO MAP

| I want to… | Command | Safe on pushed commits? |
|---|---|---|
| Discard edits to one file | `git restore file` | yes (nothing pushed changed) |
| Unstage a file, keep the edit | `git restore --staged file` | yes |
| Change the last commit message | `git commit --amend` | only if not pushed |
| Undo the last commit, keep changes staged | `git reset --soft HEAD~1` | only if not pushed |
| Undo the last commit, keep changes unstaged | `git reset HEAD~1` | only if not pushed |
| Undo the last commit and the changes | `git reset --hard HEAD~1` | only if not pushed |
| Undo a pushed commit, keep history | `git revert <hash>` | **yes — this is the tool** |
| Get back a commit I just destroyed | `git reflog` + `reset --hard` | yes, local |
| Get back a deleted branch | `git branch name <hash>` from reflog | yes, local |
| Park uncommitted work | `git stash push` | yes |

The line down the middle is the whole lesson: **before push, rewrite; after push,
revert.**

---

# 4. `restore`: FILE-LEVEL UNDO

```bash
git restore notes.txt                 # working tree: throw away my edits
git restore --staged notes.txt        # index: unstage, keep the edit on disk
git restore --staged --worktree notes.txt   # both: back to HEAD exactly
git restore .                         # every modified file (be careful)
```

`restore` is the modern verb for what `git checkout -- file` used to do. It never moves
`HEAD`, so it can never lose a commit — the worst case is losing unsaved edits, which is
why it takes no `--force`.

Check before you discard:

```bash
git diff notes.txt        # what you are about to throw away
git status -s             # M = modified, ?? = untracked
```

---

# 5. `restore --source`: A FILE FROM ANOTHER COMMIT

```bash
git restore --source=HEAD~2 notes.txt        # the file as it was two commits ago
git restore --source=main config/settings.py # take main's version of one file
git restore --source=9a3c88f -- notes.py app.py
```

This is the surgical answer to "I need this one file from that branch" — no merge, no
checkout of the whole tree, no disturbance to the rest of your work.

`git show 9a3c88f:notes.txt > notes.txt` does the same thing with a redirect if you prefer
to see the content first.

---

# 6. `reset --soft`: MOVE THE BRANCH, KEEP EVERYTHING

```bash
git reset --soft HEAD~1
```

| Area | Before | After |
|---|---|---|
| HEAD | commit 3 | commit 2 |
| Index | commit 3's tree | **unchanged** — the changes are staged |
| Working tree | commit 3's files | unchanged |

Use it to **recombine commits**: undo two commits and commit them again as one, with a
better message.

```bash
git reset --soft HEAD~3
git status            # all three commits' changes now staged
git commit -m "feat(budget): add the whole breakdown"
```

Nothing is lost: the old commits still exist in the reflog for 90 days.

---

# 7. `reset --mixed`: MOVE THE BRANCH, EMPTY THE INDEX

```bash
git reset HEAD~1          # --mixed is the default
```

| Area | Before | After |
|---|---|---|
| HEAD | commit 3 | commit 2 |
| Index | commit 3's tree | **reset to commit 2** |
| Working tree | commit 3's files | unchanged — edits are still on disk |

This is the "uncommit but keep working" command. You get your files back as **unstaged**
changes, ready to be split into cleaner commits (Day 02) or discarded.

> `git reset` without a mode is `--mixed`. The default is the one people forget, and it is
> usually the one they wanted.

---

# 8. `reset --hard`: MOVE THE BRANCH, DISCARD THE FILES

```bash
git reset --hard HEAD~1
git reset --hard origin/main        # the "make my branch match the remote" command
```

| Area | Before | After |
|---|---|---|
| HEAD | commit 3 | commit 2 |
| Index | commit 3's tree | reset |
| Working tree | commit 3's files | **overwritten — uncommitted edits are gone** |

Two honest warnings:

1. **Untracked files survive** `reset --hard`. `git clean -fd` removes those.
2. **Committed work is not gone.** It is unreachable, not deleted; the reflog still points
   at it (section 12). Only `git gc` after the reflog expires makes it truly disappear.

---

# 9. `revert`: THE PUBLIC UNDO

```bash
git revert 9a3c88f              # open the editor for the message
git revert --no-edit 9a3c88f    # accept "Revert …"
git revert HEAD                 # undo the latest commit
git revert A^..B                # undo a range, newest first
```

`revert` creates a **new commit** whose patch is the inverse of the target. History is not
rewritten, so anyone who already has the branch simply pulls and stays consistent.

| | `reset` | `revert` |
|---|---|---|
| Adds a commit? | no, removes | yes |
| Rewrites history? | yes | no |
| Safe on shared branches? | no | **yes** |
| Good for | local cleanup | published mistakes |

A revert can conflict — usually because later commits touched the same lines. Resolve it
like any merge conflict (Day 03), then `git revert --continue`.

---

# 10. REVERTING A MERGE COMMIT

A merge has two parents, so Git must be told which line of history to keep:

```bash
git revert -m 1 <merge-hash>     # -m 1 = keep the first parent (usually main)
```

Then be aware of the trap: reverting a merge does **not** remove the branch's commits from
the repository. If you later merge that same branch again, Git considers those commits
already merged and will not re-apply them. The usual remedy is to revert the revert, or to
merge a fresh branch containing the fix.

---

# 11. CHOOSING THE RIGHT COMMAND

```text
Is the commit pushed?
├── no  → do I want the changes back?
│         ├── yes, staged    → reset --soft
│         ├── yes, unstaged  → reset (mixed)
│         └── no             → reset --hard  (then verify with reflog)
└── yes → revert <hash>
```

Two extra rules:

- Only the message is wrong → `commit --amend` (before push).
- Only some files are wrong → `restore --source=<good-commit> <file>`, then commit.

---

# 12. `reflog`: THE SAFETY NET

The reflog is a local log of **every time `HEAD` moved**, including moves you regret.

```bash
git reflog                       # HEAD movements, newest first
git reflog show main             # movements of one branch
git reflog --date=iso | head -20
```

```text
9b0ab11 HEAD@{0}: reset: moving to HEAD~2
3a2c2fe HEAD@{1}: commit: feat: raise the buffer again
c1d0f7a HEAD@{2}: commit: feat: raise the buffer
```

To go back:

```bash
git reset --hard HEAD@{1}        # the state before the last movement
git reset --hard 3a2c2fe         # or by hash, which you can read in the log
```

Facts worth memorising:

- It is **local only** — the reflog is not pushed, not shared, not in the repository.
- Default retention is **90 days** for reachable entries, 30 for unreachable ones
  (`gc.reflogExpire`), so "last week" is comfortably recoverable.
- It is the answer to almost every "I lost my work" message in every team chat.

---

# 13. RECOVERING A DELETED BRANCH

Deleting a branch removes a **pointer**, not the commits.

```bash
git branch -D feature/lost        # the pointer is gone
git reflog | grep "feature/lost"  # find its last commit
git branch feature/lost 3a2c2fe   # recreate the pointer
```

If the reflog no longer mentions it, look at `HEAD`'s reflog — commits made while that
branch was checked out are recorded there. As a last resort, `git fsck --lost-found`
(section 15).

This is why the professional answer to "I deleted the wrong branch" is a shrug and ten
seconds of work.

---

# 14. RECOVERING FROM A BAD REBASE

A rebase rewrites commits; the pre-rebase state is in `ORIG_HEAD` and the reflog.

```bash
git reflog                       # "rebase (start)" / "rebase (finish)" markers
git reset --hard ORIG_HEAD       # the one-command undo for a rebase or merge
```

`ORIG_HEAD` is set by `merge` and `rebase` exactly for this purpose. It is also reachable
as `HEAD@{n}` if you have moved several times since.

Mid-rebase, before it finishes: `git rebase --abort` (Day 03) is the cleaner exit.

---

# 15. DANGLING COMMITS AND `fsck`

When the reflog no longer references a commit, it becomes dangling but is still on disk
until garbage collection.

```bash
git fsck --lost-found            # lists dangling commits and blobs
git show <dangling-hash>         # inspect before rescuing
git branch rescue <dangling-hash>
```

`git gc --prune=now` is what actually deletes them — and it is why "run gc" should never
be a casual suggestion on a machine where someone is mid-disaster.

---

# 16. `stash`: PARKING WORK

```bash
git stash push -m "half-done report"   # park tracked changes
git stash list                          # what is parked
git stash show -p stash@{0}             # the diff before you apply it
git stash pop                           # apply and drop
git stash apply                         # apply and keep the entry
git stash drop stash@{0}                # throw one away
git stash clear                         # throw all away (asks nothing)
```

Use it when a switch or pull is blocked by dirty files and the work is not ready to
commit. Prefer a real commit when the work is meaningful — a stash has no branch, no
message discipline, and no place in `git log`.

---

# 17. `stash` VARIANTS

| Command | Includes |
|---|---|
| `git stash push` | tracked modifications |
| `git stash push -u` | plus untracked files |
| `git stash push -a` | plus ignored files |
| `git stash push -p` | pick hunks interactively |
| `git stash push path/` | only that path |
| `git stash branch fix/report stash@{0}` | reapply onto a new branch from the original base |

The last one is the professional escape hatch: your stash becomes a branch, and the work
stops being invisible.

---

# 18. `clean`: REMOVING UNTRACKED FILES

`reset --hard` does not touch untracked files; `clean` does, and it is the only command
here that can delete something Git never recorded.

```bash
git clean -n            # dry run: what WOULD be deleted
git clean -nd           # dry run including directories
git clean -fd           # delete untracked files and directories
git clean -fdx          # also delete ignored files (build output, .env — be sure)
```

Always run the `-n` version first. There is no reflog for untracked files.

---

# 19. RECORDING DELETIONS

Git records deletions as changes; you do not need to "tell" it that a file is gone.

```bash
rm notes.txt                 # delete on disk
git add -A                   # stage the deletion
git commit -m "chore: drop notes.txt"

git rm notes.txt             # delete and stage in one step
git rm --cached .env         # stop tracking, keep the file on disk
```

`git rm --cached` is what you want after accidentally committing a file that should be in
`.gitignore` — it untracks without deleting from your machine.

---

# 20. THE LAB YOU JUST RAN

`lesson_04.py` builds nine throwaway repositories and asserts what each undo touches:

| Lab | Assertion |
|---|---|
| `restore` | file content back, working tree clean |
| `restore --staged` | index empty, edit still on disk |
| `reset --soft` | HEAD moved, change staged, file kept |
| `reset` (mixed) | HEAD moved, nothing staged, file kept |
| `reset --hard` | HEAD moved, file reverted, tree clean |
| `revert` | three commits, content restored, original still reachable |
| reflog | `reset --hard` undone via `HEAD@{1}`, content back |
| branch delete | pointer recreated, content and tip restored |
| stash | parked clean, restored on `pop`, list empty |

Actual output:

```text
PASS   restore (working tree)
PASS   restore --staged (index)
PASS   reset --soft
PASS   reset (mixed)
PASS   reset --hard
PASS   revert
PASS   reflog recovery
PASS   deleted branch recovery
PASS   stash
------------------------------------------------------------------
All 9 undo commands behaved as documented.
```

Run it yourself:

```bash
python MONTH-02-SOFTWARE-ENGINEERING/02-PYTHON-CODE/lesson_04.py
```

The helper functions are the reusable part: `status()`, `staged()` and `modified()` read
the three areas directly, which is exactly how you should verify your own undo.

---

# 21. CASE STUDY: COMMITTED TO `main` BY MISTAKE

You committed two changes straight to `main` and they are **not** pushed.

```bash
git switch -c feature/report        # 1. keep the work on a branch
git switch main
git reset --hard origin/main        # 2. main is clean again
git switch feature/report           # 3. continue on the branch
```

If they **are** pushed:

```bash
git revert <hash>                   # 4. undo publicly, honestly
git switch -c feature/report        # 5. redo the work on a branch
git cherry-pick <hash>              #    (or just re-apply the change)
```

Never `reset --hard` a shared `main` to hide a mistake; you will punish everyone who
pulled in the meantime.

---

# 22. CASE STUDY: `reset --hard` DISASTER

The classic: an hour of work, then `git reset --hard` because "the tree looked messy".

```bash
git reflog                          # find the commit you were on
git reset --hard HEAD@{1}           # restore it
```

If the work was never committed, it was never in Git, and no command can bring it back.
That is the real lesson: **commit early, commit often** — a WIP commit you later squash
(Day 02) costs nothing and makes this entire section unnecessary.

---

# 23. CASE STUDY: A SECRET IN A COMMIT

A `.env` or API key is committed and pushed.

1. **Rotate the credential first.** Assume it is compromised; history rewriting does not
   un-leak it. Pushed objects can be cached, mirrored, and scraped within minutes.
2. Remove it going forward:
   ```bash
   git rm --cached .env
   echo ".env" >> .gitignore
   git commit -m "chore: stop tracking .env"
   ```
3. Only then consider rewriting history (`git filter-repo`, or the hosting platform's
   secret-scanning tools), and coordinate with the team before force-pushing.

Rotation is the fix. History rewriting is cosmetics.

---

# 24. CASE STUDY: FORCE-PUSH COLLISION

You force-pushed a rebased branch and a colleague's commits vanished from the remote.

```bash
# on your machine
git reflog show origin/feature/report     # where the remote pointer used to be
git push --force-with-lease origin <hash> # restore it deliberately
```

Their local commits still exist on their machine, so the fastest route is often: they push
again from a branch that still has them. Either way, `--force-with-lease` (never bare
`--force`) is what prevents this from happening by accident in the first place.

---

# 25. COMMON MISTAKES

| Mistake | Consequence | Better |
|---|---|---|
| `reset --hard` to "clean up" | Uncommitted work gone forever | `stash` or commit first |
| `reset` on a shared branch | Everyone's history diverges | `revert` |
| `clean -fdx` without `-n` | Deletes `.env`, build cache, local DB | dry run first |
| Confusing `reset --soft` with `restore --staged` | Wrong area moved | remember the diagram |
| `git checkout .` from muscle memory | Discards edits, no confirmation | `git restore` + `git diff` first |
| `stash` used as long-term storage | Invisible work, forgotten for weeks | `stash branch` or commit |
| Reverting a merge blindly | `-m` confusion, later re-merge ignored | `revert -m 1`, then document |

---

# 26. THE EMERGENCY PLAYBOOK

When something feels broken, in this order:

```bash
git status                    # 1. what state am I in?
git reflog -10                # 2. where was I a minute ago?
git log --graph --oneline -10 # 3. what does the history look like now?
git diff                      # 4. what is unsaved?
```

Then, before any destructive command:

```bash
git branch backup/before-undo    # 5. five characters of insurance
```

A backup branch costs nothing and converts every "irreversible" action into a reversible
one. Professionals do this without thinking; beginners learn it once, painfully.

---

# 27. CHEAT SHEET

```bash
# files
git restore file
git restore --staged file
git restore --source=HEAD~2 file

# commits (local only)
git reset --soft HEAD~1
git reset HEAD~1
git reset --hard HEAD~1
git reset --hard origin/main

# published mistakes
git revert <hash>
git revert -m 1 <merge-hash>
git revert --continue

# rescue
git reflog
git reset --hard HEAD@{1}
git reset --hard ORIG_HEAD
git branch recovered <hash>
git fsck --lost-found

# parking
git stash push -m "msg"
git stash push -u
git stash list
git stash pop
git stash branch fix/x stash@{0}

# untracked
git clean -n
git clean -fd
git rm --cached .env
```

---

# 28. EXERCISES

1. **Three areas.** Modify a file, stage it, commit it. Then run `git status` at each step
   and write down which area changed.
2. **Soft vs mixed.** Make two commits, undo them with `--soft`, then repeat with
   `--mixed`. Describe the difference using only the words *index* and *working tree*.
3. **Revert vs reset.** On a scratch branch, undo the same commit both ways. Compare
   `git log --oneline` and say which one you would use after a push.
4. **Reflog rescue.** `reset --hard` back three commits, then recover the newest one using
   only `git reflog` output. Write the two commands you used.
5. **Branch resurrection.** Delete a branch with unmerged commits, then recreate it by
   hash. Confirm the content is identical.
6. **Stash branch.** Stash a change, then turn it into a branch with `stash branch`.
   Explain why that is safer than leaving it parked.
7. **Playbook drill.** Run the four playbook commands in a repository with a half-finished
   merge and write down what each one told you.

---

# 29. ASSESSMENT

1. Name the three areas and which command writes to each.
2. What does `reset --soft` leave staged, and what does `--mixed` leave unstaged?
3. Why does `reset --hard` not delete untracked files, and what does?
4. When is `revert` mandatory instead of `reset`?
5. What is `-m 1` for, and what happens if you re-merge a reverted branch?
6. Where does the reflog live, how long does it keep entries, and is it shared?
7. Which two commands recover a deleted branch?
8. Why is rotating a leaked secret more urgent than rewriting history?

---

# 30. WHAT COMES NEXT

Day 05 — **Pull requests that get reviewed: description, diff size, review etiquette.**
You will open a PR that a reviewer can approve in one pass: a small diff, a description
that states the why, and a self-review before anyone else looks.

Everything today becomes the reviewer's safety net: when a PR goes wrong, the fix is a
`revert`, not a rewrite.

---

# 31. REVISION NOTES

## The Rules in Seven Lines

```text
three areas: working tree · index · HEAD
restore  = files only
reset    = branch (+ index, + files with --hard)
revert   = new commit, safe after push
reflog   = every move of HEAD, local, 90 days
stash    = parking, not storage
backup branch before anything destructive
```

## The Two Questions Before Any Undo

1. Is this commit pushed? (If yes: `revert`.)
2. Am I touching the working tree with uncommitted work in it? (If yes: commit or stash
   first.)

---

# 32. COMPLETION CHECKLIST

- [ ] I can draw the three areas from memory.
- [ ] I can explain `reset --soft` / `--mixed` / `--hard` in one sentence each.
- [ ] I can undo a pushed commit with `revert` and keep the history honest.
- [ ] I can revert a merge commit with `-m 1` and explain the trap.
- [ ] I recovered a commit with `git reflog` and `reset --hard HEAD@{1}`.
- [ ] I recreated a deleted branch from its hash.
- [ ] I know `ORIG_HEAD` undoes a rebase in one command.
- [ ] I ran `git clean -n` before ever running `git clean -f`.
- [ ] `python lesson_04.py` exits 0 on my machine.
- [ ] I have used the emergency playbook once, on purpose, in a scratch repository.

---

<div align="center">

# KNOW THE AREA. CHOOSE THE TOOL. KEEP THE PROOF.

### Day 04 — Undo Without Fear

*Git rarely destroys your work.
It usually just moves a pointer and waits for you to notice.*

</div>
