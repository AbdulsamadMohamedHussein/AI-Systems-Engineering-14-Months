"""
DAY 03 — BRANCHING: MERGE VERSUS REBASE
Builds a throwaway repository and proves the four shapes of history:

    1. fast-forward merge   (pointer slides, no merge commit)
    2. three-way merge      (merge commit with two parents)
    3. rebase               (commits replayed, history linear)
    4. conflict             (same line, resolved by hand, then committed)

Everything happens inside a temporary directory; your own repositories are
never touched.

Usage
    python lesson_03.py            run the lab and print the graphs
    python lesson_03.py --keep     keep the temp repository and print its path

Exit code
    0  every history matched the expected shape
    1  a history did not match
"""

from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

USER_NAME = "Lab User"
USER_EMAIL = "lab@example.com"


def git(repo: Path, *args: str, check: bool = True) -> subprocess.CompletedProcess:
    """Run a Git command inside the lab repository."""
    return subprocess.run(
        ["git", *args],
        cwd=repo,
        capture_output=True,
        text=True,
        check=check,
    )


def blob(repo: Path, message: str, name: str = "notes.txt", content: str | None = None) -> str:
    """Write one file and commit it, returning the new commit hash."""
    (repo / name).write_text((content or message) + "\n", encoding="utf-8")
    git(repo, "add", name)
    git(repo, "commit", "-m", message)
    return git(repo, "rev-parse", "HEAD").stdout.strip()


def parents(repo: Path, ref: str = "HEAD") -> list[str]:
    """Return the parent hashes of a commit."""
    line = git(repo, "rev-list", "--parents", "-n", "1", ref).stdout.strip()
    return line.split()[1:]


def count(repo: Path, ref: str = "HEAD") -> int:
    return int(git(repo, "rev-list", "--count", ref).stdout.strip())


def graph(repo: Path) -> str:
    return git(repo, "log", "--graph", "--oneline", "--decorate", "--all").stdout.rstrip()


def start_lab(root: Path) -> None:
    root.mkdir(parents=True, exist_ok=True)
    git(root, "init", "-b", "main")
    git(root, "config", "user.name", USER_NAME)
    git(root, "config", "user.email", USER_EMAIL)
    git(root, "config", "commit.gpgsign", "false")


def lab_fast_forward(root: Path) -> tuple[bool, str]:
    start_lab(root)
    blob(root, "feat: start the tracker")

    git(root, "switch", "-c", "feature/format")
    second = blob(root, "feat: add json formatting")
    git(root, "switch", "main")

    git(root, "merge", "--ff-only", "feature/format")
    head = git(root, "rev-parse", "HEAD").stdout.strip()

    # The pointer moved to the feature tip: one parent, two commits, no merge commit.
    ok = head == second and len(parents(root)) == 1 and count(root) == 2
    return ok, graph(root)


def lab_three_way(root: Path) -> tuple[bool, str]:
    start_lab(root)
    blob(root, "feat: start the tracker", name="tracker.py", content="print('tracker')")

    # Each side touches a different file, so the merge is clean and automatic.
    git(root, "switch", "-c", "feature/report")
    blob(root, "feat: add the report command", name="report.py", content="print('report')")

    git(root, "switch", "main")
    blob(root, "fix: keep the last session", name="service.py", content="LAST = None")

    git(root, "merge", "--no-ff", "feature/report", "-m", "merge: feature/report into main")
    head_parents = parents(root)

    ok = len(head_parents) == 2 and count(root) == 4
    return ok, graph(root)


def lab_rebase(root: Path) -> tuple[bool, str]:
    start_lab(root)
    base = blob(root, "feat: start the tracker", name="tracker.py", content="print('tracker')")

    git(root, "switch", "-c", "feature/report")
    feature_commit = blob(root, "feat: add the report command", name="report.py", content="print('report')")

    git(root, "switch", "main")
    blob(root, "fix: keep the last session", name="service.py", content="LAST = None")

    git(root, "switch", "feature/report")
    git(root, "rebase", "main")
    head = git(root, "rev-parse", "HEAD").stdout.strip()

    linear = len(parents(root)) == 1
    rewritten = head != feature_commit
    rebased_onto_main = git(root, "merge-base", "--is-ancestor", base, head, check=False).returncode == 0
    no_merge_commit = count(root) == 3

    ok = linear and rewritten and rebased_onto_main and no_merge_commit
    return ok, graph(root)


def lab_conflict(root: Path) -> tuple[bool, str]:
    start_lab(root)
    (root / "notes.txt").write_text("buffer = 10\n", encoding="utf-8")
    git(root, "add", "notes.txt")
    git(root, "commit", "-m", "feat: set the default buffer")

    git(root, "switch", "-c", "feature/buffer-15")
    (root / "notes.txt").write_text("buffer = 15\n", encoding="utf-8")
    git(root, "commit", "-am", "feat: raise the buffer to 15")

    git(root, "switch", "main")
    (root / "notes.txt").write_text("buffer = 20\n", encoding="utf-8")
    git(root, "commit", "-am", "feat: raise the buffer to 20")

    conflict = git(root, "merge", "feature/buffer-15", check=False)
    conflicted = conflict.returncode != 0 and "<<<<<<<" in (root / "notes.txt").read_text(encoding="utf-8")

    # The human decision: keep the higher buffer and say why in the message.
    (root / "notes.txt").write_text("buffer = 20\n", encoding="utf-8")
    git(root, "add", "notes.txt")
    git(root, "commit", "--no-edit")

    resolved = len(parents(root)) == 2 and "buffer = 20" in (root / "notes.txt").read_text(encoding="utf-8")
    ok = conflicted and resolved
    return ok, graph(root)


def main(argv: list[str]) -> int:
    keep = "--keep" in argv[1:]

    try:
        version = subprocess.run(["git", "--version"], capture_output=True, text=True, check=True).stdout.strip()
    except (FileNotFoundError, subprocess.CalledProcessError):
        print("ERROR   Git is not available on PATH")
        return 1

    print(f"Using {version}\n")

    root = Path(tempfile.mkdtemp(prefix="day03-lab-"))
    results: list[tuple[str, bool]] = []

    try:
        print("1. FAST-FORWARD MERGE")
        print("   main never moved, so the pointer slides onto the feature tip.\n")
        ok, text = lab_fast_forward(root / "fast-forward")
        results.append(("fast-forward", ok))
        print(text + "\n")

        print("2. THREE-WAY MERGE")
        print("   both sides moved, so Git builds a merge commit with two parents.\n")
        ok, text = lab_three_way(root / "three-way")
        results.append(("three-way merge", ok))
        print(text + "\n")

        print("3. REBASE")
        print("   the feature commits are replayed on top of main: same work, new hashes, no merge commit.\n")
        ok, text = lab_rebase(root / "rebase")
        results.append(("rebase", ok))
        print(text + "\n")

        print("4. CONFLICT AND RESOLUTION")
        print("   the same line changed on both sides; Git stops, you decide, then commit.\n")
        ok, text = lab_conflict(root / "conflict")
        results.append(("conflict", ok))
        print(text + "\n")
    finally:
        if keep:
            print(f"Lab repository kept at {root}")
        else:
            shutil.rmtree(root, ignore_errors=True)

    failures = [name for name, ok in results if not ok]
    print("-" * 60)
    for name, ok in results:
        print(f"{'PASS' if ok else 'FAIL'}   {name}")
    print("-" * 60)

    if failures:
        print(f"{len(failures)} history shape(s) did not match: {', '.join(failures)}")
        return 1

    print("All four histories matched their expected shape.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
