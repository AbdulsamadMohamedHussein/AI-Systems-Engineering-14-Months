"""
DAY 09 — ERROR HANDLING AT BOUNDARIES
A working taxonomy, a boundary that translates, and a CLI that exits honestly.

The same program in three layers:

    domain    raises ValidationError when the input is the user's fault
    storage   raises StorageError when the infrastructure fails
    cli       catches by type, translates, and chooses an exit code

Usage
    python lesson_09.py                  run the scenario harness
    python lesson_09.py --cli 5          add a reading of 5
    python lesson_09.py --cli abc        show the validation path
    python lesson_09.py --path DIR       scan code for exception smells

Exit code
    0  every scenario produced the documented exit code and message
    1  a scenario did not match
"""

from __future__ import annotations

import ast
import io
import sys
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path


# ---------------------------------------------------------------------------
# 1. the taxonomy: one root, four branches, no orphan exceptions
# ---------------------------------------------------------------------------
class AppError(Exception):
    """Base class for every error this application raises on purpose."""

    exit_code = 1
    http_status = 500

    def __init__(self, message: str, **context):
        super().__init__(message)
        self.message = message
        self.context = context

    def as_dict(self) -> dict:
        return {"error": type(self).__name__, "message": self.message, "context": self.context}


class ValidationError(AppError):
    """The caller sent something we cannot accept."""

    exit_code = 2
    http_status = 422


class NotFoundError(AppError):
    """The thing exists in the contract but not in the data."""

    exit_code = 4
    http_status = 404


class ServiceError(AppError):
    """Something we depend on failed; not the caller's fault."""

    exit_code = 3
    http_status = 503


class StorageError(ServiceError):
    """The persistence layer failed."""


# ---------------------------------------------------------------------------
# 2. domain: validate at the edge, raise with context
# ---------------------------------------------------------------------------
def parse_quantity(text: str) -> int:
    """Return a positive integer, or raise ValidationError explaining why."""
    stripped = text.strip()
    if not stripped:
        raise ValidationError("quantity is empty", field="quantity")
    try:
        value = int(stripped)
    except ValueError as error:
        raise ValidationError("quantity must be a whole number", field="quantity", given=stripped) from error
    if value <= 0:
        raise ValidationError("quantity must be greater than zero", field="quantity", given=value)
    return value


class ReadingRepository:
    """Pretends to be a database. `fail_with` lets the harness choose a failure."""

    def __init__(self, fail_with: str | None = None):
        self.fail_with = fail_with
        self.rows: list[int] = []

    def add(self, value: int) -> None:
        if self.fail_with == "storage":
            raise StorageError("could not write the reading", table="readings")
        if self.fail_with == "bug":
            raise KeyError("column 'valu' does not exist")  # a bug, not a domain error
        self.rows.append(value)


def add_reading(text: str, repo: ReadingRepository) -> int:
    """Parse, store, return the total. Knows nothing about the CLI."""
    value = parse_quantity(text)
    repo.add(value)
    return sum(repo.rows)


# ---------------------------------------------------------------------------
# 3. boundary: translate once, here, and nowhere else
# ---------------------------------------------------------------------------
def run_cli(args: list[str], repo: ReadingRepository | None = None) -> int:
    """A CLI boundary. Returns an exit code; never prints a traceback."""
    repository = repo or ReadingRepository()
    if not args:
        print("usage: lesson_09.py --cli <quantity>")
        return 2

    try:
        total = add_reading(args[0], repository)
    except ValidationError as error:
        print(f"invalid input: {error.message}")
        return error.exit_code
    except NotFoundError as error:
        print(f"not found: {error.message}")
        return error.exit_code
    except ServiceError as error:
        print(f"temporarily unavailable: {error.message}")
        return error.exit_code
    except Exception as error:  # last resort: log the class, hide the internals
        print(f"unexpected failure ({type(error).__name__}); nothing was changed")
        return 1
    else:
        print(f"total readings: {total}")
        return 0


# ---------------------------------------------------------------------------
# 4. the harness: prove each path
# ---------------------------------------------------------------------------
def capture(args: list[str], repo: ReadingRepository | None = None) -> tuple[int, str]:
    buffer = io.StringIO()
    with redirect_stdout(buffer), redirect_stderr(io.StringIO()):
        code = run_cli(args, repo)
    return code, buffer.getvalue().strip()


SCENARIOS = [
    ("valid input", ["5"], None, 0, "total readings: 5"),
    ("empty input", [""], None, 2, "invalid input: quantity is empty"),
    ("not a number", ["abc"], None, 2, "invalid input: quantity must be a whole number"),
    ("zero", ["0"], None, 2, "invalid input: quantity must be greater than zero"),
    ("storage failure", ["5"], "storage", 3, "temporarily unavailable: could not write the reading"),
    ("programming bug", ["5"], "bug", 1, "unexpected failure (KeyError); nothing was changed"),
]


def run_harness() -> int:
    failures = 0
    for name, args, failure, expected_code, expected_text in SCENARIOS:
        repo = ReadingRepository(fail_with=failure) if failure else ReadingRepository()
        code, output = capture(args, repo)
        ok = code == expected_code and output == expected_text
        failures += 0 if ok else 1
        print(f"{'PASS' if ok else 'FAIL'}  {name:<18} exit {code}  {output}")
        if not ok:
            print(f"      expected exit {expected_code}: {expected_text!r}")

    leaked = "KeyError:" in capture(["5"], ReadingRepository(fail_with="bug"))[1]
    print(f"{'PASS' if not leaked else 'FAIL'}  bug message hides internals")

    print("\n" + "-" * 66)
    print("TAXONOMY")
    for cls in (ValidationError, NotFoundError, ServiceError, StorageError):
        print(f"  {cls.__name__:<16} exit {cls.exit_code}  http {cls.http_status}")
    print(f"  {'AppError':<16} exit {AppError.exit_code}  http {AppError.http_status}")
    print("-" * 66)

    if failures == 0 and not leaked:
        print("Every failure produced the documented boundary behaviour.")
        return 0

    print(f"{failures} scenario(s) did not match.")
    return 1


# ---------------------------------------------------------------------------
# 5. a small scanner for exception smells
# ---------------------------------------------------------------------------
def scan_source(text: str) -> list[tuple[str, int, str]]:
    tree = ast.parse(text)
    findings: list[tuple[str, int, str]] = []

    for node in ast.walk(tree):
        if isinstance(node, ast.ExceptHandler):
            if node.type is None:
                findings.append(("E001", node.lineno, "bare except catches everything, including Ctrl-C"))
            elif (
                isinstance(node.type, ast.Name)
                and node.type.id == "Exception"
                and (not node.body or all(isinstance(stmt, ast.Pass) for stmt in node.body))
            ):
                findings.append(("E002", node.lineno, "swallows Exception with pass"))
            if not node.body:
                findings.append(("E003", node.lineno, "empty except block"))

        if (
            isinstance(node, ast.Raise)
            and isinstance(node.exc, ast.Call)
            and isinstance(node.exc.func, ast.Name)
            and node.exc.func.id == "Exception"
        ):
            findings.append(("E004", node.lineno, "raises bare Exception; raise a named type"))

    return findings


SMELLY = '''\
def load(path):
    try:
        return open(path).read()
    except:
        pass
    try:
        return parse(path)
    except Exception:
        pass
    raise Exception("failed")


def parse(path):
    return path
'''

CLEAN = '''\
def load(path):
    """Read a file, translating only what we can explain."""
    try:
        return open(path, encoding="utf-8").read()
    except FileNotFoundError as error:
        raise NotFoundError("the report is missing", path=str(path)) from error
    except OSError as error:
        raise StorageError("the report could not be read", path=str(path)) from error


def parse(path):
    return path
'''


def scan_report(source: str, title: str) -> list[tuple[str, int, str]]:
    findings = scan_source(source)
    print(f"\n{title}: {len(findings)} finding(s)")
    for code, line, message in findings:
        print(f"  {code}  line {line:<3} {message}")
    return findings


def main(argv: list[str]) -> int:
    if "--cli" in argv:
        index = argv.index("--cli") + 1
        return run_cli(argv[index:])

    if "--path" in argv:
        target = Path(argv[argv.index("--path") + 1])
        files = [target] if target.is_file() else sorted(target.rglob("*.py"))
        total = []
        for file in files:
            total.extend(scan_source(file.read_text(encoding="utf-8")))
        print(f"{target}: {len(total)} finding(s)")
        for code, line, message in total[:20]:
            print(f"  {code}  line {line:<4} {message}")
        return 0

    code = run_harness()

    smelly = scan_report(SMELLY, "BEFORE · loader.py")
    clean = scan_report(CLEAN, "AFTER · loader.py")

    print("\n" + "-" * 66)
    print(f"{'PASS' if len(smelly) >= 3 else 'FAIL'}   smelly loader raised {len(smelly)} finding(s)")
    print(f"{'PASS' if not clean else 'FAIL'}   clean loader raised {len(clean)} finding(s)")
    print("-" * 66)

    if code == 0 and len(smelly) >= 3 and not clean:
        print("The taxonomy, the boundary and the scanner all behaved as documented.")
        return 0

    print("Something did not behave as documented.")
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
