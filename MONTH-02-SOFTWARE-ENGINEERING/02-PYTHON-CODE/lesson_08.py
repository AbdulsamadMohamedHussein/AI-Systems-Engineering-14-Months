"""
DAY 08 — FUNCTION DESIGN: SIZE, COHESION AND ARGUMENTS
A signature analyser. Where Day 07 looked at function bodies, this looks at the
contract each function publishes to its callers.

    S001 five or more positional parameters      -> parameter object
    S002 the same three names in three functions -> a missing type
    S003 boolean default parameter              -> two functions
    S004 returns a value and also acts          -> command/query mixed
    S005 get_/find_ that can fall through to None -> ambiguous "not found"
    S006 a parameter reassigned inside the body  -> surprising to the caller
    S007 module functions share no vocabulary    -> low cohesion
    S008 mutable default argument               -> shared state between calls
    S009 *args/**kwargs in a public signature   -> contract too vague

Usage
    python lesson_08.py                     scan the built-in before/after modules
    python lesson_08.py --path FILE_OR_DIR  scan your own code

Exit code
    0  the analyser separated the bloated signatures from the clean ones
    1  something did not behave as expected
"""

from __future__ import annotations

import ast
import sys
from pathlib import Path

MAX_POSITIONAL = 4
CLUSTER_SIZE = 3
CLUSTER_FUNCTIONS = 3
VALUE_PREFIXES = ("get_", "find_", "lookup_", "load_", "compute_", "total_")
ACTIONS = ("send", "write", "save", "print", "delete", "publish")


def analyse_module(text: str) -> list[tuple[str, str, int, str]]:
    tree = ast.parse(text)
    findings: list[tuple[str, str, int, str]] = []
    functions = [
        node for node in ast.walk(tree) if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
    ]

    signatures: list[tuple[str, set[str], int]] = []

    for node in functions:
        positional = [arg for arg in node.args.args if arg.arg not in ("self", "cls")]
        names = {arg.arg for arg in positional}
        signatures.append((node.name, names, node.lineno))

        if len(positional) > MAX_POSITIONAL:
            findings.append(
                ("S001", "warn", node.lineno, f"{node.name}() takes {len(positional)} positional parameters")
            )

        defaults = list(
            zip(
                node.args.args[len(node.args.args) - len(node.args.defaults):],
                node.args.defaults,
                strict=True,
            )
        )
        for arg, default in defaults:
            if isinstance(default, ast.Constant) and isinstance(default.value, bool):
                findings.append(("S003", "warn", node.lineno, f"{node.name}() flag parameter {arg.arg!r}"))
            if isinstance(default, (ast.List, ast.Dict, ast.Set)):
                findings.append(("S008", "warn", node.lineno, f"{node.name}() has a mutable default for {arg.arg!r}"))

        if node.name.startswith("_") and not node.name.startswith("__"):
            continue
        if node.args.vararg or node.args.kwarg:
            findings.append(("S009", "warn", node.lineno, f"{node.name}() accepts *args/**kwargs"))

        returns_value = any(
            isinstance(child, ast.Return) and child.value is not None for child in ast.walk(node)
        )
        acts = any(
            (isinstance(child, ast.Call) and isinstance(child.func, ast.Name) and child.func.id in ACTIONS)
            or (isinstance(child, ast.Call) and isinstance(child.func, ast.Name) and child.func.id == "print")
            for child in ast.walk(node)
        )
        if returns_value and acts:
            findings.append(("S004", "warn", node.lineno, f"{node.name}() returns a value and also acts"))

        if node.name.startswith(VALUE_PREFIXES) and not returns_value:
            findings.append(("S005", "warn", node.lineno, f"{node.name}() promises a value but never returns one"))

        params = {arg.arg for arg in positional}
        for child in ast.walk(node):
            if isinstance(child, ast.Assign):
                for target in child.targets:
                    if isinstance(target, ast.Name) and target.id in params:
                        findings.append(
                            ("S006", "warn", child.lineno, f"{node.name}() reassigns parameter {target.id!r}")
                        )

    findings.extend(cluster_findings(signatures))
    if functions:
        findings.extend(cohesion_findings(tree, functions))
    return findings


def cluster_findings(signatures: list[tuple[str, set[str], int]]) -> list[tuple[str, str, int, str]]:
    """Flag the same group of names travelling through several functions."""
    counts: dict[str, int] = {}
    for _, names, _ in signatures:
        for name in names:
            counts[name] = counts.get(name, 0) + 1

    repeated = {name for name, count in counts.items() if count >= CLUSTER_FUNCTIONS}
    if len(repeated) < CLUSTER_SIZE:
        return []

    carriers = sum(1 for _, names, _ in signatures if len(names & repeated) >= CLUSTER_SIZE)
    if carriers < CLUSTER_FUNCTIONS:
        return []

    group = ", ".join(sorted(repeated))
    line = min(line for _, names, line in signatures if len(names & repeated) >= CLUSTER_SIZE)
    return [("S002", "warn", line, f"parameter cluster repeated in {carriers} functions: {group}")]


def cohesion_findings(tree: ast.AST, functions: list[ast.AST]) -> list[tuple[str, str, int, str]]:
    """A large module whose functions share no vocabulary is probably several modules."""
    if len(functions) < 5:
        return []

    tokens = [set(function.name.split("_")) for function in functions]
    shared = set.intersection(*tokens) if tokens else set()

    if not shared:
        return [("S007", "warn", functions[0].lineno, f"{len(functions)} functions share no name vocabulary")]

    return []


def scan_path(path: Path) -> list[tuple[str, str, int, str]]:
    files = [path] if path.is_file() else sorted(path.rglob("*.py"))
    collected: list[tuple[str, str, int, str]] = []
    for file in files:
        try:
            collected.extend(analyse_module(file.read_text(encoding="utf-8")))
        except SyntaxError as error:
            collected.append(("S000", "error", error.lineno or 0, f"{file.name} does not parse"))
    return collected


def report(findings: list[tuple[str, str, int, str]], title: str) -> None:
    print(f"\n{title}: {len(findings)} finding(s)")
    for code, severity, line, message in findings[:12]:
        print(f"  {severity.upper():<5} {code}  line {line:<4} {message}")
    if len(findings) > 12:
        print(f"  … {len(findings) - 12} more")


MESSY = '''\
from dataclasses import dataclass


def price_line(rows, tax_rate, service_rate, discount_rate, currency):
    total = sum(rows)
    return total * (1 + tax_rate + service_rate - discount_rate)


def render_line(rows, tax_rate, service_rate, discount_rate, currency, compact=True):
    line = price_line(rows, tax_rate, service_rate, discount_rate, currency)
    print(line)
    return f"{line} {currency}"


def store_line(rows, tax_rate, service_rate, discount_rate, currency):
    total = price_line(rows, tax_rate, service_rate, discount_rate, currency)
    send_receipt(total)


def get_receipt(rows):
    print("looking up")


def normalise(rows=[]):
    currency = "KES"
    currency = currency + " "
    return [row.strip() for row in rows]


def send_email() -> None:
    pass


def send_receipt(total) -> None:
    pass
'''

CLEAN = '''\
"""Pricing with one explicit contract."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Rates:
    tax: float
    service: float
    discount: float
    currency: str


def line_total(rows, rates: Rates) -> float:
    """Return the gross total for one line."""
    factor = 1 + rates.tax + rates.service - rates.discount
    return sum(rows) * factor


def render_total(rows, rates: Rates) -> str:
    """Return the total formatted with its currency."""
    return f"{line_total(rows, rates):.2f} {rates.currency}"


def receipt_row(rows, rates: Rates) -> str:
    """Return one printable row for the report."""
    return f"total: {render_total(rows, rates)}"
'''


def main(argv: list[str]) -> int:
    if "--path" in argv:
        target = Path(argv[argv.index("--path") + 1])
        findings = scan_path(target)
        report(findings, str(target))
        return 1 if any(severity == "error" for _, severity, _, _ in findings) else 0

    messy = analyse_module(MESSY)
    clean = analyse_module(CLEAN)

    report(messy, "BEFORE · pricing_signatures.py")
    report(clean, "AFTER · pricing.py")

    codes = {code for code, _, _, _ in messy}
    expected = {"S001", "S002", "S003", "S004", "S005", "S008"}

    print("\n" + "-" * 66)
    print(f"{'PASS' if len(messy) >= 6 else 'FAIL'}   messy module raised {len(messy)} finding(s)")
    print(f"{'PASS' if expected <= codes else 'FAIL'}   found the expected codes: {sorted(expected & codes)}")
    print(f"{'PASS' if not clean else 'FAIL'}   clean module raised {len(clean)} finding(s)")
    print("-" * 66)

    if len(messy) >= 6 and expected <= codes and not clean:
        print("The analyser separated the bloated signatures from the clean ones.")
        return 0

    print("The analyser did not behave as expected.")
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
