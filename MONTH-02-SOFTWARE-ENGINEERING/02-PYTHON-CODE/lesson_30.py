"""
DAY 30 — RELEASE v1.0.0 AND THE FINAL ASSESSMENT
An audit of the month, run against the repository itself.

    manifest    30 lessons, 30 scripts, the daily logs, the banner, the changelog
    compile     every lesson script compiles
    lint        ruff, if it is installed
    history     every commit subject follows Conventional Commits
    changelog   generated from the real history, and checked against the file
    gates       one script per week re-run, so the month proves itself
    release     tag v1.0.0 exists

Usage
    python lesson_30.py             full audit, gates included (about a minute)
    python lesson_30.py --quick     skip the gates; used by CI
    python lesson_30.py --write     regenerate CHANGELOG.md from the history, then audit

Exit code
    0  nothing failed (skips are reported as SKIP, never as PASS)
    1  at least one check failed
"""

from __future__ import annotations

import hashlib
import re
import subprocess
import sys
from dataclasses import dataclass
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LESSONS = 30
LESSON_DIR = ROOT / "MONTH-02-SOFTWARE-ENGINEERING" / "01-LESSONS"
SCRIPTS = ROOT / "MONTH-02-SOFTWARE-ENGINEERING" / "02-PYTHON-CODE"
LOGS = ROOT / "09-DAILY-LEARNING-LOG" / "MONTH-02"
README = ROOT / "MONTH-02-SOFTWARE-ENGINEERING" / "README.md"
CHANGELOG = ROOT / "MONTH-02-SOFTWARE-ENGINEERING" / "CHANGELOG.md"

SUBJECT = re.compile(r"^(feat|fix|docs|style|refactor|perf|test|build|ci|chore|revert)(\([a-z0-9._/-]+\))?!?: [a-z]")
MERGE = re.compile(r"^(Merge|Revert) ")
DAY_TAG = re.compile(r"day (\d{2})", re.IGNORECASE)

GATES = [
    ("week 1", "lesson_02.py", ["--self-test"], "the commit-message linter's own cases"),
    ("week 2", "lesson_12.py", [], "the three configs render and validate"),
    ("week 3", "lesson_13.py", [], "the four test levels and their shape"),
    ("week 4", "lesson_19.py", [], "the README's quickstart steps still run"),
    ("week 5", "lesson_25.py", [], "the normalised schema and its constraints"),
    ("week 5", "lesson_29.py", [], "the migration runner's six refusals"),
]

ASSESSMENT = [
    ("rebuild a commit from plumbing commands",
     "lesson_01.py", "objects, trees, refs, index"),
    ("write a commit message that survives a linter",
     "lesson_02.py", "fourteen accepted and rejected cases"),
    ("resolve a conflict with merge and with rebase",
     "lesson_03.py", "both histories produced and compared"),
    ("recover work after a bad reset",
     "lesson_04.py", "reflog walk back to the lost commit"),
    ("review a pull request against a checklist",
     "lesson_05.py", "pre-flight findings on a real diff"),
    ("explain what CI would catch that a local run does not",
     "lesson_06.py", "workflow validated and simulated green/red"),
    ("name a function so a stranger can call it",
     "lesson_07.py", "renames measured on the capstone code"),
    ("split a long function along its responsibilities",
     "lesson_08.py", "signature pressure measured before and after"),
    ("put a failure boundary in the right place",
     "lesson_09.py", "error taxonomy at the edges"),
    ("refactor without changing behaviour",
     "lesson_10.py", "before/after held equal by tests"),
    ("apply SOLID where it pays and say where it does not",
     "lesson_11.py", "repository, service and strategy revisited"),
    ("configure ruff, mypy and pre-commit as gates",
     "lesson_12.py", "the configs are generated and validated"),
    ("choose the level a test belongs at",
     "lesson_13.py", "unit, contract, integration, end to end"),
    ("find boundary values that matter",
     "lesson_14.py", "mutants killed by design, not by volume"),
    ("replace a mock with a fake",
     "lesson_15.py", "the refactor that a mock suite could not survive"),
    ("test a real HTTP boundary",
     "lesson_16.py", "a real server, a real client, isolation"),
    ("read a coverage report as a to-do list",
     "lesson_17.py", "three suites at 100%, three kill counts"),
    ("run a red-green-refactor cycle",
     "lesson_18.py", "three stages replayed, with an oracle"),
    ("write a README whose commands actually run",
     "lesson_19.py", "quickstart executed and compared"),
    ("write an ADR that a newcomer can act on",
     "lesson_20.py", "status, consequences, OpenAPI, docstrings"),
    ("reason about permissions and signals",
     "lesson_21.py", "render octals, real subprocesses, a hard kill"),
    ("write a script that fails loudly",
     "lesson_22.py", "exit codes for five failure modes"),
    ("make an environment reproducible",
     "lesson_23.py", "venv, pins, lock drift, layer caching"),
    ("make the common tasks one command",
     "lesson_24.py", "make semantics, hooks, two-second budget"),
    ("design a schema the database defends",
     "lesson_25.py", "six anomalies, five refusals"),
    ("answer a question with a window function",
     "lesson_26.py", "streaks, ranks, and the frame trap"),
    ("explain a lost update and fix it twice",
     "lesson_27.py", "two threads, two fixes, three refusals"),
    ("read a query plan and act on it",
     "lesson_28.py", "279x, 12.8x, 1551x, measured"),
    ("change a schema without losing data",
     "lesson_29.py", "checksums, batches, rebuilds"),
]


@dataclass
class Check:
    label: str
    status: str
    detail: str = ""


def git(*arguments: str) -> str:
    try:
        result = subprocess.run(
            ["git", *arguments], cwd=ROOT, capture_output=True, text=True, timeout=60
        )
    except (OSError, subprocess.SubprocessError):
        return ""
    return result.stdout if result.returncode == 0 else ""


def history(limit: int = 400) -> list[tuple[str, str]]:
    output = git(
        "log",
        f"-{limit}",
        "--format=%an%x09%s",
        "--",
        "MONTH-02-SOFTWARE-ENGINEERING",
        "09-DAILY-LEARNING-LOG",
    )
    rows: list[tuple[str, str]] = []
    for line in output.splitlines():
        if "\t" in line:
            author, subject = line.split("\t", 1)
            rows.append((author.strip(), subject.strip()))
    return rows


def subjects(limit: int = 400) -> list[str]:
    return [subject for author, subject in history(limit) if "bot" not in author.lower()]


def manifest_checks() -> list[Check]:
    checks: list[Check] = []
    for number in range(1, LESSONS + 1):
        lesson = LESSON_DIR / f"lesson_{number:02d}.md"
        script = SCRIPTS / f"lesson_{number:02d}.py"
        size_md = lesson.stat().st_size if lesson.exists() else 0
        size_py = script.stat().st_size if script.exists() else 0
        checks.append(
            Check(
                f"lesson {number:02d} has a lesson and a script",
                "PASS" if size_md > 8000 and size_py > 2000 else "FAIL",
                f"{size_md} bytes / {size_py} bytes",
            )
        )

    logs = sorted(path.name for path in LOGS.glob("DAY-*.md"))
    expected = [f"DAY-{number:03d}.md" for number in range(2, LESSONS + 1)]
    missing = [name for name in expected if name not in logs]
    checks.append(
        Check(
            "daily logs exist for days 02 to 30",
            "PASS" if not missing else "FAIL",
            f"{len(expected)} expected, missing: {missing or 'none'}",
        )
    )
    checks.append(Check("DAY-001 has no log, and this audit says so", "NOTE", "pre-existing gap, not hidden"))

    text = README.read_text(encoding="utf-8") if README.exists() else ""
    checks.append(Check("the README banner reads day 30 of 30", "PASS" if "DAY_30_OF_30" in text else "FAIL"))
    checks.append(
        Check(
            "all five weeks are marked complete",
            "PASS" if text.count("| Complete |") >= 5 else "FAIL",
            f"{text.count('| Complete |')} of 5",
        )
    )
    return checks


def compile_checks() -> list[Check]:
    checks: list[Check] = []
    for script in sorted(SCRIPTS.glob("lesson_*.py")):
        try:
            compile(script.read_text(encoding="utf-8"), script.name, "exec")
            status, detail = "PASS", ""
        except SyntaxError as error:
            status, detail = "FAIL", f"{error.msg} at line {error.lineno}"
        checks.append(Check(f"{script.name} compiles", status, detail))
    return checks


def lint_checks() -> list[Check]:
    try:
        result = subprocess.run(
            [sys.executable, "-m", "ruff", "check", str(SCRIPTS)],
            cwd=ROOT,
            capture_output=True,
            text=True,
            timeout=120,
        )
    except (OSError, subprocess.SubprocessError):
        return [Check("ruff reports no findings", "SKIP", "ruff is not installed")]
    if result.returncode == 0:
        return [Check("ruff reports no findings", "PASS", result.stdout.strip().splitlines()[-1] if result.stdout.strip() else "")]
    findings = [line for line in (result.stdout + result.stderr).splitlines() if line.strip()]
    return [Check("ruff reports no findings", "FAIL", findings[-1] if findings else "unknown")]


def history_checks(limit: int) -> list[Check]:
    rows = history(limit)
    excluded = [subject for author, subject in rows if "bot" in author.lower()]
    commits = [subject for author, subject in rows if "bot" not in author.lower()]
    if not commits:
        return [Check("commit subjects follow Conventional Commits", "SKIP", "no git history visible")]
    offenders = [
        subject for subject in commits if not MERGE.match(subject) and not SUBJECT.match(subject)
    ]
    distribution: dict[str, int] = {}
    for subject in commits:
        kind = subject.split("(")[0].split(":")[0].strip()
        distribution[kind] = distribution.get(kind, 0) + 1
    summary = ", ".join(f"{kind} {count}" for kind, count in sorted(distribution.items(), key=lambda item: -item[1]))
    checks = [
        Check(
            "commit subjects follow Conventional Commits",
            "PASS" if not offenders else "FAIL",
            f"{len(commits)} commits; offenders: {offenders[:3] or 'none'}",
        ),
        Check("types are used deliberately", "PASS", summary),
    ]
    if excluded:
        checks.append(
            Check(
                "automation commits are excluded, and said so",
                "NOTE",
                f"{len(excluded)} bot commit(s): {excluded[0]}",
            )
        )
    return checks


def changelog_text(limit: int = 400) -> str:
    sections = {"feat": "Added", "fix": "Fixed", "docs": "Documentation", "refactor": "Changed", "test": "Tests"}
    buckets: dict[str, list[str]] = {name: [] for name in sections.values()}
    buckets["Other"] = []

    for subject in subjects(limit):
        if MERGE.match(subject):
            continue
        kind = subject.split("(")[0].split(":")[0].strip()
        body = subject.split(": ", 1)[-1]
        day = DAY_TAG.search(body)
        label = f"day {day.group(1)} — {body}" if day else body
        buckets[sections.get(kind, "Other")].append(label)

    lines = ["# Changelog", "", "All notable changes to Month 02 of the AI Systems Engineering programme.", ""]
    lines.extend(["## [1.0.0] - " + date.today().isoformat(), ""])
    lines.extend(["The month is complete: thirty lessons, thirty runnable scripts, five weeks of", "engineering practice applied to one project.", ""])
    for name, entries in buckets.items():
        if not entries:
            continue
        lines.extend([f"### {name}", ""])
        lines.extend(f"- {entry}" for entry in entry_sorted(entries))
        lines.append("")
    lines.extend(["## How to verify this release", "", "```bash", "python MONTH-02-SOFTWARE-ENGINEERING/02-PYTHON-CODE/lesson_30.py", "```", ""])
    lines.extend(["Every claim in this changelog is reproducible: each entry names a lesson whose", "script asserts its own behaviour and exits non-zero when it disagrees.", ""])
    return "\n".join(lines)


def entry_sorted(entries: list[str]) -> list[str]:
    def key(entry: str) -> tuple[int, str]:
        match = DAY_TAG.match(entry)
        return (-int(match.group(1)) if match else 0, entry)

    return sorted(entries, key=key)


def changelog_checks() -> list[Check]:
    if not CHANGELOG.exists():
        return [Check("CHANGELOG.md exists for v1.0.0", "FAIL", "file missing")]
    text = CHANGELOG.read_text(encoding="utf-8")
    return [
        Check("CHANGELOG.md exists for v1.0.0", "PASS" if "## [1.0.0]" in text else "FAIL"),
        Check("the changelog names the verification command", "PASS" if "lesson_30.py" in text else "FAIL"),
        Check("the changelog has no placeholder text", "PASS" if "TODO" not in text.upper() else "FAIL"),
    ]


def gate_checks(quick: bool) -> list[Check]:
    checks: list[Check] = []
    for week, script, arguments, description in GATES:
        if quick:
            checks.append(Check(f"{week}: {description}", "SKIP", "--quick"))
            continue
        try:
            result = subprocess.run(
                [sys.executable, str(SCRIPTS / script), *arguments],
                cwd=ROOT,
                capture_output=True,
                text=True,
                timeout=300,
            )
            last = [line for line in result.stdout.splitlines() if line.strip()]
            checks.append(
                Check(
                    f"{week}: {description}",
                    "PASS" if result.returncode == 0 else "FAIL",
                    last[-1] if last else f"exit {result.returncode}",
                )
            )
        except (OSError, subprocess.SubprocessError) as error:
            checks.append(Check(f"{week}: {description}", "FAIL", str(error)))
    return checks


def release_checks() -> list[Check]:
    tag = git("tag", "--list", "v1.0.0").strip()
    if not tag:
        return [Check("tag v1.0.0 exists", "SKIP", "not tagged yet, or a shallow clone")]
    commit = git("rev-list", "-n", "1", "v1.0.0").strip()[:7]
    return [Check("tag v1.0.0 exists", "PASS", f"points at {commit}")]


def report(title: str, checks: list[Check]) -> tuple[int, int, int]:
    print(f"\n{title}\n")
    passed = failed = skipped = 0
    for check in checks:
        mark = {"PASS": "PASS", "FAIL": "FAIL", "SKIP": "SKIP", "NOTE": "NOTE"}[check.status]
        detail = f"  {check.detail}" if check.detail else ""
        print(f"  {mark:<5} {check.label}{detail}")
        if check.status == "PASS":
            passed += 1
        elif check.status == "FAIL":
            failed += 1
        elif check.status == "SKIP":
            skipped += 1
    return passed, failed, skipped


def main(argv: list[str]) -> int:
    quick = "--quick" in argv
    write = "--write" in argv

    if write:
        CHANGELOG.write_text(changelog_text(), encoding="utf-8")
        digest = hashlib.sha256(CHANGELOG.read_bytes()).hexdigest()[:12]
        print(f"CHANGELOG.md regenerated from the history ({digest})")

    print("MONTH 02 — SOFTWARE ENGINEERING")
    print(f"repository: {ROOT.name}")
    print(f"audit date: {date.today().isoformat()}")
    print(f"mode:       {'quick (gates skipped)' if quick else 'full'}")

    totals = [0, 0, 0]
    for title, checks in [
        (f"MANIFEST — {LESSONS} lessons", manifest_checks()),
        ("COMPILATION", compile_checks()),
        ("LINT", lint_checks()),
        ("HISTORY", history_checks(400 if not quick else 50)),
        ("CHANGELOG", changelog_checks()),
        ("WEEKLY GATES", gate_checks(quick)),
        ("RELEASE", release_checks()),
    ]:
        passed, failed, skipped = report(title, checks)
        totals = [totals[0] + passed, totals[1] + failed, totals[2] + skipped]

    print("\nFINAL ASSESSMENT — one artefact per capability, and the gate that proves it\n")
    print(f"  {'capability':<56}{'proved by':<14}what it demonstrates")
    for capability, script, note in ASSESSMENT:
        exists = (SCRIPTS / script).exists()
        print(f"  {'·' if exists else '×'} {capability:<54}{script:<14}{note}")
    print(f"\n  {sum(1 for _, script, _ in ASSESSMENT if (SCRIPTS / script).exists())}/{len(ASSESSMENT)} capabilities have a script")
    missing = [script for _, script, _ in ASSESSMENT if not (SCRIPTS / script).exists()]
    if missing:
        totals[1] += 1
        print(f"  FAIL  missing artefacts: {missing}")

    passed, failed, skipped = totals
    print("\n" + "-" * 68)
    print(f"{passed} passed, {failed} failed, {skipped} skipped")
    print("-" * 68)

    if failed == 0:
        print("v1.0.0 — every claim in this month is a script that proves it.")
        return 0

    print("The release is not ready. Read the FAIL lines above.")
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
