<div align="center">

<img src="https://img.shields.io/badge/MONTH_02-SOFTWARE_ENGINEERING-2563EB?style=for-the-badge" />

# DAY 01 — THE GIT MENTAL MODEL

### BLOBS · TREES · COMMITS · REFS · HEAD · INDEX

<img src="https://img.shields.io/badge/GIT-2.45-F05032?style=for-the-badge&logo=git&logoColor=white" />
<img src="https://img.shields.io/badge/WEEK-01_VERSION_CONTROL-8B5CF6?style=for-the-badge" />
<img src="https://img.shields.io/badge/MONTH-02-DAY_01-16A34A?style=for-the-badge" />

<br>

**SNAPSHOT · HASH · POINT · STAGE · COMMIT**

*Stop memorising Git commands.
Start understanding what Git stores.*

</div>

---

# TABLE OF CONTENTS

1. Learning Objectives
2. Why the Mental Model Matters
3. Git Is a Content-Addressable Store
4. The Four Places
5. Blob Objects
6. Tree Objects
7. Commit Objects
8. Hashing and Immutability
9. The Object Database
10. The Index
11. References
12. HEAD
13. The Three-State Model
14. Walking Through One Commit
15. Plumbing Versus Porcelain
16. Reading Objects
17. Trees in Detail
18. Parent Chains
19. Branches Are Just Pointers
20. Merges and Multiple Parents
21. Why History Is Immutable
22. The Reflog
23. Detached HEAD
24. Packfiles and Garbage Collection
25. Counting Objects
26. Building a Commit by Hand
27. Common Misconceptions
28. Cheat Sheet
29. Exercises
30. Assessment
31. Revision Notes
32. Completion Checklist

---

# 01. LEARNING OBJECTIVES

Welcome to Month 02.

Month 01 ended with a working service.
This month starts with the tool that makes every later change safe.

Today is not about memorising commands.
It is about knowing what is inside `.git`.

## Outcomes

By the end of this lesson, we should be able to:

- Explain content-addressable storage.
- Name the three object types and what each stores.
- Describe the working tree, index, HEAD and object database.
- Read any object with `cat-file`.
- Explain references and `HEAD`.
- Show that a branch is only a pointer.
- Explain why hashes change when content changes.
- Use `reflog` as a recovery tool.
- Recognise a detached HEAD.
- Build a commit using plumbing commands only.

## Engineering Objective

The objective is not "know Git".

The objective is: **never lose work, and never be confused by history again.**

Every Git question becomes answerable once you know which object
is being moved.

---

# 02. WHY THE MENTAL MODEL MATTERS

## Command Knowledge

You memorise `git reset --hard`.

One day you run it on the wrong branch and lose an afternoon.

## Model Knowledge

You know `reset --hard` moves a branch pointer **and** overwrites the
working tree, while the old commits still exist in the object database.

You check `reflog` and recover.

## What Changes

| Without the model | With the model |
|---|---|
| Panic on conflicts | Predictable resolution |
| Fear of rebase | Informed choice of merge vs rebase |
| "Git lost my work" | "I moved a pointer; the objects remain" |
| Copying Stack Overflow commands | Deriving the right command |

Git is small. It only looks large because commands hide three objects.

---

# 03. GIT IS A CONTENT-ADDRESSABLE STORE

Git stores content under a key derived from the content itself.

```text
key = SHA-1("blob <length>\0" + content)
```

## Consequences

| Property | Meaning |
|---|---|
| Deterministic | Same content, same key, always |
| Verifiable | Re-hashing detects corruption |
| Deduplicated | Identical files stored once |
| Immutable | Changing content changes the key |

## Example

```text
content: "hello\n"
key:     ce013625030ba8dba906f756967f9e9ca394464a
```

That hash is stable across machines, operating systems and years.

## Why This Design

If the key is the content, nothing can change silently.

Integrity is not a feature added later. It is the storage model.

---

# 04. THE FOUR PLACES

Every Git operation moves data between four places.

```text
working tree      files you edit on disk
      |
      |  git add
      v
index (staging)   the proposed next snapshot
      |
      |  git commit
      v
object database   immutable blobs, trees, commits
      ^
      |  points at
HEAD / refs       names for commits
```

## What Each Holds

| Place | Location | Mutable |
|---|---|---|
| Working tree | Your folder | Yes |
| Index | `.git/index` | Yes |
| Object database | `.git/objects` | Append-only |
| Refs | `.git/refs`, `.git/HEAD` | Pointers move |

## The Key Insight

`git add` never creates a commit.
`git commit` never changes the working tree.

Each command moves exactly one boundary.

---

# 05. BLOB OBJECTS

A blob stores **file content**. Nothing else.

```text
git cat-file -p ce013625030ba8dba906f756967f9e9ca394464a
hello
```

## A Blob Does Not Know

- Its filename.
- Its directory.
- Its permissions.
- Its history.

Two files with identical content share one blob.

```text
notes/todo.txt   "buy milk"
backup/todo.txt  "buy milk"
      -> the same blob hash
```

## Why

Content is separate from naming.

Renaming a file does not create new content.

That is why Git handles renames by inference, not by recording them.

---

# 06. TREE OBJECTS

A tree is a **directory listing**.

```text
git cat-file -p 4b825dc...
100644 blob ce013625...   README.md
100644 blob 8ab686e2...   app.py
040000 tree 6b2c9f1a...   tests
```

## Fields

| Field | Meaning |
|---|---|
| `100644` | Regular file |
| `100755` | Executable file |
| `040000` | Subdirectory (a tree) |
| `120000` | Symbolic link |
| hash | The object being referenced |
| name | Entry name within this directory |

## Structure

A tree points at blobs and at other trees.

The root tree is the complete snapshot of one directory level.

## Key Property

A tree contains **no timestamps and no history**.

It is a pure snapshot.

---

# 07. COMMIT OBJECTS

A commit is a **snapshot plus metadata**.

```text
git cat-file -p HEAD

tree 4b825dc642cb6eb9a060e54bf8d69288fbee4904
parent 9c1e7f0a2b3d4c5e6f708192a3b4c5d6e7f80912
author Abdulsamad <dev@example.com> 1766000000 +0300
committer Abdulsamad <dev@example.com> 1766000000 +0300

Add study session endpoint
```

## Contents

| Field | Meaning |
|---|---|
| `tree` | Root snapshot |
| `parent` | Previous commit (zero, one or many) |
| `author` | Who wrote the change, and when |
| `committer` | Who applied it, and when |
| message | Why the change exists |

## Important

A commit does **not** store a diff.

It stores a complete tree. Diffs are computed later, on demand.

That is why Git is fast at checkout and cheap at branching.

---

# 08. HASHING AND IMMUTABILITY

Every object is named by the hash of its own content.

```text
change one byte  ->  different hash  ->  different object
```

## What This Guarantees

- You cannot edit an object in place.
- You can verify any object by re-hashing it.
- Two identical files cost storage once.
- History cannot silently change.

## Consequence for History Rewriting

`rebase`, `amend` and `reset` do not edit old commits.

They create **new** objects with new hashes.

The old ones stay until garbage collection.

## Practical Meaning

That is exactly why `reflog` can rescue you.

---

# 09. THE OBJECT DATABASE

Objects live in `.git/objects`.

```text
.git/objects/
├── ce/
│   └── 013625030ba8dba906f756967f9e9ca394464a
├── 8a/
│   └── b686e2d1b4a7...
├── info/
└── pack/
```

## Layout Rule

The first two characters of the hash form the directory.

The remaining 38 characters form the filename.

## Why

A flat directory with millions of files is slow.

Two-level sharding keeps directory sizes manageable.

## Object Types Stored

`blob`, `tree`, `commit`, and `tag` (annotated tags).

---

# 10. THE INDEX

The index is the **proposed next commit**.

```text
git ls-files --stage

100644 ce013625030ba8dba906f756967f9e9ca394464a 0   README.md
100644 8ab686e2d1b4a7c3e5f60718293a4b5c6d7e8f90 0   app.py
```

## What It Records

| Column | Meaning |
|---|---|
| mode | File type and permissions |
| blob hash | Content that will be committed |
| stage | Merge conflict stage (0 is normal) |
| path | Location |

## Why It Exists

It lets you commit **part** of your work.

```text
working tree   has 3 changed files
index          has 1 staged file
commit         captures only that 1
```

## Practical Meaning

`git add` writes a blob and updates a path in the index.

Nothing more.

---

# 11. REFERENCES

A reference is a name for a commit.

```text
.git/refs/heads/main        -> 9c1e7f0a2b3d...
.git/refs/tags/v1.0.0       -> 4d2c1b0a9f8e...
```

## Types

| Ref | Meaning |
|---|---|
| `refs/heads/*` | Branches (move with commits) |
| `refs/tags/*` | Tags (usually fixed) |
| `refs/remotes/*` | Remote-tracking branches |
| `HEAD` | Which ref you are on |

## Packed Refs

```text
.git/packed-refs
```

Loosely stored refs get packed for efficiency.

Reading them through `git` commands is always safer than parsing files.

## Rule

A branch is a **file containing a hash**.

That is the whole implementation.

---

# 12. HEAD

`HEAD` answers: **where am I?**

```text
cat .git/HEAD
ref: refs/heads/main
```

## Two Forms

| Form | Content | Meaning |
|---|---|---|
| Attached | `ref: refs/heads/main` | On a branch |
| Detached | a raw commit hash | Not on a branch |

## Commands

```bash
git symbolic-ref HEAD          # refs/heads/main
git rev-parse HEAD             # commit hash
git rev-parse --abbrev-ref HEAD  # main
```

## Why It Matters

`commit` moves whatever `HEAD` points at.

If `HEAD` is detached, a new commit belongs to no branch,
and is easy to lose.

---

# 13. THE THREE-STATE MODEL

Every file is in one of three states.

| State | Meaning |
|---|---|
| Untracked | Not in the index |
| Modified | In the index, but changed on disk |
| Staged | Content in the index differs from `HEAD` |
| Committed | Index matches `HEAD` |

## How Commands Change State

```text
edit          -> modified
git add       -> staged
git commit    -> committed
git restore   -> discard working tree change
```

## Reading State

```bash
git status --short
```

| Code | Meaning |
|---|---|
| `??` | Untracked |
| ` M` | Modified, unstaged |
| `M ` | Staged |
| `MM` | Staged and modified again |
| `A ` | Newly added |

`git status` is a comparison of three snapshots.

---

# 14. WALKING THROUGH ONE COMMIT

```bash
git init -b main
echo "hello" > README.md

git status --short          # ?? README.md
git add README.md
git commit -m "Add README"
```

## What Actually Happened

1. `hash-object` wrote a blob for `hello`.
2. `add` put that blob hash into the index under `README.md`.
3. `commit` built a tree from the index.
4. `commit` wrote a commit object pointing at that tree.
5. `HEAD`'s branch ref was updated to the new commit.

## Proof

```bash
git rev-parse HEAD
git cat-file -p HEAD
git cat-file -p HEAD^{tree}
```

Five steps, four object types, one pointer move.

---

# 15. PLUMBING VERSUS PORCELAIN

Git commands come in two layers.

| Layer | Examples | Audience |
|---|---|---|
| Porcelain | `status`, `commit`, `log`, `branch` | Humans |
| Plumbing | `hash-object`, `cat-file`, `ls-tree`, `write-tree`, `commit-tree`, `update-ref` | Scripts and learners |

## Why Learn Plumbing

Porcelain hides the model.

Plumbing **is** the model.

Once you can build a commit by hand, no command is mysterious.

## Warning

Plumbing does not protect you.

It does exactly what you ask, including mistakes.

---

# 16. READING OBJECTS

## Type

```bash
git cat-file -t <hash>
# blob | tree | commit | tag
```

## Size

```bash
git cat-file -s <hash>
```

## Pretty Print

```bash
git cat-file -p <hash>
```

## Existence

```bash
git cat-file -e <hash> && echo exists
```

## Resolving Names

```bash
git rev-parse HEAD
git rev-parse HEAD~1
git rev-parse HEAD:README.md
git rev-parse main:tests
```

## Why This Matters

Any bug report about "the file looks wrong" is answerable:

compare the blob in `HEAD`, the blob in the index, and the file on disk.

---

# 17. TREES IN DETAIL

```bash
git ls-tree HEAD
git ls-tree -r HEAD           # recursive
git cat-file -p HEAD^{tree}
```

## A Snapshot, Not a Diff

```text
HEAD^{tree}
├── blob   README.md
├── blob   app.py
└── tree   tests/
    ├── blob  test_api.py
    └── blob  test_service.py
```

## What Is Not Stored

- Empty directories.
- Modification times.
- Original filenames after a rename.

## Why Empty Directories Vanish

Git tracks content. A directory with no files has no content.

That is why projects use `.gitkeep`.

---

# 18. PARENT CHAINS

Each commit points to its parent.

```text
A <-- B <-- C <-- D   (main)
```

## Navigation

| Expression | Meaning |
|---|---|
| `HEAD` | Current commit |
| `HEAD~1` | First parent |
| `HEAD~3` | Three commits back |
| `HEAD^2` | Second parent (merge commits) |
| `HEAD@{2}` | Where HEAD was two moves ago |

## Why Chains Matter

History is a graph, not a list.

Chains explain `log`, `rebase`, `cherry-pick` and `revert`.

---

# 19. BRANCHES ARE JUST POINTERS

```bash
git branch feature
```

```text
.git/refs/heads/feature  -> 9c1e7f0a...
```

## No Copying

Branching does not copy files.

It writes a 41-byte file.

## Moving

`git commit` moves the current branch forward.

```bash
git switch feature
git commit -m "Work"
```

## Deleting

```bash
git branch -d feature
```

This deletes a name, not the commits.

Commits remain reachable through other refs or `reflog`.

---

# 20. MERGES AND MULTIPLE PARENTS

A merge commit has two parents.

```text
        A --- B --- D   (main)
               \     /
                C ---       (feature)
```

```text
git cat-file -p D

tree ...
parent B
parent C
```

## Meaning

`D` contains the combined snapshot.

It does not "contain" the changes as text. It contains a tree.

## Fast-Forward

If `main` has not moved, no merge commit is needed.

`main` simply points at `C`.

```text
A --- B --- C   (main, feature)
```

That difference — merge commit or pointer move — is the whole
merge-versus-rebase discussion, in one sentence.

---

# 21. WHY HISTORY IS IMMUTABLE

A commit's hash covers:

- Its tree.
- Its parents.
- Author, committer, timestamps.
- Message.

Change any of those, and the hash changes.

## Consequence

```text
amend a commit  ->  new commit object
rebase          ->  new commit objects
reset           ->  pointer moves; old objects remain
```

## Practical Rule

Rewriting history is safe on unpublished branches,
and disruptive on shared ones.

Not because of policy.

Because the hashes change, and everyone else's copy disagrees.

---

# 22. THE REFLOG

Git records where `HEAD` and branches have been.

```bash
git reflog
git reflog show main
```

```text
9c1e7f0 HEAD@{0}: commit: Add README
4d2c1b0 HEAD@{1}: reset: moving to HEAD~1
```

## What It Enables

```bash
git reset --hard HEAD@{1}
```

Recovered.

## Scope

| Property | Detail |
|---|---|
| Local only | Never pushed |
| Expires | Default 90 days |
| Not a backup | Lost objects can still be collected |

## Rule

Before declaring work lost, read `reflog`.

The objects are almost always still there.

---

# 23. DETACHED HEAD

```bash
git switch --detach 9c1e7f0
```

```text
.git/HEAD  ->  9c1e7f0...   (raw hash)
```

## What Happens Next

A new commit has no branch pointing at it.

Leaving the commit loses the bookmark, not the object.

## When It Is Normal

- Inspecting old code.
- Building a specific release.
- Bisecting.

## When It Is a Mistake

You thought you were on a branch and committed.

## Recovery

```bash
git switch -c rescue
```

Create a branch at the current commit before switching away.

---

# 24. PACKFILES AND GARBAGE COLLECTION

## Loose Objects

One file per object, zlib-compressed.

## Packfiles

```text
.git/objects/pack/*.pack
.git/objects/pack/*.idx
```

Git groups objects and stores deltas between similar content.

## Garbage Collection

```bash
git gc
```

- Packs loose objects.
- Removes unreachable objects after expiry.

## Practical Meaning

A surprising `git gc --prune=now` can destroy unreachable commits.

That is the one command that defeats `reflog`.

---

# 25. COUNTING OBJECTS

```bash
git count-objects -v
```

```text
count: 12
size: 48
in-pack: 0
```

## Reading It

| Field | Meaning |
|---|---|
| `count` | Loose objects |
| `size` | Disk size in KiB |
| `in-pack` | Packed objects |

## Diagnostic Value

- A repo with a huge object count and tiny content
  suggests committed binaries or secrets.
- History rewrites inflate loose object counts until `gc`.

---

# 26. BUILDING A COMMIT BY HAND

No porcelain. Only plumbing.

```bash
git init -b main

echo "hello" > note.txt

# 1. write the blob
git hash-object -w note.txt
# 2f5c1b0e...

# 2. stage it in the index
git update-index --add --cacheinfo 100644,2f5c1b0e...,note.txt

# 3. build a tree from the index
git write-tree
# 8ab686e2...

# 4. create a commit object
git commit-tree 8ab686e2... -m "Add note"

# 5. move the branch
git update-ref refs/heads/main <commit-hash>
```

## Now

```bash
git status          # clean
git log --oneline   # shows the commit
```

## What This Proves

`git commit` is a convenience wrapper over five plumbing steps.

Nothing magic. Nothing hidden.

---

# 27. COMMON MISCONCEPTIONS

| Misconception | Reality |
|---|---|
| "Git stores diffs" | It stores complete trees; diffs are computed |
| "A branch is a copy" | It is a file with a hash |
| "`reset --hard` deletes commits" | It moves a pointer and overwrites files |
| "Deleted branch means lost work" | `reflog` usually still has it |
| "Commit is the working tree" | It is the index, snapshotted |
| "Rename is recorded" | Renames are inferred from content |
| "Empty folders are tracked" | They are not; use `.gitkeep` |
| "Pushing backs up everything" | Unreachable objects are never pushed |

Each correction removes a class of future mistakes.

---

# 28. CHEAT SHEET

```text
git cat-file -t <hash>        object type
git cat-file -p <hash>        pretty content
git cat-file -s <hash>        size in bytes
git rev-parse HEAD            resolve to hash
git rev-parse HEAD:path       blob for a path
git ls-tree -r HEAD           snapshot listing
git ls-files --stage          index contents
git symbolic-ref HEAD         current branch ref
git reflog                    pointer history
git count-objects -v          object statistics
git hash-object -w <file>     write a blob
git write-tree                tree from index
git commit-tree <tree> -p <c> commit object
git update-ref <ref> <hash>   move a ref
```

---

# 29. EXERCISES

## Exercise 1

Create a repo and print the hash of a file **before** staging it.

## Exercise 2

Stage the file and show the index entry with `ls-files --stage`.

## Exercise 3

Commit and print the commit, its tree, and the blob inside the tree.

## Exercise 4

Create two files with identical content and show they share one blob hash.

## Exercise 5

Rename a file and confirm the blob hash is unchanged.

## Exercise 6

Make a second commit and print both parents with `git log --format`.

## Exercise 7

Read `.git/HEAD` and `.git/refs/heads/main` directly.

## Exercise 8

Detach `HEAD`, make a commit, and rescue it with a new branch.

## Exercise 9

Use `reflog` to return to a commit after a `reset --hard`.

## Exercise 10

Build one commit using plumbing commands only.

---

# 30. ASSESSMENT

Answer from memory.

1. What does a blob store?
2. What does a tree store?
3. What does a commit store?
4. What is the index?
5. What does `HEAD` point at when attached?
6. Where are branches stored physically?
7. Why does identical content produce one object?
8. Why are commit hashes immutable?
9. What does a merge commit have that a normal commit does not?
10. What does `reflog` record, and where is it kept?
11. Why is a detached HEAD dangerous?
12. Which command can destroy unreachable commits permanently?
13. Why does Git not track empty directories?
14. What does `git rev-parse HEAD:README.md` return?

## Scoring

1 point each. 12 or more means the model is solid.

---

# 31. REVISION NOTES

## The Model in Five Lines

```text
blob    = content
tree    = directory listing
commit  = snapshot + metadata + parents
ref     = name for a commit
HEAD    = which ref is current
```

## The Flow

```text
working tree --add--> index --commit--> objects
                             refs point at commits
```

## The Guarantees

- Content-addressed and verifiable.
- History immutable by construction.
- Branches are cheap pointers.
- Recovery is possible through `reflog`.

## The Habit

When confused, ask: **which object moved?**

---

# 32. COMPLETION CHECKLIST

- [ ] I can explain content-addressable storage.
- [ ] I can name what blob, tree and commit each store.
- [ ] I can read any object with `cat-file`.
- [ ] I can show the index with `ls-files --stage`.
- [ ] I can explain refs and where they live.
- [ ] I can distinguish attached from detached `HEAD`.
- [ ] I can prove a branch is only a pointer.
- [ ] I can prove history rewriting creates new objects.
- [ ] I can recover a commit with `reflog`.
- [ ] I can build a commit with plumbing only.

---

<div align="center">

# SNAPSHOT. HASH. POINT. STAGE. COMMIT.

### Day 01 — The Git Mental Model

*Git is not a pile of commands.
It is three objects and a pointer.*

</div>
