"""
DAY 17 — COVERAGE THAT MEANS SOMETHING
Line and branch coverage, measured here with sys.settrace and dis — no
coverage.py needed — and then compared against mutation detection.

Two exhibits:

    1. three suites with IDENTICAL 100% line and branch coverage, killing
       0, 2 and 4 of the five Day 14 mutants. Coverage cannot rank them.
    2. one test with 100% line coverage and 50% branch coverage. The
       missing arc is a precise statement of which test is absent, and
       adding it kills the surviving mutant.

Usage
    python lesson_17.py

Exit code
    0  both exhibits measured what this lesson claims
    1  a measurement disagreed with the lesson
"""

from __future__ import annotations

import ast
import contextlib
import dis
import inspect
import sys
import textwrap
from collections.abc import Callable

# ---------------------------------------------------------------------------
# The code under test: an if-chain, so every branch outcome is observable
# ---------------------------------------------------------------------------


def badge_for(total_minutes: int) -> str:
    if total_minutes < 0:
        raise ValueError("total minutes must not be negative")
    if total_minutes >= 1500:
        return "gold"
    if total_minutes >= 500:
        return "silver"
    if total_minutes >= 100:
        return "bronze"
    return "none"


def ensure_non_negative(minutes: int) -> int:
    if minutes < 0:
        minutes = 0
    return minutes


def ensure_non_negative_doubled(minutes: int) -> int:
    """A mutant: correct for negatives, wrong for every valid positive input."""
    if minutes < 0:
        minutes = 0
    return minutes * 2


# ---- the five mutants from Day 14, restated over the if-chain --------------
def _strict_tiers(total_minutes: int) -> str:
    if total_minutes < 0:
        raise ValueError("total minutes must not be negative")
    if total_minutes > 1500:
        return "gold"
    if total_minutes > 500:
        return "silver"
    if total_minutes > 100:
        return "bronze"
    return "none"


def _no_guard(total_minutes: int) -> str:
    if total_minutes >= 1500:
        return "gold"
    if total_minutes >= 500:
        return "silver"
    if total_minutes >= 100:
        return "bronze"
    return "none"


def _silver_short(total_minutes: int) -> str:
    if total_minutes < 0:
        raise ValueError("total minutes must not be negative")
    if total_minutes >= 1500:
        return "gold"
    if 500 <= total_minutes <= 1399:
        return "silver"
    if total_minutes >= 100:
        return "bronze"
    return "none"


def _zero_rejected(total_minutes: int) -> str:
    if total_minutes <= 0:
        raise ValueError("total minutes must be positive")
    if total_minutes >= 1500:
        return "gold"
    if total_minutes >= 500:
        return "silver"
    if total_minutes >= 100:
        return "bronze"
    return "none"


def _silver_gap(total_minutes: int) -> str:
    if total_minutes < 0:
        raise ValueError("total minutes must not be negative")
    if total_minutes >= 1500:
        return "gold"
    if 1200 <= total_minutes <= 1299:
        return "bronze"
    if total_minutes >= 500:
        return "silver"
    if total_minutes >= 100:
        return "bronze"
    return "none"


MUTANTS: list[tuple[str, Callable[[int], str]]] = [
    ("M1", _strict_tiers),
    ("M2", _no_guard),
    ("M3", _silver_short),
    ("M4", _zero_rejected),
    ("M5", _silver_gap),
]


# ---------------------------------------------------------------------------
# Probes: a check passes silently or raises AssertionError
# ---------------------------------------------------------------------------
Implementation = Callable[[int], str]
Probe = tuple[str, Callable[[Implementation], None]]
Suite = list[Probe]


def value_case(minutes: int, expected: str) -> Probe:
    def probe(implementation: Implementation) -> None:
        actual = implementation(minutes)
        assert actual == expected, f"{minutes} gave {actual!r}, expected {expected!r}"

    return f"{minutes} → {expected}", probe


def raises_case(minutes: int) -> Probe:
    def probe(implementation: Implementation) -> None:
        try:
            actual = implementation(minutes)
        except ValueError:
            return
        raise AssertionError(f"{minutes} gave {actual!r}, expected a ValueError")

    return f"{minutes} → ValueError", probe


def theatre_case(minutes: int) -> Probe:
    """Calls the code, catches everything plausible, asserts nothing."""

    def probe(implementation: Implementation) -> None:
        with contextlib.suppress(ValueError):
            implementation(minutes)

    return f"{minutes} → (no assertion)", probe


def example_suite() -> Suite:
    return [
        raises_case(-5),
        value_case(0, "none"),
        value_case(45, "none"),
        value_case(120, "bronze"),
        value_case(600, "silver"),
        value_case(2000, "gold"),
    ]


def boundary_suite() -> Suite:
    return [
        raises_case(-1),
        value_case(0, "none"),
        value_case(99, "none"),
        value_case(100, "bronze"),
        value_case(101, "bronze"),
        value_case(499, "bronze"),
        value_case(500, "silver"),
        value_case(501, "silver"),
        value_case(1499, "silver"),
        value_case(1500, "gold"),
        value_case(1501, "gold"),
    ]


def theatre_suite() -> Suite:
    return [theatre_case(minutes) for minutes in (-5, 0, 45, 99, 100, 120, 500, 600, 1500, 2000)]


def failures(suite: Suite, implementation: Implementation) -> list[str]:
    messages: list[str] = []
    for label, probe in suite:
        try:
            probe(implementation)
        except AssertionError as error:
            messages.append(f"{label}: {error}")
        except (ValueError, TypeError) as error:
            messages.append(f"{label}: raised {type(error).__name__}")
    return messages


# ---------------------------------------------------------------------------
# Measuring coverage: executed lines and arcs via sys.settrace,
# executable lines via dis, branch outcomes via ast
# ---------------------------------------------------------------------------
class Recorder:
    def __init__(self, names: set[str]):
        self.names = names
        self.lines: set[int] = set()
        self.arcs: set[tuple[int, int]] = set()
        self.previous: dict[object, int | None] = {}

    def trace(self, frame, event, arg):
        code = frame.f_code
        if code.co_name not in self.names:
            return None
        if event == "call":
            self.previous[code] = None
        elif event == "line":
            previous = self.previous.get(code)
            if previous is not None:
                self.arcs.add((previous, frame.f_lineno))
            self.previous[code] = frame.f_lineno
            self.lines.add(frame.f_lineno)
        return self.trace


def executable_lines(function) -> set[int]:
    code = function.__code__
    return {
        line
        for _, line in dis.findlinestarts(code)
        if line is not None and line != code.co_firstlineno
    }


def branch_outcomes(function) -> list[tuple[int, int]]:
    """Every (if line, target line) outcome the function can take."""
    tree = ast.parse(textwrap.dedent(inspect.getsource(function)))
    base = function.__code__.co_firstlineno - 1
    outcomes: list[tuple[int, int]] = []

    def visit(body: list[ast.stmt]) -> None:
        for index, node in enumerate(body):
            if isinstance(node, ast.If):
                outcomes.append((node.lineno + base, node.body[0].lineno + base))
                if node.orelse:
                    outcomes.append((node.lineno + base, node.orelse[0].lineno + base))
                elif index + 1 < len(body):
                    outcomes.append((node.lineno + base, body[index + 1].lineno + base))
                visit(node.body)
                visit(node.orelse)
            else:
                for field in ("body", "orelse"):
                    child = getattr(node, field, None)
                    if isinstance(child, list):
                        visit(child)

    visit(tree.body)
    return outcomes


def measure(suite: Suite, targets: list) -> tuple[int, int, Recorder]:
    recorder = Recorder({function.__name__ for function in targets})
    sys.settrace(recorder.trace)
    try:
        failures(suite, targets[0])
    finally:
        sys.settrace(None)

    executable = set().union(*(executable_lines(function) for function in targets))
    outcomes = {outcome for function in targets for outcome in branch_outcomes(function)}
    covered_lines = len(executable & recorder.lines)
    covered_outcomes = sum(1 for outcome in outcomes if outcome in recorder.arcs)
    line_pct = round(100 * covered_lines / len(executable))
    branch_pct = round(100 * covered_outcomes / len(outcomes))
    return line_pct, branch_pct, recorder


def main() -> int:
    print("EXHIBIT 1 — THREE SUITES, IDENTICAL COVERAGE\n")
    print(f"  {'suite':<11}{'tests':>6}{'lines':>8}{'branches':>10}{'killed':>9}")

    exhibit1: dict[str, tuple[int, int, int]] = {}
    for name, suite in (("theatre", theatre_suite()), ("examples", example_suite()), ("boundary", boundary_suite())):
        line_pct, branch_pct, _ = measure(suite, [badge_for])
        killed = sum(1 for _, mutant in MUTANTS if failures(suite, mutant))
        exhibit1[name] = (line_pct, branch_pct, killed)
        print(f"  {name:<11}{len(suite):>6}{line_pct:>7}%{branch_pct:>9}%{killed:>6}/5")

    print("\n  coverage cannot rank these suites. mutation testing can.")

    print("\nEXHIBIT 2 — THE MISSING ARC IS A TODO LIST\n")

    negative_only: Suite = [
        ("negative becomes zero", lambda impl: _assert_equal(impl(-5), 0)),
    ]
    with_positive: Suite = [
        *negative_only,
        ("a positive passes through", lambda impl: _assert_equal(impl(30), 30)),
    ]

    before = measure(negative_only, [ensure_non_negative])
    after = measure(with_positive, [ensure_non_negative])
    killed_before = bool(failures(negative_only, ensure_non_negative_doubled))
    killed_after = bool(failures(with_positive, ensure_non_negative_doubled))

    missing = {
        outcome
        for outcome in branch_outcomes(ensure_non_negative)
        if outcome not in before[2].arcs
    }

    print(f"  {'suite':<20}{'lines':>8}{'branches':>10}   doubled-positive mutant")
    print(f"  {'negative only':<20}{before[0]:>7}%{before[1]:>9}%   {'killed' if killed_before else 'survives'}")
    print(f"  {'plus one positive':<20}{after[0]:>7}%{after[1]:>9}%   {'killed' if killed_after else 'survives'}")
    for source, target in sorted(missing):
        print(f"\n  missing arc: line {source} never continued to line {target}")
        print("  reading it: a non-negative input was never passed in")

    checks = [
        ("all three suites reach 100% line coverage", all(entry[0] == 100 for entry in exhibit1.values())),
        ("all three suites reach 100% branch coverage", all(entry[1] == 100 for entry in exhibit1.values())),
        ("theatre kills nothing", exhibit1["theatre"][2] == 0),
        ("examples kill two mutants", exhibit1["examples"][2] == 2),
        ("boundary kills four mutants", exhibit1["boundary"][2] == 4),
        ("negative-only has full line coverage", before[0] == 100),
        ("negative-only has half the branch outcomes", before[1] == 50),
        ("the mutant survives 100% line coverage", not killed_before),
        ("one more test completes the branches", after[1] == 100),
        ("and kills the mutant", killed_after),
        ("exactly one arc was missing", len(missing) == 1),
    ]

    print("\n" + "-" * 66)
    for label, ok in checks:
        print(f"{'PASS' if ok else 'FAIL'}   {label}")
    passed = sum(1 for _, ok in checks if ok)
    print(f"{passed}/{len(checks)} measurement checks passed")
    print("-" * 66)

    if passed == len(checks):
        print("Coverage is a list of unexplored paths, not a score.")
        return 0

    print("A measurement disagrees with this lesson.")
    return 1


def _assert_equal(actual, expected) -> None:
    assert actual == expected, f"{actual!r} != {expected!r}"


if __name__ == "__main__":
    sys.exit(main())
