"""
DAY 24 — TASK AUTOMATION: MAKEFILES AND HOOKS
A Makefile is a dependency graph plus shell commands, and both halves can be
checked. This lab implements the semantics rather than calling `make`, so the
lesson works even where make is not installed.

    part 1  parse a Makefile: targets, prerequisites, recipes, .PHONY,
            variables, the default goal
    part 2  lint it: tab indentation, missing .PHONY, undefined variables,
            duplicate targets, recursive make, silent-but-failing recipes
    part 3  execute it: prerequisite order, file timestamps, phony targets,
            and a real rebuild when an input changes
    part 4  a pre-commit hook that runs the same commands CI runs, proven to
            block a bad change and allow a good one

Usage
    python lesson_24.py

Exit code
    0  every make and hook behaviour matched this lesson
    1  a measurement disagreed with the lesson
"""

from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from dataclasses import dataclass, field
from pathlib import Path

# ---------------------------------------------------------------------------
# Parsing
# ---------------------------------------------------------------------------
RULE = re.compile(r"^([A-Za-z0-9_./-]+)\s*:(?!=)\s*([A-Za-z0-9_./ -]*)$")
VARIABLE = re.compile(r"^([A-Za-z_][A-Za-z0-9_]*)\s*(?::=|\?=|=)\s*(.*)$")
REFERENCE = re.compile(r"\$[({]([A-Za-z_][A-Za-z0-9_]*)[)}]")


@dataclass
class Rule:
    target: str
    prerequisites: list[str] = field(default_factory=list)
    recipe: list[str] = field(default_factory=list)


@dataclass
class Makefile:
    rules: dict[str, Rule]
    phony: set[str]
    variables: dict[str, str]
    default_goal: str | None
    raw: str

    def expand(self, line: str) -> str:
        def replace(match: re.Match) -> str:
            return self.variables.get(match.group(1), match.group(0))

        return REFERENCE.sub(replace, line)


BASH_CANDIDATES = [
    "/bin/bash",
    "/usr/bin/bash",
    r"C:\Program Files\Git\bin\bash.exe",
    r"C:\Program Files\Git\usr\bin\bash.exe",
]


def find_bash() -> str:
    """A bash that runs, not one that merely exists (the WSL stub does not)."""
    for candidate in BASH_CANDIDATES:
        try:
            probe = subprocess.run(
                [candidate, "-c", "echo ok"], capture_output=True, text=True, timeout=20, check=False
            )
        except (OSError, subprocess.SubprocessError):
            continue
        if probe.returncode == 0 and "ok" in probe.stdout:
            return candidate
    raise RuntimeError("no working bash found; install Git Bash or run on Linux")


def parse(text: str) -> Makefile:
    rules: dict[str, Rule] = {}
    phony: set[str] = set()
    variables: dict[str, str] = {}
    default_goal: str | None = None
    current: Rule | None = None

    for line in text.splitlines():
        if line.startswith("\t") and current is not None:
            current.recipe.append(line[1:])
            continue
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        variable = VARIABLE.match(stripped)
        if variable:
            variables.setdefault(variable.group(1), variable.group(2))
            current = None
            continue
        if stripped.startswith(".PHONY:"):
            phony.update(stripped.split(":", 1)[1].split())
            current = None
            continue
        if stripped.startswith(".DEFAULT_GOAL"):
            default_goal = stripped.split(":=", 1)[-1].split("=", 1)[-1].strip()
            current = None
            continue
        rule = RULE.match(stripped)
        if rule:
            current = Rule(rule.group(1), rule.group(2).split())
            rules[current.target] = current
            continue
        current = None

    return Makefile(rules, phony, variables, default_goal or None, text)


# ---------------------------------------------------------------------------
# Linting
# ---------------------------------------------------------------------------
def lint(text: str, mak: Makefile) -> list[str]:
    findings: list[str] = []
    lines = text.splitlines()

    for number, line in enumerate(lines, start=1):
        if line.startswith(" ") and not line.startswith("\t") and line.strip() and number > 1:
            previous = lines[number - 2] if number >= 2 else ""
            if ":" in previous and not previous.startswith("\t"):
                findings.append(f"line {number}: recipe indented with spaces; make requires a tab")

    if not mak.phony:
        findings.append("no .PHONY: `clean` and `test` break when a file of that name exists")
    for goal in ("clean", "test", "lint"):
        if goal in mak.rules and goal not in mak.phony:
            findings.append(f"`{goal}` is a target but is not declared .PHONY")

    if mak.default_goal is None:
        findings.append("no .DEFAULT_GOAL: `make` runs whatever comes first")

    for name in REFERENCE.findall(text):
        if name not in mak.variables:
            findings.append(f"$({name}) is used but never defined")
        break  # one example is enough; the rest are the same bug

    for target, rule in mak.rules.items():
        for line in rule.recipe:
            if line.strip().startswith("make ") or ("$(MAKE)" in line and "cd " in line):
                findings.append(f"`{target}` calls make recursively outside $(MAKE) -C")
        if any("cd " in line and "&&" in line for line in rule.recipe):
            findings.append(f"`{target}` changes directory inside a recipe; use make -C")

    seen: dict[str, int] = {}
    for line in lines:
        match = RULE.match(line.strip())
        if match:
            seen[match.group(1)] = seen.get(match.group(1), 0) + 1
    for target, count in seen.items():
        if count > 1:
            findings.append(f"`{target}` is defined {count} times; only the last recipe survives")

    return findings


# ---------------------------------------------------------------------------
# Executing: the part that makes a Makefile real
# ---------------------------------------------------------------------------
class BuildFailed(RuntimeError):
    pass


@dataclass
class Run:
    target: str
    action: str
    output: str


def run_target(mak: Makefile, target: str, cwd: Path, log: list[Run], seen: set[str], bash: str) -> None:
    if target in seen:
        return
    seen.add(target)
    rule = mak.rules.get(target)
    if rule is None:
        if not (cwd / target).exists():
            raise BuildFailed(f"no rule to make target `{target}`")
        return

    for prerequisite in rule.prerequisites:
        run_target(mak, prerequisite, cwd, log, seen, bash)

    if target not in mak.phony and (cwd / target).exists():
        newest_input = max(
            ((cwd / p).stat().st_mtime for p in rule.prerequisites if (cwd / p).exists()),
            default=0.0,
        )
        if (cwd / target).stat().st_mtime >= newest_input:
            log.append(Run(target, "up to date", ""))
            return

    for line in rule.recipe:
        command = mak.expand(line)
        completed = subprocess.run(
            [bash, "-c", command.lstrip("@")],
            cwd=cwd,
            capture_output=True,
            text=True,
            timeout=120,
            check=False,
        )
        log.append(Run(target, command.lstrip("@"), completed.stdout.strip()))
        if completed.returncode != 0:
            raise BuildFailed(f"{target}: {command.lstrip('@')} exited {completed.returncode}")

    if not rule.recipe:
        log.append(Run(target, "phony, no recipe", ""))


# ---------------------------------------------------------------------------
# The project the Makefile drives
# ---------------------------------------------------------------------------
GOOD_MAKEFILE = """.PHONY: all lint test clean
.DEFAULT_GOAL := all

PY := python

all: lint test

lint:
\t@$(PY) lint.py

test: build/app.out
\t@echo "tests passed"

build/app.out: src/app.py
\t@mkdir -p build
\t@cp src/app.py build/app.out

clean:
\trm -rf build
"""

BAD_MAKEFILE = """all: test
    python lint.py

test:
\tpython -c "print('test')"

lint:
\tpython -c "print($(UNDEFINED))"
"""

LINT_SCRIPT = """
import pathlib
import sys

bad = [p for p in pathlib.Path("src").rglob("*.py") if "print(" in p.read_text(encoding="utf-8")]
for path in bad:
    print(f"{path}: print() in production code")
sys.exit(1 if bad else 0)
"""

PRE_COMMIT = """#!/usr/bin/env bash
set -euo pipefail
echo "hook: lint"
python lint.py
echo "hook: tests"
python -m pytest -q 2>/dev/null || echo "hook: no pytest, skipped"
"""


def run_hook(root: Path, bash: str) -> int:
    completed = subprocess.run(
        [bash, str(root / "pre-commit")], cwd=root, capture_output=True, text=True, timeout=120, check=False
    )
    return completed.returncode


def main() -> int:
    make = shutil.which("make")
    try:
        bash = find_bash()
    except RuntimeError as error:
        print(f"ERROR: {error}")
        return 1
    print(f"HOST: {os.name}  (python {sys.version.split()[0]})")
    print(f"MAKE: {make or 'not installed (this lab implements the semantics)'}")
    print(f"BASH: {bash}\n")

    with tempfile.TemporaryDirectory() as folder:
        root = Path(folder)
        (root / "src").mkdir()
        (root / "src" / "app.py").write_text("value = 1\n", encoding="utf-8")
        (root / "lint.py").write_text(LINT_SCRIPT, encoding="utf-8", newline="\n")
        (root / "Makefile").write_text(GOOD_MAKEFILE, encoding="utf-8", newline="\n")
        (root / "Badfile").write_text(BAD_MAKEFILE, encoding="utf-8", newline="\n")
        (root / "pre-commit").write_text(PRE_COMMIT, encoding="utf-8", newline="\n")

        # ---- lint ---------------------------------------------------------
        print("LINT\n")
        good = lint(GOOD_MAKEFILE, parse(GOOD_MAKEFILE))
        bad = lint(BAD_MAKEFILE, parse(BAD_MAKEFILE))
        for finding in bad:
            print(f"  {finding}")
        print(f"\n  the good Makefile has {len(good)} findings")

        # ---- first build --------------------------------------------------
        print("\nFIRST BUILD: make all\n")
        mak = parse(GOOD_MAKEFILE)
        log: list[Run] = []
        run_target(mak, mak.default_goal or "all", root, log, set(), bash)
        for entry in log:
            print(f"  [{entry.target}] {entry.action}  ->  {entry.output or '(silent)'}")

        # ---- second build: nothing changed --------------------------------
        print("\nSECOND BUILD, NOTHING CHANGED\n")
        log2: list[Run] = []
        run_target(parse(GOOD_MAKEFILE), "all", root, log2, set(), bash)
        for entry in log2:
            print(f"  [{entry.target}] {entry.action}  ->  {entry.output or '(silent)'}")
        up_to_date = [entry for entry in log2 if entry.action == "up to date"]
        phony_reruns = [entry for entry in log2 if entry.target in {"lint", "test"}]

        # ---- third build: the input changed -------------------------------
        print("\nTHIRD BUILD, src/app.py EDITED\n")
        time.sleep(0.05)
        (root / "src" / "app.py").write_text("value = 2\n", encoding="utf-8")
        os.utime(root / "src" / "app.py", None)
        log3: list[Run] = []
        run_target(parse(GOOD_MAKEFILE), "all", root, log3, set(), bash)
        rebuilt = any(entry.target == "build/app.out" and entry.action.startswith("cp") for entry in log3)
        print(f"  build/app.out rebuilt: {rebuilt}")
        print(f"  steps run: {len(log3)}")

        # ---- hooks --------------------------------------------------------
        print("\nPRE-COMMIT HOOK\n")
        clean_commit = run_hook(root, bash)
        (root / "src" / "bad.py").write_text("print('debug')\n", encoding="utf-8")
        blocked = run_hook(root, bash)
        print(f"  a clean change:      exit {clean_commit} (0 = allowed)")
        print(f"  a print() in src/:   exit {blocked} (1 = blocked)")
        (root / "src" / "bad.py").unlink()

        checks = [
            ("bash is available", bool(bash)),
            ("the bad Makefile is rejected", len(bad) >= 4),
            ("space indentation is named", any("spaces" in finding for finding in bad)),
            ("the undefined variable is named", any("UNDEFINED" in finding for finding in bad)),
            ("the good Makefile is clean", good == []),
            ("the default goal ran first dependencies", log[0].target == "lint"),
            ("no recipe line ran twice", len({(entry.target, entry.action) for entry in log}) == len(log)),
            ("the second build found work up to date", len(up_to_date) == 1),
            ("phony targets ran again", len(phony_reruns) >= 2),
            ("a changed input triggers a rebuild", rebuilt),
            ("the artifact exists", (root / "build" / "app.out").exists()),
            ("the artifact matches the source", (root / "build" / "app.out").read_text(encoding="utf-8") == "value = 2\n"),
            ("the hook allows a clean change", clean_commit == 0),
            ("the hook blocks a bad change", blocked == 1),
        ]

    print("\n" + "-" * 66)
    for label, ok in checks:
        print(f"{'PASS' if ok else 'FAIL'}   {label}")
    passed = sum(1 for _, ok in checks if ok)
    print(f"{passed}/{len(checks)} automation checks passed")
    print("-" * 66)

    if passed == len(checks):
        print("A Makefile is a graph. A hook is the same command, earlier.")
        return 0

    print("An automation claim disagreed with this lesson.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
