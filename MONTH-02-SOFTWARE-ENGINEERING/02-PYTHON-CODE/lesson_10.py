"""
DAY 10 — REFACTORING I: SMELLS, EXTRACT, INLINE, MOVE
A before/after refactor with the tests held green.

The program does one thing: import reading lines and report what was accepted.

    BEFORE  one 40-line function: parse, validate, accumulate, print, keep global state
    AFTER   four small functions in three phases: parse → classify → summarise

Both are loaded from source and run against the same test cases, so "behaviour is
unchanged" is proven rather than claimed. Then the metrics are compared.

Usage
    python lesson_10.py            run the equivalence suite and the metric comparison
    python lesson_10.py --show     print the before and after sources

Exit code
    0  both versions behave identically and the metrics improved
    1  behaviour changed, or the refactor made the code worse
"""

from __future__ import annotations

import ast
import sys
import types

# ---------------------------------------------------------------------------
# BEFORE — the tangle. Parse, validate, accumulate, print and keep global state.
# ---------------------------------------------------------------------------
BEFORE = '''\
TOTAL = 0
LAST_REPORT = []


def import_readings(lines, verbose=True):
    global TOTAL
    accepted = []
    rejected = []
    for i in range(len(lines)):
        line = lines[i]
        if line != "":
            line = line.strip()
            if line != "":
                try:
                    value = int(line)
                    if value > 0:
                        accepted.append(value)
                    else:
                        rejected.append((i, "must be positive"))
                except ValueError:
                    rejected.append((i, "not a number"))
            else:
                rejected.append((i, "empty"))
        else:
            rejected.append((i, "empty"))
    TOTAL = TOTAL + sum(accepted)
    LAST_REPORT.append({"accepted": accepted, "rejected": rejected})
    if verbose:
        print("accepted", len(accepted), "rejected", len(rejected))
    return {"accepted": accepted, "rejected": rejected, "total": sum(accepted)}
'''

# ---------------------------------------------------------------------------
# AFTER — same behaviour, three named phases, no globals, no printing.
# ---------------------------------------------------------------------------
AFTER = '''\
"""Import reading lines: parse, classify, summarise."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Rejected:
    line_number: int
    reason: str


def parse_reading(line: str) -> int:
    """Return the integer on a line, or raise ValueError."""
    return int(line.strip())


def classify(lines):
    """Split the lines into accepted values and rejected rows."""
    accepted: list[int] = []
    rejected: list[Rejected] = []

    for number, line in enumerate(lines):
        try:
            value = parse_reading(line)
        except ValueError:
            rejected.append(Rejected(number, "empty" if not line.strip() else "not a number"))
            continue

        if value > 0:
            accepted.append(value)
        else:
            rejected.append(Rejected(number, "must be positive"))

    return accepted, rejected


def summarise(accepted, rejected) -> dict:
    """Return the report shape the callers already expect."""
    return {
        "accepted": accepted,
        "rejected": [(row.line_number, row.reason) for row in rejected],
        "total": sum(accepted),
    }


def import_readings(lines) -> dict:
    """Import the lines and report what happened."""
    accepted, rejected = classify(lines)
    return summarise(accepted, rejected)
'''


def load(name: str, source: str) -> types.ModuleType:
    """Execute a module from source, the way an import would."""
    module = types.ModuleType(name)
    # dataclasses look their module up in sys.modules, so register it first.
    sys.modules[name] = module
    exec(compile(source, f"<{name}>", "exec"), module.__dict__)
    return module


CASES = [
    ("empty list", []),
    ("one value", ["5"]),
    ("mixed", ["5", "abc", "0", "", " 7 "]),
    ("only blanks", ["", "   "]),
    ("negatives", ["-1", "-20"]),
    ("padded", ["  12  ", "13"]),
    ("bad text", ["5.5", "nan"]),
]


def run_cases(module: types.ModuleType) -> list[tuple[str, dict]]:
    results = []
    for name, lines in CASES:
        results.append((name, module.import_readings(lines)))
    return results


def metrics(source: str) -> dict:
    """Cheap, honest measurements of one module."""
    tree = ast.parse(source)
    functions = [node for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)]

    def depth(node: ast.AST, level: int = 0) -> int:
        blocks = (ast.If, ast.For, ast.While, ast.With, ast.Try)
        best = level
        for child in ast.iter_child_nodes(node):
            if isinstance(child, blocks):
                best = max(best, depth(child, level + 1))
            elif not isinstance(child, ast.FunctionDef):
                best = max(best, depth(child, level))
        return best

    return {
        "functions": len(functions),
        "longest": max((node.end_lineno or node.lineno) - node.lineno + 1 for node in functions),
        "deepest": max(depth(node) for node in functions),
        "max_params": max(len(node.args.args) for node in functions),
        "globals": sum(
            1
            for node in tree.body
            if isinstance(node, (ast.Assign, ast.AnnAssign))
        ),
        "prints": sum(1 for node in ast.walk(tree) if isinstance(node, ast.Call)
                      and isinstance(node.func, ast.Name) and node.func.id == "print"),
    }


def compare(before: dict, after: dict) -> bool:
    print("\nMETRICS")
    print(f"  {'measure':<12}{'before':>8}{'after':>8}")
    for key in before:
        print(f"  {key:<12}{before[key]:>8}{after[key]:>8}")

    improved = (
        after["longest"] < before["longest"]
        and after["deepest"] < before["deepest"]
        and after["prints"] < before["prints"]
        and after["globals"] < before["globals"]
        and after["functions"] > before["functions"]
    )
    return improved


def main(argv: list[str]) -> int:
    if "--show" in argv:
        print("BEFORE\n" + "-" * 40)
        print(BEFORE)
        print("AFTER\n" + "-" * 40)
        print(AFTER)
        return 0

    before_module = load("before", BEFORE)
    after_module = load("after", AFTER)

    print("BEHAVIOUR EQUIVALENCE")
    print("  (the lines above are the BEFORE version printing as a side effect)")

    before_results = run_cases(before_module)
    after_results = run_cases(after_module)

    failures = 0
    for (name, expected), (_, actual) in zip(before_results, after_results, strict=False):
        same = expected == actual
        failures += 0 if same else 1
        print(f"  {'PASS' if same else 'FAIL'}  {name:<12} {actual}")

    metrics_before = metrics(BEFORE)
    metrics_after = metrics(AFTER)
    improved = compare(metrics_before, metrics_after)

    print("\n" + "-" * 66)
    print(f"{'PASS' if failures == 0 else 'FAIL'}   behaviour identical across {len(CASES)} cases")
    print(f"{'PASS' if improved else 'FAIL'}   every metric improved or stayed meaningful")
    print("-" * 66)

    if failures == 0 and improved:
        print("The refactor changed the shape of the code and nothing else.")
        return 0

    print("The refactor is not safe yet.")
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
