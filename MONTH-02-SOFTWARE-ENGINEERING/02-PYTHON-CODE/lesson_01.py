"""
============================================================
MONTH 02 — SOFTWARE ENGINEERING
DAY 01 — THE GIT MENTAL MODEL

Topics:
1.  Environment check
2.  An empty repository
3.  Content-addressable storage (blobs)
4.  The index (staging area)
5.  Commits
6.  Trees
7.  Resolving paths to objects
8.  References and HEAD
9.  Identical content, one object
10. Renames keep the blob
11. Parent chains
12. Immutability of objects
13. Branches are pointers
14. Detached HEAD
15. The reflog
16. Building a commit with plumbing only
17. Object counts
18. Knowledge check

Everything runs inside a temporary repository, so your real
projects are never touched. Requires git on PATH.

Author: Abdulsamad Mohamed Hussein
============================================================
"""

import shutil
import subprocess
import tempfile
from pathlib import Path


# ==========================================================
# SECTION 1: ENVIRONMENT
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 1: ENVIRONMENT")
print("=" * 65)

if shutil.which("git") is None:
    raise SystemExit("git is not installed or not on PATH")

VERSION = subprocess.run(
    ["git", "--version"], capture_output=True, text=True, check=True
).stdout.strip()

print(VERSION)
print("Python:", __import__("sys").version.split()[0])

WORKSPACE = tempfile.TemporaryDirectory(prefix="day01_git_")
REPO = Path(WORKSPACE.name) / "demo-repo"
REPO.mkdir()

print("Temporary repository:", REPO)


def git(*arguments: str, check: bool = True) -> str:
    result = subprocess.run(
        ["git", *arguments],
        cwd=REPO,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )

    if check and result.returncode != 0:
        raise RuntimeError(
            f"git {' '.join(arguments)} failed:\n{result.stderr.strip()}"
        )

    return result.stdout.strip()


# ==========================================================
# SECTION 2: AN EMPTY REPOSITORY
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 2: AN EMPTY REPOSITORY")
print("=" * 65)

git("init", "-b", "main")

git("config", "user.name", "Abdulsamad Mohamed Hussein")
git("config", "user.email", "dev@example.com")
git("config", "core.autocrlf", "false")
git("config", "commit.gpgsign", "false")
git("config", "advice.detachedHead", "false")

print("git init -b main -> done")
print("HEAD file contains:", (REPO / ".git" / "HEAD").read_text().strip())
print("Tracked files:", git("ls-files") or "(none)")

print("""
The four places:
  working tree -> files on disk
  index        -> proposed next snapshot
  objects      -> immutable blobs, trees, commits
  refs / HEAD  -> names pointing at commits
""")


# ==========================================================
# SECTION 3: CONTENT-ADDRESSABLE STORAGE
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 3: CONTENT-ADDRESSABLE STORAGE")
print("=" * 65)

(REPO / "README.md").write_bytes(b"# Study Tracker\n\nMonth 02 project.\n")
(REPO / "src").mkdir()
(REPO / "src" / "app.py").write_bytes(b"print('study tracker')\n")

readme_path = REPO / "README.md"

# hash-object without -w only computes the hash; nothing is stored yet.
computed = git("hash-object", "README.md")
print("Computed blob hash (not stored):", computed)

stored = git("hash-object", "-w", "README.md")
print("Written blob hash (stored):    ", stored)
print("Same content means same hash:", computed == stored)

print("Object type:", git("cat-file", "-t", stored))
print("Object size:", git("cat-file", "-s", stored), "bytes")
print("--- blob content ---")
print(git("cat-file", "-p", stored))

print("""
A blob stores content only: no filename, no path, no history.
The key is derived from the content itself.
""")


# ==========================================================
# SECTION 4: THE INDEX
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 4: THE INDEX")
print("=" * 65)

print("Before staging:", git("status", "--short") or "(clean)")

git("add", "README.md", "src/app.py")

print("Index entries (git ls-files --stage):")
for line in git("ls-files", "--stage").splitlines():
    print("  ", line)

print("""
Index columns: mode | blob hash | stage | path
The index is the proposed next commit, not a copy of the disk.
""")


# ==========================================================
# SECTION 5: COMMITS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 5: COMMITS")
print("=" * 65)

git("commit", "-m", "Add README and app")

first_commit = git("rev-parse", "HEAD")
print("First commit:", first_commit)
print("Type:", git("cat-file", "-t", first_commit))
print("--- commit object ---")
print(git("cat-file", "-p", first_commit))

print("""
A commit stores: tree, parent(s), author, committer, message.
It does not store a diff. The tree is the complete snapshot.
""")


# ==========================================================
# SECTION 6: TREES
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 6: TREES")
print("=" * 65)

print("git ls-tree HEAD:")
for line in git("ls-tree", "HEAD").splitlines():
    print("  ", line)

print("\nRecursive listing:")
for line in git("ls-tree", "-r", "HEAD").splitlines():
    print("  ", line)

root_tree = git("rev-parse", "HEAD^{tree}")
print("\nRoot tree hash:", root_tree)
print("--- tree object ---")
print(git("cat-file", "-p", root_tree))

print("""
Trees map names to objects: blobs for files, trees for folders.
A tree holds no timestamps and no history.
""")


# ==========================================================
# SECTION 7: RESOLVING PATHS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 7: RESOLVING PATHS TO OBJECTS")
print("=" * 65)

readme_blob = git("rev-parse", "HEAD:README.md")
app_blob = git("rev-parse", "HEAD:src/app.py")

print("HEAD:README.md    ->", readme_blob)
print("HEAD:src/app.py   ->", app_blob)
print("Blob on disk      ->", git("hash-object", "README.md"))
print("Matches:", readme_blob == git("hash-object", "README.md"))

print("""
git rev-parse <commit>:<path> answers: which object is at this
path in this snapshot? This is how any file-history question is
resolved.
""")


# ==========================================================
# SECTION 8: REFERENCES AND HEAD
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 8: REFERENCES AND HEAD")
print("=" * 65)

print(".git/HEAD               ->", (REPO / ".git" / "HEAD").read_text().strip())
print(".git/refs/heads/main    ->",
      (REPO / ".git" / "refs" / "heads" / "main").read_text().strip())
print("git symbolic-ref HEAD   ->", git("symbolic-ref", "HEAD"))
print("git rev-parse HEAD      ->", git("rev-parse", "HEAD"))
print("git rev-parse --abbrev-ref HEAD ->", git("rev-parse", "--abbrev-ref", "HEAD"))

print("""
A branch is a file containing a hash.
HEAD either points at a branch (attached) or at a raw hash (detached).
""")


# ==========================================================
# SECTION 9: IDENTICAL CONTENT, ONE OBJECT
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 9: IDENTICAL CONTENT, ONE OBJECT")
print("=" * 65)

(REPO / "copy_a.txt").write_bytes(b"shared content\n")
(REPO / "copy_b.txt").write_bytes(b"shared content\n")

hash_a = git("hash-object", "copy_a.txt")
hash_b = git("hash-object", "copy_b.txt")

print("copy_a.txt ->", hash_a)
print("copy_b.txt ->", hash_b)
print("One object serves both files:", hash_a == hash_b)

(REPO / "copy_a.txt").unlink()
(REPO / "copy_b.txt").unlink()


# ==========================================================
# SECTION 10: RENAMES KEEP THE BLOB
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 10: RENAMES KEEP THE BLOB")
print("=" * 65)

git("mv", "src/app.py", "src/main.py")
git("commit", "-m", "Rename app.py to main.py")

old_blob = git("rev-parse", "HEAD~1:src/app.py")
new_blob = git("rev-parse", "HEAD:src/main.py")

print("Blob before rename:", old_blob)
print("Blob after rename: ", new_blob)
print("Content unchanged:", old_blob == new_blob)

second_commit = git("rev-parse", "HEAD")
print("\nSecond commit:", second_commit)
print("--- commit object ---")
print(git("cat-file", "-p", second_commit))

print("""
Git records no rename. It records the same blob under a new name,
and infers renames later by comparing content.
""")


# ==========================================================
# SECTION 11: PARENT CHAINS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 11: PARENT CHAINS")
print("=" * 65)

print("hash | parents | subject")
for line in git("log", "--format=%h | %p | %s", "--all").splitlines():
    print("  ", line)

print("\nHEAD~1 subject:", git("log", "-1", "--format=%s", "HEAD~1"))
print("HEAD subject:  ", git("log", "-1", "--format=%s", "HEAD"))

print("""
History is a graph. Each commit points at its parent(s),
which is why navigation (HEAD~1, HEAD^2) is possible.
""")


# ==========================================================
# SECTION 12: IMMUTABILITY OF OBJECTS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 12: IMMUTABILITY OF OBJECTS")
print("=" * 65)

draft = REPO / "draft.txt"

draft.write_bytes(b"version one\n")
draft_v1 = git("hash-object", "-w", "draft.txt")

draft.write_bytes(b"version two\n")
draft_v2 = git("hash-object", "-w", "draft.txt")

print("content 'version one' ->", draft_v1)
print("content 'version two' ->", draft_v2)
print("Hashes differ:", draft_v1 != draft_v2)

exists = subprocess.run(
    ["git", "cat-file", "-e", draft_v1],
    cwd=REPO,
    capture_output=True,
).returncode == 0

print("Old object still exists after editing:", exists)
print("Old object content:", git("cat-file", "-p", draft_v1).strip())

draft.unlink()

print("""
Editing never modifies an object. It produces a new object.
The old one remains until garbage collection.
That is exactly why recovery is usually possible.
""")


# ==========================================================
# SECTION 13: BRANCHES ARE POINTERS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 13: BRANCHES ARE POINTERS")
print("=" * 65)

before_objects = git("count-objects", "-v").splitlines()[0]

git("branch", "feature")

print("git branch feature created.")
print("HEAD commit      ->", git("rev-parse", "HEAD"))
print("feature branch   ->", git("rev-parse", "feature"))
print("main branch      ->", git("rev-parse", "main"))
print(".git/refs/heads/feature contains:",
      (REPO / ".git" / "refs" / "heads" / "feature").read_text().strip())
print("Commits unchanged:", before_objects)
print("Branch creation copied no files.")

print("""
A branch is a 41-byte file containing a commit hash.
Creating one is nearly free, which is why branching is cheap.
""")


# ==========================================================
# SECTION 14: DETACHED HEAD
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 14: DETACHED HEAD")
print("=" * 65)

git("switch", "--detach", first_commit)

print(".git/HEAD now contains:", (REPO / ".git" / "HEAD").read_text().strip())
print("It is a raw hash, not a ref.")

symbolic = subprocess.run(
    ["git", "symbolic-ref", "HEAD"],
    cwd=REPO,
    capture_output=True,
    text=True,
)

print("git symbolic-ref HEAD exit code:", symbolic.returncode,
      "(non-zero means detached)")

git("switch", "main")
print("Back on branch:", git("rev-parse", "--abbrev-ref", "HEAD"))

print("""
Detached HEAD is fine for inspection.
A commit made there belongs to no branch and is easy to lose
until you attach a branch to it.
""")


# ==========================================================
# SECTION 15: THE REFLOG
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 15: THE REFLOG")
print("=" * 65)

print("Recent reflog entries:")
for line in git("reflog", "--format=%h %gs", "-n", "6").splitlines():
    print("  ", line)

print("""
The reflog is local-only history of pointer movements.
It is the first thing to check before believing work is lost.
""")


# ==========================================================
# SECTION 16: BUILDING A COMMIT WITH PLUMBING
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 16: BUILDING A COMMIT WITH PLUMBING ONLY")
print("=" * 65)

note = REPO / "note.txt"
note.write_bytes(b"Built with plumbing\n")

blob = git("hash-object", "-w", "note.txt")
print("1. hash-object -w note.txt      ->", blob)

git("update-index", "--add", "--cacheinfo", f"100644,{blob},note.txt")
print("2. update-index --cacheinfo     -> staged")

tree = git("write-tree")
print("3. write-tree                   ->", tree)

parent = git("rev-parse", "HEAD")
commit = git("commit-tree", tree, "-p", parent, "-m", "Add note via plumbing")
print("4. commit-tree -p", parent[:7], " ->", commit)

git("update-ref", "refs/heads/main", commit)
print("5. update-ref refs/heads/main   -> main moved")

print("\nAfter plumbing:")
print("git status --short ->", git("status", "--short") or "(clean)")
print("git log --oneline --graph --all:")
for line in git("log", "--oneline", "--graph", "--all").splitlines():
    print("  ", line)

print("""
One commit equals five plumbing steps.
`git commit` is a wrapper over exactly these operations.
""")


# ==========================================================
# SECTION 17: OBJECT COUNTS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 17: OBJECT COUNTS")
print("=" * 65)

for line in git("count-objects", "-v").splitlines():
    print("  ", line)

object_dirs = sorted(
    path.name for path in (REPO / ".git" / "objects").iterdir() if path.is_dir()
)
print("Object directories (first two hex characters):", object_dirs)

print("""
Loose objects are sharded by the first two characters of their hash.
git gc packs them, and can prune unreachable objects.
""")


# ==========================================================
# SECTION 18: KNOWLEDGE CHECK
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 18: KNOWLEDGE CHECK")
print("=" * 65)

questions = [
    ("What does a blob store?",
     "File content only: no name, path or history."),
    ("What does a tree store?",
     "A directory listing mapping names to blobs and trees."),
    ("What does a commit store?",
     "A tree hash, parent hashes, author, committer and message."),
    ("What is the index?",
     "The proposed next snapshot: mode, blob hash, stage and path."),
    ("Where do branches live physically?",
     "As files under .git/refs/heads, or inside .git/packed-refs."),
    ("Why is identical content stored once?",
     "The key is the hash of the content, so duplicates collide."),
    ("Why are objects immutable?",
     "Any change produces a different hash and therefore a new object."),
    ("What does a merge commit have that others do not?",
     "Two or more parent commits."),
    ("What does reflog record?",
     "Local pointer movements for HEAD and branches."),
    ("Why is a detached HEAD risky?",
     "New commits belong to no branch and are easy to lose."),
    ("Which command can permanently remove unreachable commits?",
     "git gc --prune=now."),
    ("Why are empty directories not tracked?",
     "Git tracks content; an empty directory has none."),
]

for number, (question, answer) in enumerate(questions, 1):
    print(f"\n{number}. {question}")
    print("Answer:", answer)


# ==========================================================
# SECTION 19: FINAL SUMMARY
# ==========================================================

print("\n" + "=" * 65)

print("DAY 01 — THE GIT MENTAL MODEL COMPLETED")

print("=" * 65)

print("""
The model:

  blob    = content
  tree    = directory listing
  commit  = snapshot + metadata + parents
  ref     = name for a commit
  HEAD    = which ref is current

The flow:

  working tree --add--> index --commit--> object database
                                       refs point at commits

What to remember:

1.  Git is content-addressable and verifiable.
2.  Commits store snapshots, not diffs.
3.  Branches are pointers, which is why they are cheap.
4.  History rewriting creates new objects; old ones remain.
5.  Reflog is the first recovery tool to try.

NEXT:
DAY 02 — COMMIT HYGIENE: ATOMIC COMMITS
AND CONVENTIONAL MESSAGES.
""")

print("=" * 65)

WORKSPACE.cleanup()
print("Temporary repository removed.")
