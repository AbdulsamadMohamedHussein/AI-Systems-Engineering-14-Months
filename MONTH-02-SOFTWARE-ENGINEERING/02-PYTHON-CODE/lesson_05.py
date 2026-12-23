"""
DAY 05 — PULL REQUESTS THAT GET REVIEWED
A pre-flight check for the branch you are about to open a pull request from.

It answers the questions a reviewer would otherwise have to answer for you:

    1. how big is the diff, really
    2. is every commit message presentable
    3. did source changes come with tests
    4. did a secret or a debug print slip in
    5. does the description cover what / why / how tested

Usage
    python lesson_05.py                                  run the built-in demo
    python lesson_05.py --repo . --base main             check the current branch
    python lesson_05.py --repo . --base main --describe  also print a description draft

Exit code
    0  no blocking finding (warnings may still be present)
    1  at least one blocking finding
"""

from __future__ import annotations

import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

MAX_LINES = 400
HARD_LINES = 800
MAX_FILES = 20
MAX_COMMITS = 10

SECRET_PATTERNS = [
    (re.compile(r"(api[_-]?key|secret|password|token)\s*[:=]\s*['\"][^'\"]{8,}", re.I), "credential-looking assignment"),
    (re.compile(r"-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----"), "private key block"),
    (re.compile(r"\bsk-[A-Za-z0-9]{16,}"), "API key literal"),
]

DEBUG_PATTERNS = [
    (re.compile(r"^\+\s*(print|fmt\.Print|console\.log)\("), "debug print"),
    (re.compile(r"^\+\s*(breakpoint\(\)|pdb\.set_trace\(\)|debugger;?)"), "debugger statement"),
    (re.compile(r"^\+\s*#?\s*(TODO|FIXME)\b"), "unfinished marker"),
]

SUBJECT = re.compile(r"^(feat|fix|docs|style|refactor|perf|test|build|ci|chore|revert)(\([a-z0-9._/-]+\))?!?: .+")


def git(repo: Path, *args: str) -> str:
    return subprocess.run(["git", *args], cwd=repo, capture_output=True, text=True, check=True).stdout


def analyse(repo: Path, base: str) -> dict:
    """Collect the facts a reviewer would ask for."""
    numstat = git(repo, "diff", "--numstat", f"{base}...HEAD").strip().splitlines()
    added = sum(int(part.split("\t")[0]) for part in numstat if part.split("\t")[0].isdigit())
    removed = sum(int(part.split("\t")[1]) for part in numstat if part.split("\t")[1].isdigit())
    files = [line.split("\t")[2] for line in numstat]

    subjects = [line for line in git(repo, "log", "--format=%s", f"{base}..HEAD").strip().splitlines() if line]
    diff = git(repo, "diff", f"{base}...HEAD")
    added_lines = [line for line in diff.splitlines() if line.startswith("+") and not line.startswith("+++")]

    return {
        "added": added,
        "removed": removed,
        "files": files,
        "subjects": subjects,
        "added_lines": added_lines,
    }


def check(facts: dict) -> list[tuple[str, str, str]]:
    """Return (severity, code, message) findings. FAIL blocks, WARN is advice."""
    findings: list[tuple[str, str, str]] = []
    size = facts["added"] + facts["removed"]

    if size > HARD_LINES:
        findings.append(("FAIL", "P001", f"diff is {size} lines; split anything over {HARD_LINES}"))
    elif size > MAX_LINES:
        findings.append(("WARN", "P002", f"diff is {size} lines; reviewers slow down past {MAX_LINES}"))

    if len(facts["files"]) > MAX_FILES:
        findings.append(("WARN", "P003", f"{len(facts['files'])} files changed; consider a narrower scope"))

    if not facts["subjects"]:
        findings.append(("FAIL", "P004", "the branch has no commits ahead of the base"))

    if len(facts["subjects"]) > MAX_COMMITS:
        findings.append(("WARN", "P005", f"{len(facts['subjects'])} commits; squash or split the story"))

    for subject in facts["subjects"]:
        if not SUBJECT.match(subject):
            findings.append(("FAIL", "P006", f"commit message is not conventional: {subject!r}"))
        elif len(subject) > 72:
            findings.append(("WARN", "P007", f"subject longer than 72 characters: {subject!r}"))

    touched = " ".join(facts["files"])
    source_changed = bool(facts["files"]) and any(
        not path.startswith(("docs/", ".github/")) and "test" not in path for path in facts["files"]
    )
    tests_changed = "test" in touched or "spec" in touched
    if source_changed and not tests_changed:
        findings.append(("WARN", "P008", "source changed without a test change; say how it was verified"))

    for line in facts["added_lines"]:
        for pattern, label in SECRET_PATTERNS:
            if pattern.search(line):
                findings.append(("FAIL", "P010", f"possible secret in the diff ({label})"))
                break

    for line in facts["added_lines"]:
        for pattern, label in DEBUG_PATTERNS:
            if pattern.search(line):
                findings.append(("WARN", "P011", f"{label} added: {line.strip()[:60]}"))
                break

    return findings


def describe(facts: dict) -> str:
    """Draft the pull request description from the commits and the diff."""
    what = "\n".join(f"- {subject}" for subject in facts["subjects"]) or "- (no commits)"
    return f"""## What
{what}

## Why
<!-- the symptom or the goal, one short paragraph; link the issue with Refs: #123 -->

## How it was tested
<!-- paste the command and the result, for example: python -m pytest -q -> 42 passed -->

## Risk and rollback
<!-- what could break, and the one command that undoes it: git revert <hash> -->

---
Diff: +{facts['added']} / -{facts['removed']} across {len(facts['files'])} file(s)"""


def report(findings: list[tuple[str, str, str]], facts: dict, title: str) -> bool:
    print(f"\n{title}")
    print(f"  +{facts['added']} / -{facts['removed']} lines · {len(facts['files'])} files · {len(facts['subjects'])} commits")
    if not findings:
        print("  ready for review: no findings")
        return True

    for severity, code, message in findings:
        print(f"  {severity:<4} {code}  {message}")

    blocking = [item for item in findings if item[0] == "FAIL"]
    print(f"  → {len(blocking)} blocking, {len(findings) - len(blocking)} advisory")
    return not blocking


# ---------------------------------------------------------------------------
# demo: one presentable branch, one branch a reviewer would reject
# ---------------------------------------------------------------------------
def build_demo(root: Path) -> None:
    root.mkdir(parents=True, exist_ok=True)
    def run(*args):
        return subprocess.run(
            ["git", *args], cwd=root, capture_output=True, text=True, check=True
        )

    run("init", "-b", "main")
    run("config", "user.name", "Lab User")
    run("config", "user.email", "lab@example.com")
    run("config", "core.autocrlf", "false")

    (root / "src").mkdir(exist_ok=True)
    (root / "tests").mkdir(exist_ok=True)
    (root / "src" / "service.py").write_text("def total():\n    return 0\n", encoding="utf-8")
    (root / "tests" / "test_service.py").write_text("def test_total():\n    assert True\n", encoding="utf-8")
    run("add", "-A")
    run("commit", "-m", "feat(service): start the report service")

    # A presentable branch: small, tested, conventional messages.
    run("switch", "-c", "feature/report")
    (root / "src" / "service.py").write_text("def total(rows):\n    return sum(rows)\n", encoding="utf-8")
    run("commit", "-am", "feat(service): sum the rows in total()")
    (root / "tests" / "test_service.py").write_text(
        "from src.service import total\n\n\ndef test_total():\n    assert total([1, 2, 3]) == 6\n",
        encoding="utf-8",
    )
    run("commit", "-am", "test(service): cover the total sum")

    # A branch a reviewer would send back: huge, secret, debug print, no tests.
    run("switch", "-c", "feature/everything", "main")
    (root / "src" / "big.py").write_text("\n".join(f"VALUE_{i} = {i}" for i in range(600)) + "\n", encoding="utf-8")
    (root / "src" / "config.py").write_text('API_KEY = "sk-abcdef1234567890abcdef"\n', encoding="utf-8")
    (root / "src" / "debug.py").write_text('print("starting")\n', encoding="utf-8")
    run("add", "-A")
    run("commit", "-m", "update stuff")


def main(argv: list[str]) -> int:
    if "--repo" in argv:
        repo = Path(argv[argv.index("--repo") + 1]).resolve()
        base = argv[argv.index("--base") + 1] if "--base" in argv else "main"
        facts = analyse(repo, base)
        findings = check(facts)
        ok = report(findings, facts, f"{repo.name} → {base}")
        if "--describe" in argv:
            print("\n" + describe(facts))
        return 0 if ok else 1

    root = Path(tempfile.mkdtemp(prefix="day05-lab-"))
    try:
        build_demo(root)

        # analyse the presentable branch
        subprocess.run(["git", "switch", "feature/report"], cwd=root, capture_output=True, check=True)
        good_facts = analyse(root, "main")
        good_findings = check(good_facts)
        good_ok = report(good_findings, good_facts, "DEMO 1 · feature/report")

        # analyse the branch that must be rejected
        subprocess.run(["git", "switch", "feature/everything"], cwd=root, capture_output=True, check=True)
        bad_facts = analyse(root, "main")
        bad_findings = check(bad_facts)
        bad_ok = report(bad_findings, bad_facts, "DEMO 2 · feature/everything")

        print("\nDESCRIPTION DRAFT (from the presentable branch)")
        print(describe(good_facts))

        print("\n" + "-" * 66)
        print(f"{'PASS' if good_ok else 'FAIL'}   presentable branch has no blocking finding")
        print(f"{'PASS' if not bad_ok else 'FAIL'}   messy branch is blocked")
        blocking = [item for item in bad_findings if item[0] == "FAIL"]
        print(f"{'PASS' if len(blocking) >= 2 else 'FAIL'}   messy branch raised {len(blocking)} blocking finding(s)")
        print("-" * 66)

        if good_ok and not bad_ok and len(blocking) >= 2:
            print("The checker separates a reviewable branch from an unreviewable one.")
            return 0

        print("The checker did not behave as expected.")
        return 1
    finally:
        shutil.rmtree(root, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
