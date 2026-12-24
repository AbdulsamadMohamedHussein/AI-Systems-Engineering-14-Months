"""
DAY 18 — TDD AND CI GATES
Red-green-refactor replayed for real, a flaky test diagnosed by ordering,
and a gate that turns the whole week into one decision.

    part 1  a TDD session: the stub is RED on all four tests, the minimal
            implementation is GREEN, the refactor stays GREEN — and an
            oracle proves the refactor changed nothing observable
    part 2  a test that passes alone and fails after its neighbour, plus a
            quarantine policy with an owner, an expiry and a budget
    part 3  gate(): unit and integration results, mutation kills, coverage
            delta, quarantine findings and new flakes, in one allow/block

Usage
    python lesson_18.py

Exit code
    0  every stage, scenario and policy check behaved as designed
    1  the TDD replay or the gate disagreed with the lesson
"""

from __future__ import annotations

import sys
from collections.abc import Callable
from dataclasses import dataclass, replace
from datetime import date, timedelta

# ---------------------------------------------------------------------------
# Part 1: the feature, written three times — stub, minimal, refactored
# ---------------------------------------------------------------------------


def goal_status_v0(minutes: int, goal: int) -> str:
    """The stub. TDD starts here so the red is real, not remembered."""
    return ""


def goal_status_v1(minutes: int, goal: int) -> str:
    """The simplest thing that makes every test pass."""
    if minutes >= goal:
        return "done"
    if minutes * 2 >= goal:
        return "on track"
    return "behind"


def goal_status_v2(minutes: int, goal: int) -> str:
    """The refactor: thresholds as data, so the next status is one line."""
    for threshold, status in ((goal, "done"), (goal / 2, "on track")):
        if minutes >= threshold:
            return status
    return "behind"


Implementation = Callable[[int, int], str]
Check = tuple[str, Callable[[Implementation], None]]


def goal_suite() -> list[Check]:
    def case(minutes: int, goal: int, expected: str) -> Check:
        def probe(implementation: Implementation) -> None:
            actual = implementation(minutes, goal)
            assert actual == expected, f"({minutes}, {goal}) gave {actual!r}, expected {expected!r}"

        return f"{minutes}/{goal} → {expected}", probe

    return [
        case(120, 100, "done"),
        case(100, 100, "done"),
        case(50, 100, "on track"),
        case(49, 100, "behind"),
    ]


def failures(suite: list[Check], implementation: Implementation) -> list[str]:
    messages: list[str] = []
    for label, probe in suite:
        try:
            probe(implementation)
        except AssertionError as error:
            messages.append(f"{label}: {error}")
    return messages


# ---------------------------------------------------------------------------
# Part 2: a flaky test, and the policy that contains it
# ---------------------------------------------------------------------------
SHARED_STATE: list[str] = []


def test_a_writes_state() -> None:
    SHARED_STATE.clear()
    SHARED_STATE.append("a")
    assert SHARED_STATE == ["a"]


def test_b_expects_empty_state() -> None:
    assert SHARED_STATE == [], f"inherited {SHARED_STATE}"


def run_order(names: list[str]) -> dict[str, str]:
    tests = {"A": test_a_writes_state, "B": test_b_expects_empty_state}
    SHARED_STATE.clear()
    outcomes: dict[str, str] = {}
    for name in names:
        try:
            tests[name]()
            outcomes[name] = "PASS"
        except AssertionError:
            outcomes[name] = "FAIL"
    return outcomes


MAX_QUARANTINE_DAYS = 7
MAX_QUARANTINED = 2


@dataclass(frozen=True)
class Quarantine:
    test: str
    owner: str
    entered: date


def quarantine_findings(entries: list[Quarantine], today: date) -> list[str]:
    """A quarantine is a debt with an owner and an expiry, not a hiding place."""
    findings: list[str] = []
    if len(entries) > MAX_QUARANTINED:
        findings.append(f"{len(entries)} tests quarantined; the budget is {MAX_QUARANTINED}")
    for entry in entries:
        age = (today - entry.entered).days
        if age > MAX_QUARANTINE_DAYS:
            findings.append(f"{entry.test}: quarantined {age} days ago by {entry.owner}; fix or delete it")
    return findings


# ---------------------------------------------------------------------------
# Part 3: the gate — the whole week, reduced to reasons to block
# ---------------------------------------------------------------------------
@dataclass(frozen=True)
class Report:
    unit_failures: int = 0
    integration_failures: int = 0
    mutants_killed: int = 4
    mutants_total: int = 5
    coverage_delta: float = 0.0
    quarantine: tuple[str, ...] = ()
    new_flaky: tuple[str, ...] = ()


def gate(report: Report) -> list[str]:
    """Return the reasons to block. Empty means merge."""
    reasons: list[str] = []
    if report.unit_failures:
        reasons.append(f"{report.unit_failures} unit test(s) failing")
    if report.integration_failures:
        reasons.append(f"{report.integration_failures} integration test(s) failing")
    if report.mutants_killed < 4:
        reasons.append(f"mutation detection dropped to {report.mutants_killed}/{report.mutants_total}")
    if report.coverage_delta < 0:
        reasons.append(f"coverage decreased by {-report.coverage_delta:.1f}%; the ratchet only turns one way")
    reasons.extend(report.quarantine)
    if report.new_flaky:
        reasons.append(f"{len(report.new_flaky)} new flaky test(s); quarantine with an owner or fix now")
    return reasons


def gate_scenarios() -> list[tuple[str, Report, str | None]]:
    """(scenario, report, expected substring of the block reason; None = allowed)."""
    clean = Report()
    return [
        ("a clean change", clean, None),
        ("a red unit test", replace(clean, unit_failures=1), "unit"),
        ("a red integration test", replace(clean, integration_failures=2), "integration"),
        ("weaker mutation detection", replace(clean, mutants_killed=3), "mutation"),
        ("coverage went backwards", replace(clean, coverage_delta=-0.4), "ratchet"),
        ("an expired quarantine", replace(clean, quarantine=("B: quarantined 9 days ago",)), "quarantined"),
        ("a new flaky test", replace(clean, new_flaky=("test_b",)), "flaky"),
        ("coverage improved", replace(clean, coverage_delta=1.2), None),
    ]


def main() -> int:
    suite = goal_suite()

    print("RED → GREEN → REFACTOR\n")
    print(f"  {'stage':<22}{'failing':>9}   note")
    stages = [
        ("v0 stub", goal_status_v0, "the red must be real"),
        ("v1 minimal", goal_status_v1, "the simplest thing that passes"),
        ("v2 thresholds", goal_status_v2, "same tests, same behaviour"),
    ]
    stage_failures: dict[str, list[str]] = {}
    for name, implementation, note in stages:
        stage_failures[name] = failures(suite, implementation)
        print(f"  {name:<22}{len(stage_failures[name]):>4}/4   {note}")

    print("\n  the red run, in full (this is the part people skip):")
    for message in stage_failures["v0 stub"]:
        print(f"    {message}")

    agreements = sum(
        1 for minutes in range(0, 201, 7) if goal_status_v1(minutes, 100) == goal_status_v2(minutes, 100)
    )
    samples = len(range(0, 201, 7))
    print(f"\n  oracle: v1 and v2 agree on {agreements}/{samples} sampled inputs")

    print("\nFLAKY BY ORDER, NOT BY LUCK\n")
    alone = run_order(["B"])
    together = run_order(["A", "B"])
    print(f"  B alone:      {alone['B']}")
    print(f"  A then B:     {together['B']}  (B inherited state from A)")
    print("  diagnosis: shared module state. re-running until green would hide this.")

    today = date(2026, 12, 25)
    fresh = [Quarantine("test_b", "sam", today - timedelta(days=2))]
    expired = [Quarantine("test_b", "sam", today - timedelta(days=9))]
    crowded = [Quarantine(f"test_{index}", "sam", today) for index in range(3)]
    policy_results = {
        "a fresh quarantine is allowed": quarantine_findings(fresh, today) == [],
        "an expired quarantine is named": any("9 days" in finding for finding in quarantine_findings(expired, today)),
        "the budget is enforced": any("budget" in finding for finding in quarantine_findings(crowded, today)),
    }
    print("\nQUARANTINE POLICY\n")
    print(f"  owner + expiry ({MAX_QUARANTINE_DAYS} days) + budget ({MAX_QUARANTINED} tests)\n")
    for label, ok in policy_results.items():
        print(f"  {'PASS' if ok else 'FAIL'}  {label}")

    print("\nTHE GATE\n")
    gate_results: list[tuple[str, bool, bool]] = []
    for scenario, report, expected in gate_scenarios():
        reasons = gate(report)
        allowed = not reasons
        behaved = (expected is None and allowed) or (
            expected is not None and any(expected in reason for reason in reasons)
        )
        gate_results.append((scenario, allowed, behaved))
        verdict = "ALLOW" if allowed else "BLOCK"
        detail = reasons[0] if reasons else "every check green"
        print(f"  {verdict}  {scenario:<28}{detail}")

    checks = [
        ("the stub is red on every test", len(stage_failures["v0 stub"]) == 4),
        ("the minimal implementation is green", not stage_failures["v1 minimal"]),
        ("the refactor is green on the same tests", not stage_failures["v2 thresholds"]),
        ("the oracle confirms the refactor", agreements == samples),
        ("B passes alone", alone["B"] == "PASS"),
        ("B fails after A", together["B"] == "FAIL"),
        ("the quarantine policy behaves", all(policy_results.values())),
        ("every gate scenario behaves", all(behaved for _, _, behaved in gate_results)),
    ]

    print("\n" + "-" * 66)
    for label, ok in checks:
        print(f"{'PASS' if ok else 'FAIL'}   {label}")
    passed = sum(1 for _, ok in checks if ok)
    print(f"{passed}/{len(checks)} design checks passed")
    print("-" * 66)

    if passed == len(checks):
        print("Write the red test, earn the green, keep it green — and let the gate say no.")
        return 0

    print("The TDD replay or the gate disagrees with this lesson.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
