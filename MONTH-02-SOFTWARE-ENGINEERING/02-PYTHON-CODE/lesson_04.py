"""
DAY 04 — UNDO WITHOUT FEAR
Builds throwaway repositories and proves what each undo command actually touches:

    restore          working tree only
    restore --staged index only
    reset --soft     moves HEAD, keeps index and working tree
    reset --mixed    moves HEAD, resets index, keeps working tree
    reset --hard     moves HEAD, resets index and working tree
    revert           new commit that undoes an old one, history intact
    reflog           recovers commits and branches that look lost
    stash            parks and restores uncommitted work

Usage
    python lesson_04.py            run the lab and print a report
    python lesson_04.py --keep     keep the temp repositories and print the path

Exit code
    0  every undo behaved as documented
    1  a state did not match
"""

from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

USER_NAME = "Lab User"
USER_EMAIL = "lab@example.com"


# ---------------------------------------------------------------------------
# helpers
# ---------------------------------------------------------------------------
def git(repo: Path, *args: str, check: bool = True) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *args], cwd=repo, capture_output=True, text=True, check=check)


def start_lab(repo: Path) -> None:
    repo.mkdir(parents=True, exist_ok=True)
    git(repo, "init", "-b", "main")
    git(repo, "config", "user.name", USER_NAME)
    git(repo, "config", "user.email", USER_EMAIL)
    git(repo, "config", "commit.gpgsign", "false")
    git(repo, "config", "core.autocrlf", "false")


def write(repo: Path, name: str, content: str) -> None:
    (repo / name).write_text(content + "\n", encoding="utf-8")


def read(repo: Path, name: str = "notes.txt") -> str:
    return (repo / name).read_text(encoding="utf-8").strip()


def commit_all(repo: Path, message: str) -> str:
    git(repo, "add", "-A")
    git(repo, "commit", "-m", message)
    return head(repo)


def head(repo: Path) -> str:
    return git(repo, "rev-parse", "HEAD").stdout.strip()


def count(repo: Path) -> int:
    return int(git(repo, "rev-list", "--count", "HEAD").stdout.strip())


def status(repo: Path) -> str:
    return git(repo, "status", "--porcelain").stdout.strip()


def staged(repo: Path) -> list[str]:
    return [line for line in git(repo, "diff", "--cached", "--name-only").stdout.splitlines() if line]


def modified(repo: Path) -> list[str]:
    return [line for line in git(repo, "diff", "--name-only").stdout.splitlines() if line]


# ---------------------------------------------------------------------------
# labs
# ---------------------------------------------------------------------------
def lab_restore_worktree(repo: Path) -> tuple[bool, str]:
    """`restore` throws away working-tree changes and nothing else."""
    start_lab(repo)
    write(repo, "notes.txt", "buffer = 10")
    commit_all(repo, "feat: set the buffer")

    write(repo, "notes.txt", "buffer = 99")
    before = status(repo)
    git(repo, "restore", "notes.txt")

    ok = before != "" and read(repo) == "buffer = 10" and status(repo) == ""
    return ok, f"dirty before: {bool(before)} · content after: {read(repo)!r} · clean: {status(repo) == ''}"


def lab_unstage(repo: Path) -> tuple[bool, str]:
    """`restore --staged` un-stages but keeps the edit."""
    start_lab(repo)
    write(repo, "notes.txt", "buffer = 10")
    commit_all(repo, "feat: set the buffer")

    write(repo, "notes.txt", "buffer = 99")
    git(repo, "add", "notes.txt")
    was_staged = staged(repo)
    git(repo, "restore", "--staged", "notes.txt")

    ok = bool(was_staged) and staged(repo) == [] and modified(repo) == ["notes.txt"] and read(repo) == "buffer = 99"
    return ok, f"staged before: {was_staged} · staged after: {staged(repo)} · edit kept: {read(repo)!r}"


def lab_reset_soft(repo: Path) -> tuple[bool, str]:
    """`reset --soft` moves the branch and leaves the changes staged."""
    start_lab(repo)
    write(repo, "notes.txt", "buffer = 10")
    first = commit_all(repo, "feat: set the buffer")
    write(repo, "notes.txt", "buffer = 20")
    commit_all(repo, "feat: raise the buffer")

    git(repo, "reset", "--soft", "HEAD~1")

    ok = head(repo) == first and count(repo) == 1 and "notes.txt" in staged(repo) and read(repo) == "buffer = 20"
    return ok, f"HEAD back to first: {head(repo) == first} · staged: {staged(repo)} · content: {read(repo)!r}"


def lab_reset_mixed(repo: Path) -> tuple[bool, str]:
    """`reset` (mixed) moves the branch and empties the index, keeping the file."""
    start_lab(repo)
    write(repo, "notes.txt", "buffer = 10")
    first = commit_all(repo, "feat: set the buffer")
    write(repo, "notes.txt", "buffer = 20")
    commit_all(repo, "feat: raise the buffer")

    git(repo, "reset", "HEAD~1")

    ok = (
        head(repo) == first
        and count(repo) == 1
        and staged(repo) == []
        and modified(repo) == ["notes.txt"]
        and read(repo) == "buffer = 20"
    )
    return ok, f"staged: {staged(repo)} · modified: {modified(repo)} · content: {read(repo)!r}"


def lab_reset_hard(repo: Path) -> tuple[bool, str]:
    """`reset --hard` moves the branch and discards everything."""
    start_lab(repo)
    write(repo, "notes.txt", "buffer = 10")
    first = commit_all(repo, "feat: set the buffer")
    write(repo, "notes.txt", "buffer = 20")
    commit_all(repo, "feat: raise the buffer")

    git(repo, "reset", "--hard", "HEAD~1")

    ok = head(repo) == first and status(repo) == "" and read(repo) == "buffer = 10"
    return ok, f"content: {read(repo)!r} · clean: {status(repo) == ''} · commits: {count(repo)}"


def lab_revert(repo: Path) -> tuple[bool, str]:
    """`revert` adds a new commit instead of deleting history."""
    start_lab(repo)
    write(repo, "notes.txt", "buffer = 10")
    commit_all(repo, "feat: set the buffer")
    write(repo, "notes.txt", "buffer = 20")
    bad = commit_all(repo, "feat: raise the buffer to 20")

    git(repo, "revert", "--no-edit", bad)

    ok = count(repo) == 3 and read(repo) == "buffer = 10" and status(repo) == "" and head(repo) != bad
    return ok, f"commits: {count(repo)} · content: {read(repo)!r} · original kept: {bool(git(repo, 'cat-file', '-e', bad, check=False).returncode == 0)}"


def lab_reflog(repo: Path) -> tuple[bool, str]:
    """A commit lost to `reset --hard` is still reachable through the reflog."""
    start_lab(repo)
    write(repo, "notes.txt", "buffer = 10")
    commit_all(repo, "feat: set the buffer")
    write(repo, "notes.txt", "buffer = 20")
    commit_all(repo, "feat: raise the buffer")
    write(repo, "notes.txt", "buffer = 30")
    lost = commit_all(repo, "feat: raise the buffer again")

    git(repo, "reset", "--hard", "HEAD~2")
    after_reset = read(repo)
    recovered_from = git(repo, "rev-parse", "HEAD@{1}").stdout.strip()
    git(repo, "reset", "--hard", recovered_from)

    ok = after_reset == "buffer = 10" and head(repo) == lost and read(repo) == "buffer = 30"
    return ok, f"after reset: {after_reset!r} · reflog found: {recovered_from[:7]} · restored: {read(repo)!r}"


def lab_branch_recovery(repo: Path) -> tuple[bool, str]:
    """A deleted branch is a lost pointer, not lost content."""
    start_lab(repo)
    write(repo, "notes.txt", "buffer = 10")
    commit_all(repo, "feat: set the buffer")

    git(repo, "switch", "-c", "feature/lost")
    write(repo, "notes.txt", "buffer = 40")
    tip = commit_all(repo, "feat: work that looks lost")
    git(repo, "switch", "main")
    git(repo, "branch", "-D", "feature/lost")

    branch_gone = git(repo, "rev-parse", "--verify", "feature/lost", check=False).returncode != 0
    git(repo, "branch", "recovered", tip)
    git(repo, "switch", "recovered")

    ok = branch_gone and read(repo) == "buffer = 40" and head(repo) == tip
    return ok, f"branch deleted: {branch_gone} · recovered tip: {head(repo)[:7]} · content: {read(repo)!r}"


def lab_stash(repo: Path) -> tuple[bool, str]:
    """`stash` parks uncommitted work and gives it back on `pop`."""
    start_lab(repo)
    write(repo, "notes.txt", "buffer = 10")
    commit_all(repo, "feat: set the buffer")

    write(repo, "notes.txt", "buffer = 50")
    git(repo, "stash", "push", "-m", "wip buffer")
    parked = status(repo) == "" and read(repo) == "buffer = 10"

    git(repo, "stash", "pop")
    restored = read(repo) == "buffer = 50"
    empty = git(repo, "stash", "list").stdout.strip() == ""

    ok = parked and restored and empty
    return ok, f"parked clean: {parked} · restored: {restored} · stash empty: {empty}"


def main(argv: list[str]) -> int:
    keep = "--keep" in argv[1:]

    try:
        version = subprocess.run(["git", "--version"], capture_output=True, text=True, check=True).stdout.strip()
    except (FileNotFoundError, subprocess.CalledProcessError):
        print("ERROR   Git is not available on PATH")
        return 1

    print(f"Using {version}\n")

    lab_root = Path(tempfile.mkdtemp(prefix="day04-lab-"))
    labs = [
        ("restore (working tree)", lab_restore_worktree),
        ("restore --staged (index)", lab_unstage),
        ("reset --soft", lab_reset_soft),
        ("reset (mixed)", lab_reset_mixed),
        ("reset --hard", lab_reset_hard),
        ("revert", lab_revert),
        ("reflog recovery", lab_reflog),
        ("deleted branch recovery", lab_branch_recovery),
        ("stash", lab_stash),
    ]

    results: list[tuple[str, bool, str]] = []
    try:
        for index, (name, lab) in enumerate(labs, start=1):
            print(f"{index}. {name.upper()}")
            try:
                ok, detail = lab(lab_root / name.replace(" ", "-").replace("--", "").replace("(", "").replace(")", ""))
            except subprocess.CalledProcessError as error:
                ok, detail = False, f"git failed: {error.cmd} → {error.stderr.strip()[:120]}"
            results.append((name, ok, detail))
            print(f"   {detail}\n")
    finally:
        if keep:
            print(f"Lab repositories kept at {lab_root}")
        else:
            shutil.rmtree(lab_root, ignore_errors=True)

    print("-" * 66)
    for name, ok, _ in results:
        print(f"{'PASS' if ok else 'FAIL'}   {name}")
    print("-" * 66)

    failures = [name for name, ok, _ in results if not ok]
    if failures:
        print(f"{len(failures)} state(s) did not match: {', '.join(failures)}")
        return 1

    print(f"All {len(results)} undo commands behaved as documented.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
