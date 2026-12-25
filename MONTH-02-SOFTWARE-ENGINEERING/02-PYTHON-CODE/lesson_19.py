"""
DAY 19 — READMES THAT WORK (DIATAXIS)
A README is documentation, and documentation can be tested.

Three checks, all mechanical:

    1. quadrants   tutorial, how-to, reference, explanation — which are missing
    2. quickstart  every console block is executed, and its output compared
    3. links       every relative link resolves to a file that exists

The first README is deliberately bad on all three counts. The second is the
same README after the fixes. Both are measured with the same code.

Usage
    python lesson_19.py

Exit code
    0  the broken README fails exactly where documented, the fixed one passes
    1  the checks disagreed with the lesson
"""

from __future__ import annotations

import re
import subprocess
import sys
import tempfile
from pathlib import Path

# ---------------------------------------------------------------------------
# The four quadrants (Diataxis) and how a section announces itself
# ---------------------------------------------------------------------------
QUADRANTS = {
    "tutorial": re.compile(r"^##\s+(quickstart|getting started|tutorial|first steps)", re.I | re.M),
    "how-to": re.compile(r"^##\s+(how to|how-to|recipes?|guides?)", re.I | re.M),
    "reference": re.compile(r"^##\s+(reference|api|configuration|cli)", re.I | re.M),
    "explanation": re.compile(r"^##\s+(why|architecture|design|concepts?|explanation)", re.I | re.M),
}

FENCE = re.compile(r"^```(\w*)[ \t]*\n(.*?)^```", re.S | re.M)
LINK = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")


def quadrants(markdown: str) -> tuple[set[str], set[str]]:
    present = {name for name, pattern in QUADRANTS.items() if pattern.search(markdown)}
    return present, set(QUADRANTS) - present


# ---------------------------------------------------------------------------
# The quickstart: console blocks are executed, not admired
# ---------------------------------------------------------------------------
def console_blocks(markdown: str) -> list[str]:
    return [body for language, body in FENCE.findall(markdown) if language in ("console", "bash", "shell")]


def steps(block: str) -> list[tuple[str, str]]:
    """Split `$ command` lines from the output they claim to produce."""
    pairs: list[tuple[str, str]] = []
    command: str | None = None
    expected: list[str] = []
    for line in block.splitlines():
        if line.startswith("$ "):
            if command is not None:
                pairs.append((command, "\n".join(expected).strip()))
            command = line[2:].strip()
            expected = []
        elif command is not None:
            expected.append(line)
    if command is not None:
        pairs.append((command, "\n".join(expected).strip()))
    return pairs


def run_quickstart(markdown: str, cwd: Path) -> list[tuple[str, bool, str]]:
    results: list[tuple[str, bool, str]] = []
    for block in console_blocks(markdown):
        for command, expected in steps(block):
            completed = subprocess.run(
                command.split(), cwd=cwd, capture_output=True, text=True, timeout=30, check=False
            )
            actual = completed.stdout.strip()
            ok = completed.returncode == 0 and actual == expected
            detail = "" if ok else f"expected {expected!r}, got {actual!r} (exit {completed.returncode})"
            results.append((command, ok, detail))
    return results


def broken_links(markdown: str, base: Path) -> list[str]:
    missing: list[str] = []
    for _, target in LINK.findall(markdown):
        if target.startswith(("http://", "https://", "#", "mailto:")):
            continue
        path = target.split("#")[0]
        if path and not (base / path).exists():
            missing.append(target)
    return missing


# ---------------------------------------------------------------------------
# The project the README documents: a real, runnable CLI
# ---------------------------------------------------------------------------
CLI = '''
import sys


def main(argv):
    if "--version" in argv:
        print("study-tracker 1.0.0")
        return 0
    if argv[:1] == ["add"] and len(argv) > 1:
        print(f"logged {argv[1]} minutes")
        return 0
    if argv[:1] == ["total"]:
        print("total 30 minutes")
        return 0
    print("usage: study_tracker.py add MINUTES | total | --version")
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
'''

BAD_README = """# Study Tracker

Track how many minutes you study each day.

## Installation

```console
$ python study_tracker.py --version
study-tracker 2.0.0
```

## Quickstart

```console
$ python study_tracker.py add 30
logged 30 minutes
$ python study_tracker.py total
total 30 minutes
```

## How to reset your data

Delete the database file: [reset guide](docs/resetting.md).

## Reference

| Command | Effect |
|---|---|
| `add MINUTES` | logs a session |
"""

FIXED_README = """# Study Tracker

Track how many minutes you study each day.

## Installation

Requires Python 3.10 or newer. There is nothing to install.

```console
$ python study_tracker.py --version
study-tracker 1.0.0
```

## Quickstart

```console
$ python study_tracker.py add 30
logged 30 minutes
$ python study_tracker.py total
total 30 minutes
```

## How to reset your data

Delete the database file, then run the quickstart again.
See the [reset guide](docs/reset.md).

## Reference

| Command | Effect |
|---|---|
| `add MINUTES` | logs a session |
| `total` | prints the sum |

## Why it is built this way

The CLI owns no state of its own: every command reads the database and writes
once, which keeps it safe to run twice and trivial to test.
"""


def report(title: str, markdown: str, cwd: Path) -> dict:
    present, missing = quadrants(markdown)
    results = run_quickstart(markdown, cwd)
    links = broken_links(markdown, cwd)
    failing = [result for result in results if not result[1]]
    return {
        "title": title,
        "present": present,
        "missing": missing,
        "results": results,
        "failing": failing,
        "links": links,
        "step_count": sum(len(steps(block)) for block in console_blocks(markdown)),
    }


def show(summary: dict) -> None:
    print(f"  {summary['title']}")
    print(f"    quadrants present: {', '.join(sorted(summary['present'])) or 'none'}")
    if summary["missing"]:
        print(f"    missing:           {', '.join(sorted(summary['missing']))}")
    print(f"    quickstart steps:  {summary['step_count']}  ({len(summary['failing'])} failing)")
    for command, _, detail in summary["failing"]:
        print(f"      {command}\n        {detail}")
    if summary["links"]:
        print(f"    broken links:      {', '.join(summary['links'])}")


def main() -> int:
    with tempfile.TemporaryDirectory() as folder:
        root = Path(folder)
        (root / "study_tracker.py").write_text(CLI, encoding="utf-8")
        (root / "docs").mkdir()
        (root / "docs" / "reset.md").write_text("# Reset\n\nDelete the database file.\n", encoding="utf-8")

        print("THE SAME README, BEFORE AND AFTER\n")
        before = report("as written", BAD_README, root)
        show(before)
        print()
        after = report("after the fixes", FIXED_README, root)
        show(after)

        checks = [
            ("the broken readme is missing the explanation quadrant", before["missing"] == {"explanation"}),
            ("every quadrant is found in the fixed readme", not after["missing"]),
            ("the broken readme has one failing command", len(before["failing"]) == 1),
            ("the failure is the version string", "2.0.0" in before["failing"][0][2]),
            ("the fixed readme's quickstart runs clean", not after["failing"]),
            ("commands really executed", len(after["results"]) == 3),
            ("the broken readme has one broken link", before["links"] == ["docs/resetting.md"]),
            (
                "the fixed readme has no broken links",
                after["links"] == [],
            ),
            ("the fixed readme adds no steps", after["step_count"] == before["step_count"]),
        ]

        print("\n" + "-" * 66)
        for label, ok in checks:
            print(f"{'PASS' if ok else 'FAIL'}   {label}")
        passed = sum(1 for _, ok in checks if ok)
        print(f"{passed}/{len(checks)} documentation checks passed")
        print("-" * 66)

        if passed == len(checks):
            print("A quickstart that has never been run is a guess with formatting.")
            return 0

        print("The README checks disagree with this lesson.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
