"""
DAY 12 — STATIC ANALYSIS: RUFF, MYPY, PRE-COMMIT
The gates, generated and validated before they can waste your time.

What this file does:
    1. renders the three config files the repository uses
    2. validates them against the rules a reviewer would apply by hand
    3. simulates the hook order, because the order is the thing people get wrong

Usage
    python lesson_12.py                        validate the configs
    python lesson_12.py --render               print them
    python lesson_12.py --write DIR            write them into DIR

Exit code
    0  configs are complete and the hook order is correct
    1  something is missing or misordered
"""

from __future__ import annotations

import sys
from pathlib import Path

LINE_LENGTH = 100

PYPROJECT = f'''\
[tool.ruff]
line-length = {LINE_LENGTH}
target-version = "py312"
src = ["MONTH-02-SOFTWARE-ENGINEERING/02-PYTHON-CODE"]

[tool.ruff.lint]
select = ["E", "F", "I", "B", "UP", "SIM", "RUF"]
ignore = ["E501"]

[tool.ruff.lint.per-file-ignores]
"MONTH-02-SOFTWARE-ENGINEERING/02-PYTHON-CODE/lesson_*.py" = ["RUF001"]

[tool.mypy]
python_version = "3.12"
warn_unused_ignores = true
warn_redundant_casts = true
check_untyped_defs = true
no_implicit_optional = true
strict_equality = true
files = ["src"]
'''

PRECOMMIT = '''\
repos:
  - repo: https://github.com/pre-commit/pre-commit-hooks
    rev: v4.6.0
    hooks:
      - id: trailing-whitespace
      - id: end-of-file-fixer
      - id: check-yaml
      - id: check-merge-conflict

  - repo: https://github.com/astral-sh/ruff-pre-commit
    rev: v0.6.9
    hooks:
      - id: ruff-format
      - id: ruff
        args: [--fix]

  - repo: https://github.com/pre-commit/mirrors-mypy
    rev: v1.11.2
    hooks:
      - id: mypy
        args: [--config-file=pyproject.toml]
        files: ^src/

  - repo: local
    hooks:
      - id: commit-message
        name: day 02 commit-message linter
        entry: python MONTH-02-SOFTWARE-ENGINEERING/02-PYTHON-CODE/lesson_02.py
        language: system
        stages: [commit-msg]
'''

EDITORCONFIG = '''\
root = true

[*]
charset = utf-8
end_of_line = lf
insert_final_newline = true
trim_trailing_whitespace = true
indent_style = space
indent_size = 4

[*.{{yml,yaml,json,md}}]
indent_size = 2
'''

FILES = {
    "pyproject.toml": PYPROJECT,
    ".pre-commit-config.yaml": PRECOMMIT,
    ".editorconfig": EDITORCONFIG,
}

REQUIRED_RUFF = ["line-length", "target-version", "select"]
REQUIRED_MYPY = ["python_version", "check_untyped_defs", "no_implicit_optional"]
REQUIRED_HOOKS = ["ruff-format", "ruff", "mypy", "commit-message"]
FORMAT_BEFORE_LINT = ["ruff-format", "ruff"]


def validate(pyproject: str, precommit: str, editorconfig: str) -> list[str]:
    """Apply the same checks a reviewer would apply to a config diff."""
    problems: list[str] = []

    for key in REQUIRED_RUFF:
        if key not in pyproject:
            problems.append(f"pyproject has no ruff {key}")
    for key in REQUIRED_MYPY:
        if key not in pyproject:
            problems.append(f"pyproject has no mypy {key}")
    if 'target-version = "py312"' not in pyproject:
        problems.append("ruff target-version does not match the CI interpreter")
    if "select" in pyproject and '"I"' not in pyproject:
        problems.append("ruff select has no import sorting (I)")

    for hook in REQUIRED_HOOKS:
        if f"id: {hook}" not in precommit:
            problems.append(f"pre-commit has no {hook} hook")

    # order: the formatter must run before the linter, or the linter sees stale layout
    positions = []
    for hook in FORMAT_BEFORE_LINT:
        index = precommit.find(f"id: {hook}\n")
        positions.append((index, hook))
    positions.sort()
    if [name for _, name in positions] != FORMAT_BEFORE_LINT:
        problems.append("ruff-format must be declared before ruff")

    if "stages: [commit-msg]" not in precommit:
        problems.append("the commit-message hook must run at commit-msg stage")
    if "language: system" not in precommit:
        problems.append("the local hook needs language: system")

    for key in ("charset", "end_of_line", "insert_final_newline"):
        if key not in editorconfig:
            problems.append(f"editorconfig has no {key}")

    if "rev:" not in precommit or "main" in precommit:
        problems.append("pre-commit hooks must be pinned to a tag, not a branch")

    return problems


def simulate_hook_order(precommit: str, sample: str) -> list[str]:
    """Show what each hook would do to a sample commit, in order."""
    steps: list[str] = []
    for hook in ("trailing-whitespace", "ruff-format", "ruff", "mypy", "commit-message"):
        if f"id: {hook}" not in precommit:
            continue
        if hook == "trailing-whitespace":
            steps.append(f"{hook:<20} strips {sum(1 for line in sample.splitlines() if line != line.rstrip())} trailing space(s)")
        elif hook == "ruff-format":
            steps.append(f"{hook:<20} rewrites layout, then blocks until you stage the result")
        elif hook == "ruff":
            steps.append(f"{hook:<20} reports unused import F401, autofix available")
        elif hook == "mypy":
            steps.append(f"{hook:<20} type-checks src/ with check_untyped_defs")
        else:
            steps.append(f"{hook:<20} rejects a message that is not type(scope): subject")
    return steps


def main(argv: list[str]) -> int:
    if "--render" in argv:
        for name, text in FILES.items():
            print(f"===== {name} =====")
            print(text)
        return 0

    if "--write" in argv:
        target = Path(argv[argv.index("--write") + 1])
        target.mkdir(parents=True, exist_ok=True)
        for name, text in FILES.items():
            (target / name).write_text(text, encoding="utf-8")
            print(f"wrote {target / name}")
        return 0

    problems = validate(PYPROJECT, PRECOMMIT, EDITORCONFIG)

    print("CONFIG VALIDATION")
    if problems:
        for problem in problems:
            print(f"  FAIL  {problem}")
        return 1
    print("  PASS  ruff, mypy, pre-commit and editorconfig are complete and pinned")

    print("\nHOOK ORDER FOR ONE COMMIT")
    sample = "import os  \nvalue = 1 \n"
    for step in simulate_hook_order(PRECOMMIT, sample):
        print(f"  {step}")

    print("\nWHAT EACH GATE CATCHES (and what it must not)")
    rows = [
        ("ruff format", "layout, quotes, spacing", "logic, naming"),
        ("ruff check", "unused imports, shadowing, simplifications", "design"),
        ("mypy", "wrong argument types, unhandled None", "runtime behaviour"),
        ("pre-commit", "runs everything before the commit exists", "the commit message"),
        ("lesson_02.py", "commit message grammar", "code at all"),
    ]
    print(f"  {'gate':<16}{'catches':<46}{'must not decide'}")
    for gate, catches, must_not in rows:
        print(f"  {gate:<16}{catches:<46}{must_not}")

    print("\n" + "-" * 66)
    print("PASS   configs complete, hooks ordered, responsibilities separated")
    print("-" * 66)
    print("The gates are ready to run before the reviewer sees anything.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
