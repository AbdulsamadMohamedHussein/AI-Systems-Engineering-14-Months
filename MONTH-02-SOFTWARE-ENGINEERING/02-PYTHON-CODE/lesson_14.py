"""
DAY 14 — TEST DESIGN: FINDING THE CASES THAT MATTER
Four ways to choose test cases, measured against five planted defects.

The feature: turn a total of study minutes into a badge.

    examples    one hand-picked value per class — what most people write first
    boundary    each threshold minus one, exactly, plus one
    table       the same knowledge kept in data, so a new case is one line
    property    a seeded oracle over thousands of inputs, plus monotonicity

Each suite is run against the real implementation and against five mutants.
A mutant is a deliberately broken copy: if a suite fails on it, the suite
"kills" the mutant. The matrix is the whole lesson — and the property suite
is run under forty different seeds, because a random test either catches a
defect every time or only sometimes, and those are not the same thing.

Usage
    python lesson_14.py

Exit code
    0  every suite behaves as designed, and boundary plus property kill all five
    1  a suite found something the design did not predict
"""

from __future__ import annotations

import random
import sys
from collections.abc import Callable

# ---------------------------------------------------------------------------
# The code under test
# ---------------------------------------------------------------------------
TIERS = (("gold", 1500), ("silver", 500), ("bronze", 100))
BADGE_ORDER = ("none", "bronze", "silver", "gold")


def badge_for(total_minutes: int) -> str:
    """Return the badge earned by a total, or raise for a negative total."""
    if total_minutes < 0:
        raise ValueError("total minutes must not be negative")
    for name, threshold in TIERS:
        if total_minutes >= threshold:
            return name
    return "none"


def reference(total_minutes: int) -> str:
    """An independent restatement of the spec, used only as an oracle.

    Written from the requirement instead of by copying the production loop,
    so the two can disagree — which is the only reason an oracle is useful.
    """
    if total_minutes < 0:
        raise ValueError("total minutes must not be negative")
    if total_minutes >= 1500:
        return "gold"
    if total_minutes >= 500:
        return "silver"
    if total_minutes >= 100:
        return "bronze"
    return "none"


# ---------------------------------------------------------------------------
# Five mutants: each one plausible, each one broken in a different shape
# ---------------------------------------------------------------------------
def _strict_tiers(total_minutes: int) -> str:
    """M1: uses > where the spec says >=, so each threshold itself is wrong."""
    if total_minutes < 0:
        raise ValueError("total minutes must not be negative")
    for name, threshold in TIERS:
        if total_minutes > threshold:
            return name
    return "none"


def _no_guard(total_minutes: int) -> str:
    """M2: forgot the negative check, so -5 quietly earns 'none'."""
    for name, threshold in TIERS:
        if total_minutes >= threshold:
            return name
    return "none"


def _silver_short(total_minutes: int) -> str:
    """M3: silver ends at 1399 instead of 1499 — an interior band, not an edge."""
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
    """M4: treats zero as invalid, which is exactly the lower edge of the domain."""
    if total_minutes <= 0:
        raise ValueError("total minutes must be positive")
    for name, threshold in TIERS:
        if total_minutes >= threshold:
            return name
    return "none"


def _silver_gap(total_minutes: int) -> str:
    """M5: 1200-1299 falls through to bronze — far from every documented threshold."""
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


MUTANTS: list[tuple[str, str, Callable[[int], str]]] = [
    ("M1", "needs > instead of >=", _strict_tiers),
    ("M2", "no negative guard", _no_guard),
    ("M3", "silver ends at 1399", _silver_short),
    ("M4", "zero counts as invalid", _zero_rejected),
    ("M5", "1200-1299 mislabelled", _silver_gap),
]


# ---------------------------------------------------------------------------
# Test cases as probes: a probe passes silently, or raises AssertionError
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


# ---- technique 1: one example per equivalence class ------------------------
def example_suite() -> Suite:
    return [
        raises_case(-5),
        value_case(0, "none"),
        value_case(45, "none"),
        value_case(120, "bronze"),
        value_case(600, "silver"),
        value_case(2000, "gold"),
    ]


# ---- technique 2: boundary values ------------------------------------------
def boundary_suite() -> Suite:
    probes: Suite = [raises_case(-1), value_case(0, "none")]
    previous = "none"
    for name, threshold in sorted(TIERS, key=lambda tier: tier[1]):
        probes.append(value_case(threshold - 1, previous))
        probes.append(value_case(threshold, name))
        probes.append(value_case(threshold + 1, name))
        previous = name
    return probes


# ---- technique 3: the same knowledge, kept as a table ----------------------
def threshold_table() -> list[tuple[int, str | type[ValueError]]]:
    rows: list[tuple[int, str | type[ValueError]]] = [(-1, ValueError), (0, "none")]
    previous = "none"
    for name, threshold in sorted(TIERS, key=lambda tier: tier[1]):
        rows.extend([(threshold - 1, previous), (threshold, name), (threshold + 1, name)])
        previous = name
    rows.append((3000, "gold"))
    return rows


def table_suite() -> Suite:
    probes: Suite = []
    for minutes, expected in threshold_table():
        if expected is ValueError:
            probes.append(raises_case(minutes))
        else:
            probes.append(value_case(minutes, expected))
    return probes


# ---- technique 4: properties over generated inputs -------------------------
SAMPLES = 2000
SEED = 14
SEEDS = 40


def oracle_probe(seed: int = SEED, samples: int = SAMPLES) -> Probe:
    """The generator describes 'a positive number of minutes', so it never emits 0."""

    def probe(implementation: Implementation) -> None:
        generator = random.Random(seed)
        for _ in range(samples):
            minutes = generator.randint(1, 3000)
            actual = implementation(minutes)
            expected = reference(minutes)
            assert actual == expected, f"{minutes} gave {actual!r}, the oracle says {expected!r}"

    return f"oracle over {samples} samples", probe


def monotonic_probe(seed: int = SEED + 1, samples: int = SAMPLES) -> Probe:
    def probe(implementation: Implementation) -> None:
        generator = random.Random(seed)
        for _ in range(samples):
            low = generator.randint(1, 2999)
            high = low + generator.randint(0, 400)
            low_rank = BADGE_ORDER.index(implementation(low))
            high_rank = BADGE_ORDER.index(implementation(high))
            assert low_rank <= high_rank, (
                f"{low} ranks {BADGE_ORDER[low_rank]}, "
                f"but {high} ranks {BADGE_ORDER[high_rank]}"
            )

    return "a badge never falls as minutes grow", probe


def property_suite(seed: int = SEED) -> Suite:
    return [oracle_probe(seed), monotonic_probe(seed + 1)]


# ---------------------------------------------------------------------------
# Running suites, measuring reliability, shrinking a failing sample
# ---------------------------------------------------------------------------
def failures(suite: Suite, implementation: Implementation) -> list[str]:
    """Run every probe; return the messages of the ones that failed."""
    messages: list[str] = []
    for label, probe in suite:
        try:
            probe(implementation)
        except AssertionError as error:
            messages.append(f"{label}: {error}")
        except (ValueError, TypeError) as error:
            messages.append(f"{label}: raised {type(error).__name__}: {error}")
    return messages


def detection_rate(implementation: Implementation, seeds: int = SEEDS) -> tuple[int, int]:
    """How many of N different seeds catch this implementation."""
    caught = sum(1 for seed in range(seeds) if failures(property_suite(seed), implementation))
    return caught, seeds


def shrink(fails: Callable[[int], bool], value: int) -> int:
    """Halve towards zero while the value still fails, to find a smaller witness."""
    step = value // 2
    while step >= 1:
        candidate = value - step
        if candidate >= 0 and fails(candidate):
            value = candidate
        else:
            step //= 2
    return value


def first_failure(implementation: Implementation, seed: int = SEED) -> int | None:
    generator = random.Random(seed)
    for _ in range(SAMPLES):
        minutes = generator.randint(1, 3000)
        if implementation(minutes) != reference(minutes):
            return minutes
    return None


def main() -> int:
    deterministic: dict[str, Suite] = {
        "examples": example_suite(),
        "boundary": boundary_suite(),
        "table": table_suite(),
    }
    ids = [mutant_id for mutant_id, _, _ in MUTANTS]

    print("THE IMPLEMENTATION UNDER TEST\n")
    real_failures = {name: failures(suite, badge_for) for name, suite in deterministic.items()}
    real_failures["property"] = failures(property_suite(), badge_for)
    sizes = {name: len(suite) for name, suite in deterministic.items()}
    sizes["property"] = len(property_suite())

    for name, size in sizes.items():
        status = "PASS" if not real_failures[name] else "FAIL"
        print(f"  {status}  {name:<10}{size:>3} cases")
        for message in real_failures[name]:
            print(f"          {message}")

    print("\nDETERMINISTIC SUITES   (· escaped   X killed)\n")
    print(f"  {'suite':<11}{'cases':>6}   " + "   ".join(ids))
    matrix: dict[str, list[bool]] = {}
    for name, suite in deterministic.items():
        row = [bool(failures(suite, mutant)) for _, _, mutant in MUTANTS]
        matrix[name] = row
        cells = "   ".join("X" if killed else "·" for killed in row)
        print(f"  {name:<11}{len(suite):>6}   {cells}")

    print(f"\nPROPERTY SUITE RELIABILITY   ({SEEDS} seeds, {SAMPLES} samples each)\n")
    print(f"  {'mutant':<8}{'caught':>8}{'runs':>7}   detection")
    rates: dict[str, int] = {}
    for mutant_id, description, mutant in MUTANTS:
        caught, runs = detection_rate(mutant)
        rates[mutant_id] = caught
        percentage = 100 * caught / runs
        print(f"  {mutant_id:<8}{caught:>8}{runs:>7}   {percentage:>5.0f}%  {description}")

    guaranteed = [
        matrix["boundary"][index] or rates[ids[index]] == SEEDS for index in range(len(MUTANTS))
    ]

    print("\nCOST AND DETECTION\n")
    print(f"  {'suite':<11}{'cases':>6}{'killed':>8}{'of':>4}")
    for name in deterministic:
        print(f"  {name:<11}{len(deterministic[name]):>6}{sum(matrix[name]):>8}{len(MUTANTS):>4}")
    property_cases = len(property_suite()) * SEEDS
    property_killed = sum(1 for rate in rates.values() if rate > 0)
    print(f"  {'property':<11}{property_cases:>6}{property_killed:>8}{len(MUTANTS):>4}")
    print("  property cases = 2 probes × 40 seeds; it never sees M2 or M4, and M1 only sometimes")

    print("\nSHRINKING THE COUNTEREXAMPLE\n")
    witness = first_failure(_silver_gap)
    minimal = shrink(lambda candidate: _silver_gap(candidate) != reference(candidate), witness or 0)

    if witness is None:
        print("  no random sample reached the defect")
    else:
        print(f"  a random sample failed at {witness}")
        print(f"  shrunk to {minimal}")
        print(
            f"  badge_for({minimal}) should be {reference(minimal)!r}, "
            f"the mutant says {_silver_gap(minimal)!r}"
        )

    checks = [
        ("every suite passes on the real implementation", not any(real_failures.values())),
        ("examples alone miss most defects", sum(matrix["examples"]) <= 2),
        ("boundary kills the three edge mutants", all(matrix["boundary"][:4])),
        ("boundary alone misses the interior band", not matrix["boundary"][4]),
        (
            "the table detects exactly what the boundary suite detects",
            matrix["table"] == matrix["boundary"],
        ),
        ("the property generator never emits a negative", rates["M2"] == 0),
        ("the property generator never emits zero", rates["M4"] == 0),
        ("the property suite is unreliable on the threshold edge", 0 < rates["M1"] < SEEDS),
        ("the property suite is reliable on interior bands", rates["M3"] == SEEDS),
        (
            "no single suite kills all five mutants",
            all(sum(matrix[name]) < len(MUTANTS) for name in deterministic)
            and min(rates.values()) == 0,
        ),
        ("boundary plus property guarantee all five", all(guaranteed)),
        ("shrinking lands on the band's lower edge", witness is not None and minimal == 1200),
    ]

    print("\n" + "-" * 66)
    for label, ok in checks:
        print(f"{'PASS' if ok else 'FAIL'}   {label}")
    passed = sum(1 for _, ok in checks if ok)
    print(f"{passed}/{len(checks)} design checks passed")
    print("-" * 66)

    if passed == len(checks):
        print("No single technique is complete; the cheapest complete pair is small.")
        return 0

    print("A suite is not doing what this lesson claims.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
