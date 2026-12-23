"""
DAY 06 — CONTINUOUS INTEGRATION WITH GITHUB ACTIONS
Three things in one file:

    1. render   the workflow yaml this repository actually uses
    2. validate that workflow before it ever reaches GitHub
    3. simulate a run locally, so a red build is found on your machine

Usage
    python lesson_06.py                render, validate, then simulate two runs
    python lesson_06.py --render       print the workflow yaml only
    python lesson_06.py --write PATH   write the workflow to PATH

Exit code
    0  the workflow is valid and the simulation separated a green run from a red one
    1  something in the workflow or the simulation is wrong
"""

from __future__ import annotations

import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

PYTHON_DIR = "MONTH-02-SOFTWARE-ENGINEERING/02-PYTHON-CODE"
SUBJECT = re.compile(r"^(feat|fix|docs|style|refactor|perf|test|build|ci|chore|revert)(\([a-z0-9._/-]+\))?!?: .+")
MAX_DIFF_LINES = 400
MAX_SUBJECT = 72

# The workflow, as data. Rendered to yaml below, so the structure is checkable in tests.
WORKFLOW = {
    "name": "CI",
    "on": {
        "push": {"branches": ["main"]},
        "pull_request": {},
    },
    "permissions": {"contents": "read"},
    "concurrency": {"group": "ci-${{ github.ref }}", "cancel-in-progress": True},
    "jobs": {
        "python-code": {
            "runs-on": "ubuntu-latest",
            "steps": [
                {"uses": "actions/checkout@v4"},
                {"uses": "actions/setup-python@v5", "with": {"python-version": "3.12"}},
                {"name": "Compile every lesson", "run": f"python -m compileall -q {PYTHON_DIR}"},
                {"name": "Day 02 commit-message linter self-test", "run": f"python {PYTHON_DIR}/lesson_02.py --self-test"},
                {"name": "Day 05 pull-request pre-flight", "run": f"python {PYTHON_DIR}/lesson_05.py"},
            ],
        },
        "commit-hygiene": {
            "runs-on": "ubuntu-latest",
            "if": "github.event_name == 'pull_request'",
            "steps": [
                {"uses": "actions/checkout@v4", "with": {"fetch-depth": 0}},
                {
                    "name": "Lint every commit in the pull request",
                    "run": (
                        "for sha in $(git rev-list ${{ github.event.pull_request.base.sha }}..HEAD); "
                        "do git log -1 --format=%B $sha > /tmp/message.txt; "
                        f"python {PYTHON_DIR}/lesson_02.py /tmp/message.txt || exit 1; done"
                    ),
                },
            ],
        },
    },
}


def render_value(value, indent: int) -> list[str]:
    """A deliberately small yaml writer: enough for this workflow, nothing more."""
    pad = "  " * indent
    lines: list[str] = []

    if isinstance(value, dict):
        for key, item in value.items():
            if isinstance(item, (dict, list)) and item:
                lines.append(f"{pad}{key}:")
                lines.extend(render_value(item, indent + 1))
            elif isinstance(item, list) and not item:
                lines.append(f"{pad}{key}: []")
            elif isinstance(item, dict) and not item:
                lines.append(f"{pad}{key}: {{}}")
            else:
                lines.append(f"{pad}{key}: {format_scalar(item)}")
    elif isinstance(value, list):
        for item in value:
            if isinstance(item, dict):
                first, *rest = render_value(item, indent + 1)
                lines.append(f"{pad}- {first.strip()}")
                lines.extend(rest)
            else:
                lines.append(f"{pad}- {format_scalar(item)}")
    else:
        lines.append(f"{pad}{format_scalar(value)}")

    return lines


def format_scalar(value) -> str:
    if isinstance(value, bool):
        return "true" if value else "false"
    text = str(value)
    # Versions like 3.12 must stay strings; unquoted yaml turns them into floats.
    if re.fullmatch(r"\d+\.\d+", text):
        return f"'{text}'"
    if '"' in text and "'" not in text:
        return f"'{text}'"
    if any(token in text for token in (": ", "#", "${{")) or text.startswith(("{", "[")):
        return f'"{text}"'
    return text


def render(workflow: dict = WORKFLOW) -> str:
    return "\n".join(render_value(workflow, 0)) + "\n"


def validate(workflow: dict = WORKFLOW) -> list[str]:
    """The checks that catch a broken workflow before GitHub does."""
    problems: list[str] = []

    if not workflow.get("name"):
        problems.append("workflow has no name")
    if not workflow.get("on"):
        problems.append("workflow has no triggers")
    if "permissions" not in workflow:
        problems.append("workflow does not declare permissions (least privilege)")
    if not workflow.get("jobs"):
        return [*problems, "workflow has no jobs"]

    for job_name, job in workflow["jobs"].items():
        if "runs-on" not in job:
            problems.append(f"job {job_name} has no runs-on")
        steps = job.get("steps") or []
        if not steps:
            problems.append(f"job {job_name} has no steps")
            continue
        if not any("checkout" in str(step.get("uses", "")) for step in steps):
            problems.append(f"job {job_name} never checks out the repository")
        for index, step in enumerate(steps, start=1):
            if "uses" not in step and "run" not in step:
                problems.append(f"job {job_name} step {index} has neither uses nor run")
            if "uses" in step and "@" not in step["uses"]:
                problems.append(f"job {job_name} step {index} uses an action without a version")

    return problems


# ---------------------------------------------------------------------------
# a very small local runner: execute the same gates the workflow runs
# ---------------------------------------------------------------------------
def git(repo: Path, *args: str) -> str:
    return subprocess.run(["git", *args], cwd=repo, capture_output=True, text=True, check=True).stdout


def gate_compile(repo: Path, files: list[Path]) -> tuple[bool, str]:
    broken = []
    for path in files:
        result = subprocess.run([sys.executable, "-m", "py_compile", str(path)], capture_output=True, text=True)
        if result.returncode != 0:
            broken.append(path.name)
    return not broken, "all lesson files compile" if not broken else f"compile failed: {', '.join(broken)}"


def gate_commit_messages(repo: Path, base: str) -> tuple[bool, str]:
    subjects = [line for line in git(repo, "log", "--format=%s", f"{base}..HEAD").strip().splitlines() if line]
    if not subjects:
        return False, "no commits ahead of base"
    bad = [subject for subject in subjects if not SUBJECT.match(subject) or len(subject) > MAX_SUBJECT]
    if bad:
        return False, f"non-conventional: {bad[0]!r}"
    return True, f"{len(subjects)} commit message(s) pass"


def gate_diff_size(repo: Path, base: str) -> tuple[bool, str]:
    total = 0
    for line in git(repo, "diff", "--numstat", f"{base}...HEAD").strip().splitlines():
        added, removed, _ = line.split("\t")
        if added.isdigit():
            total += int(added) + int(removed)
    if total > MAX_DIFF_LINES:
        return False, f"diff is {total} lines (limit {MAX_DIFF_LINES})"
    return True, f"diff is {total} lines"


def gate_tests(repo: Path) -> tuple[bool, str]:
    result = subprocess.run(
        [sys.executable, "-m", "unittest", "discover", "-q"], cwd=repo, capture_output=True, text=True
    )
    tail = (result.stderr or result.stdout).strip().splitlines()
    return result.returncode == 0, (tail[-1] if tail else "no output")


def run_pipeline(repo: Path, base: str, lesson_files: list[Path], title: str) -> bool:
    print(f"\n{title}")
    gates = [
        ("compile", lambda: gate_compile(repo, lesson_files)),
        ("commit-messages", lambda: gate_commit_messages(repo, base)),
        ("diff-size", lambda: gate_diff_size(repo, base)),
        ("tests", lambda: gate_tests(repo)),
    ]
    passed = True
    for name, gate in gates:
        ok, detail = gate()
        passed = passed and ok
        print(f"  {'PASS' if ok else 'FAIL'}  {name:<16} {detail}")
    print(f"  → workflow {'green' if passed else 'red'}")
    return passed


def build_repo(root: Path, presentable: bool) -> None:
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
    (root / "src" / "__init__.py").write_text("", encoding="utf-8")
    (root / "src" / "service.py").write_text("def total(rows):\n    return sum(rows)\n", encoding="utf-8")
    (root / "tests" / "__init__.py").write_text("", encoding="utf-8")
    (root / "tests" / "test_service.py").write_text(
        "import unittest\n\nfrom src.service import total\n\n\n"
        "class TotalTest(unittest.TestCase):\n    def test_total(self):\n        self.assertEqual(total([1, 2, 3]), 6)\n",
        encoding="utf-8",
    )
    run("add", "-A")
    run("commit", "-m", "feat(service): start the report service")
    run("switch", "-c", "feature/report")

    if presentable:
        (root / "src" / "service.py").write_text("def total(rows):\n    return sum(rows) if rows else 0\n", encoding="utf-8")
        run("commit", "-am", "fix(service): return zero for an empty report")
    else:
        (root / "src" / "big.py").write_text("\n".join(f"VALUE_{i} = {i}" for i in range(600)) + "\n", encoding="utf-8")
        (root / "src" / "config.py").write_text('API_KEY = "sk-abcdef1234567890"\n', encoding="utf-8")
        (root / "tests" / "test_service.py").write_text(
            "import unittest\n\n\nclass BrokenTest(unittest.TestCase):\n    def test_fails(self):\n        self.assertEqual(1, 2)\n",
            encoding="utf-8",
        )
        run("add", "-A")
        run("commit", "-m", "update stuff")


def main(argv: list[str]) -> int:
    workflow_text = render()

    if "--render" in argv:
        print(workflow_text, end="")
        return 0

    if "--write" in argv:
        target = Path(argv[argv.index("--write") + 1])
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(workflow_text, encoding="utf-8")
        print(f"wrote {target}")
        return 0

    problems = validate()
    print("WORKFLOW VALIDATION")
    if problems:
        for problem in problems:
            print(f"  FAIL  {problem}")
        return 1
    print("  PASS  structure, triggers, permissions and steps are all present")

    print("\nRENDERED WORKFLOW (first 24 lines)")
    for line in workflow_text.splitlines()[:24]:
        print(f"  {line}")

    lesson_files = sorted(Path(__file__).parent.glob("lesson_0*.py"))
    root = Path(tempfile.mkdtemp(prefix="day06-lab-"))
    try:
        good_repo = root / "green"
        build_repo(good_repo, presentable=True)
        green = run_pipeline(good_repo, "main", lesson_files, "SIMULATED RUN · presentable branch")

        bad_repo = root / "red"
        build_repo(bad_repo, presentable=False)
        red = run_pipeline(bad_repo, "main", lesson_files, "SIMULATED RUN · branch that must be blocked")
    finally:
        shutil.rmtree(root, ignore_errors=True)

    print("\n" + "-" * 66)
    print(f"{'PASS' if green else 'FAIL'}   presentable branch produced a green run")
    print(f"{'PASS' if not red else 'FAIL'}   messy branch produced a red run")
    print("-" * 66)

    if green and not red:
        print("The pipeline separates a mergeable branch from one that must be blocked.")
        return 0

    print("The pipeline did not separate the two branches.")
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
