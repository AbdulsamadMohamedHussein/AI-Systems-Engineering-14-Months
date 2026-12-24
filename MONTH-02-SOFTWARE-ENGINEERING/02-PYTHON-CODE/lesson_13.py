"""
DAY 13 — TESTING STRATEGY: UNIT, INTEGRATION, CONTRACT, END-TO-END
One feature, four levels, measured instead of argued about.

The feature: log study sessions and total them.

    unit         pure functions and a service with a fake repository
    integration  the same repository against real SQLite
    contract     one suite run against every repository implementation
    end-to-end   the CLI, a real database file, real exit codes

Usage
    python lesson_13.py

Exit code
    0  every level passed and the pyramid has the right shape
    1  a test failed, or the shape is inverted
"""

from __future__ import annotations

import io
import sqlite3
import sys
import tempfile
import time
from contextlib import redirect_stdout
from pathlib import Path
from typing import Protocol


# ---------------------------------------------------------------------------
# The code under test
# ---------------------------------------------------------------------------
class ValidationError(Exception):
    def __init__(self, message: str):
        super().__init__(message)
        self.message = message


def parse_minutes(text: str) -> int:
    """Turn user input into minutes, or raise ValidationError."""
    stripped = text.strip()
    if not stripped:
        raise ValidationError("minutes is empty")
    if not stripped.isdigit():
        raise ValidationError("minutes must be a whole number")
    value = int(stripped)
    if value <= 0:
        raise ValidationError("minutes must be greater than zero")
    return value


def total_minutes(sessions: list[int]) -> int:
    """Sum the logged sessions."""
    return sum(sessions)


class SessionRepository(Protocol):
    def add(self, minutes: int) -> None: ...

    def all(self) -> list[int]: ...


class MemoryRepository:
    def __init__(self):
        self.sessions: list[int] = []

    def add(self, minutes: int) -> None:
        self.sessions.append(minutes)

    def all(self) -> list[int]:
        return list(self.sessions)


class SqliteRepository:
    """The same contract, backed by real SQL."""

    def __init__(self, connection: sqlite3.Connection):
        self.connection = connection
        self.connection.execute("CREATE TABLE IF NOT EXISTS sessions (minutes INTEGER NOT NULL)")
        self.connection.commit()

    def add(self, minutes: int) -> None:
        self.connection.execute("INSERT INTO sessions (minutes) VALUES (?)", (minutes,))
        self.connection.commit()

    def all(self) -> list[int]:
        rows = self.connection.execute("SELECT minutes FROM sessions ORDER BY rowid").fetchall()
        return [row[0] for row in rows]


def log_session(text: str, repo: SessionRepository) -> int:
    """Service: validate, store, return the new total."""
    minutes = parse_minutes(text)
    repo.add(minutes)
    return total_minutes(repo.all())


def cli(args: list[str], repo: SessionRepository) -> int:
    if not args:
        print("usage: log <minutes>")
        return 2
    try:
        total = log_session(args[0], repo)
    except ValidationError as error:
        print(f"invalid input: {error.message}")
        return 2
    print(f"logged; total {total} minutes")
    return 0


# ---------------------------------------------------------------------------
# A tiny runner: every check is a named function, grouped by level
# ---------------------------------------------------------------------------
CHECKS: list[tuple[str, str, callable]] = []


def check(level: str, name: str):
    def register(function):
        CHECKS.append((level, name, function))
        return function

    return register


def raises(error_type, function, *args) -> bool:
    try:
        function(*args)
    except error_type:
        return True
    return False


# ---- unit: pure functions ---------------------------------------------------
@check("unit", "parse trims and converts")
def _():
    assert parse_minutes("  45 ") == 45


@check("unit", "parse rejects empty")
def _():
    assert raises(ValidationError, parse_minutes, "   ")


@check("unit", "parse rejects text")
def _():
    assert raises(ValidationError, parse_minutes, "forty five")


@check("unit", "parse rejects zero")
def _():
    assert raises(ValidationError, parse_minutes, "0")


@check("unit", "parse rejects negative")
def _():
    assert raises(ValidationError, parse_minutes, "-5")


@check("unit", "total of empty is zero")
def _():
    assert total_minutes([]) == 0


@check("unit", "total adds")
def _():
    assert total_minutes([30, 40, 5]) == 75


@check("unit", "service stores and returns the total")
def _():
    repo = MemoryRepository()
    assert log_session("30", repo) == 30
    assert log_session("15", repo) == 45


@check("unit", "service leaves the repository untouched on bad input")
def _():
    repo = MemoryRepository()
    assert raises(ValidationError, log_session, "abc", repo)
    assert repo.all() == []


# ---- integration: real SQL --------------------------------------------------
@check("integration", "sqlite stores a row")
def _():
    repo = SqliteRepository(sqlite3.connect(":memory:"))
    repo.add(30)
    assert repo.all() == [30]


@check("integration", "sqlite keeps insertion order")
def _():
    repo = SqliteRepository(sqlite3.connect(":memory:"))
    for minutes in (30, 15, 45):
        repo.add(minutes)
    assert repo.all() == [30, 15, 45]


@check("integration", "sqlite survives a new repository over the same file")
def _():
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "sessions.db"
        first = SqliteRepository(sqlite3.connect(path))
        first.add(25)
        first.connection.close()

        second = SqliteRepository(sqlite3.connect(path))
        assert second.all() == [25]
        second.connection.close()


@check("integration", "sqlite totals across many rows")
def _():
    repo = SqliteRepository(sqlite3.connect(":memory:"))
    for minutes in (10, 20, 30, 40):
        repo.add(minutes)
    assert total_minutes(repo.all()) == 100


# ---- contract: one suite, every implementation ------------------------------
def contract_checks(factory, label: str) -> list[tuple[str, str, callable]]:
    """The repository contract: any implementation must satisfy all of these."""

    def empty():
        assert factory().all() == []

    def one_added():
        repo = factory()
        repo.add(30)
        assert repo.all() == [30]

    def order_preserved():
        repo = factory()
        for minutes in (30, 15, 45):
            repo.add(minutes)
        assert repo.all() == [30, 15, 45]

    def returns_a_copy():
        repo = factory()
        repo.add(30)
        snapshot = repo.all()
        snapshot.append(999)
        assert repo.all() == [30], "all() must not hand out internal state"

    return [
        ("contract", f"{label}: starts empty", empty),
        ("contract", f"{label}: stores one session", one_added),
        ("contract", f"{label}: preserves order", order_preserved),
        ("contract", f"{label}: returns a copy", returns_a_copy),
    ]


def sqlite_factory():
    return SqliteRepository(sqlite3.connect(":memory:"))


# ---- end-to-end: the CLI, a real file, real exit codes ----------------------
@check("e2e", "cli logs and prints the total")
def _():
    with tempfile.TemporaryDirectory() as folder:
        connection = sqlite3.connect(Path(folder) / "e2e.db")
        repo = SqliteRepository(connection)
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            code = cli(["30"], repo)
        connection.close()
        assert code == 0
        assert buffer.getvalue().strip() == "logged; total 30 minutes"


@check("e2e", "cli rejects text with exit 2")
def _():
    repo = MemoryRepository()
    buffer = io.StringIO()
    with redirect_stdout(buffer):
        code = cli(["abc"], repo)
    assert code == 2
    assert "invalid input" in buffer.getvalue()


@check("e2e", "cli usage error with no arguments")
def _():
    buffer = io.StringIO()
    with redirect_stdout(buffer):
        code = cli([], MemoryRepository())
    assert code == 2
    assert "usage" in buffer.getvalue()


@check("e2e", "cli persists across two process-like runs")
def _():
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "twice.db"
        for minutes in ("20", "25"):
            connection = sqlite3.connect(path)
            repo = SqliteRepository(connection)
            with redirect_stdout(io.StringIO()):
                cli([minutes], repo)
            connection.close()

        final = SqliteRepository(sqlite3.connect(path))
        assert total_minutes(final.all()) == 45
        final.connection.close()


def main() -> int:
    all_checks = [*CHECKS, *contract_checks(MemoryRepository, "memory"),
                  *contract_checks(sqlite_factory, "sqlite")]

    counts: dict[str, int] = {}
    durations: dict[str, float] = {}
    failures = 0

    print("RUNNING\n")
    for level, name, function in all_checks:
        started = time.perf_counter()
        try:
            function()
            ok = True
        except AssertionError as error:
            ok = False
            message = str(error) or "assertion failed"
        elapsed = time.perf_counter() - started

        counts[level] = counts.get(level, 0) + (1 if ok else 0)
        durations[level] = durations.get(level, 0.0) + elapsed
        if ok:
            print(f"  PASS  {level:<12}{name}")
        else:
            failures += 1
            print(f"  FAIL  {level:<12}{name}  →  {message}")

    print("\nTHE PYRAMID, MEASURED")
    print(f"  {'level':<14}{'checks':>7}{'time (ms)':>12}")
    for level in ("unit", "contract", "integration", "e2e"):
        print(f"  {level:<14}{counts.get(level, 0):>7}{durations.get(level, 0.0) * 1000:>12.1f}")

    unit = counts.get("unit", 0)
    contract = counts.get("contract", 0)
    integration = counts.get("integration", 0)
    e2e = counts.get("e2e", 0)

    shaped = unit >= contract and integration >= e2e and unit > e2e
    fastest = durations.get("unit", 1.0) < durations.get("e2e", 0.0) + 0.001

    print("\n" + "-" * 66)
    print(f"{'PASS' if failures == 0 else 'FAIL'}   {len(all_checks) - failures}/{len(all_checks)} checks passed")
    print(f"{'PASS' if shaped else 'FAIL'}   shape: unit {unit} ≥ contract {contract}, integration {integration} ≥ e2e {e2e}")
    print(f"{'PASS' if fastest else 'FAIL'}   unit checks are the cheapest per assertion")
    print("-" * 66)

    if failures == 0 and shaped:
        print("Every level did its own job, and the cheap levels carry the weight.")
        return 0

    print("The strategy is not sound yet.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
