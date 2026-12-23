"""
DAY 07 — CLEAN CODE
A small smell scanner for Python, built on the standard library's ast module.

It reports the things a reviewer would otherwise have to say out loud:

    C001 function longer than 20 lines
    C002 nesting deeper than 3 levels
    C003 more than 4 parameters
    C004 cryptic name (single letter, tmp, data, stuff …)
    C005 magic number outside 0, 1, 2
    C006 boolean parameter used as a flag
    C007 bare except
    C008 public function without a docstring
    C009 duplicated block of four or more lines
    C010 line longer than 100 characters

Usage
    python lesson_07.py                     scan the built-in before/after examples
    python lesson_07.py --path FILE_OR_DIR  scan your own code

Exit code
    0  the scanner separated the smelly module from the clean one
    1  something did not behave as expected
"""

from __future__ import annotations

import ast
import sys
from pathlib import Path

MAX_LINES = 20
MAX_DEPTH = 3
MAX_PARAMS = 4
MAX_LINE = 100
CRYPTIC = {"tmp", "temp", "data", "stuff", "thing", "foo", "bar", "baz", "val", "res", "obj", "x1"}
BLOCK_SIZE = 4


def findings_for(tree: ast.AST, lines: list[str]) -> list[tuple[str, str, int, str]]:
    """Return (code, severity, line, message) for one module."""
    findings: list[tuple[str, str, int, str]] = []

    # C010 long lines, checked on the raw text
    for number, line in enumerate(lines, start=1):
        if len(line.rstrip("\n")) > MAX_LINE:
            findings.append(("C010", "warn", number, f"line is {len(line.rstrip())} characters"))

    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            length = (node.end_lineno or node.lineno) - node.lineno + 1
            if length > MAX_LINES:
                findings.append(("C001", "warn", node.lineno, f"{node.name}() is {length} lines"))

            depth = nesting_depth(node)
            if depth > MAX_DEPTH:
                findings.append(("C002", "warn", node.lineno, f"{node.name}() nests {depth} levels"))

            params = [arg for arg in node.args.args if arg.arg not in ("self", "cls")]
            if len(params) > MAX_PARAMS:
                findings.append(
                    ("C003", "warn", node.lineno, f"{node.name}() takes {len(params)} parameters")
                )

            for arg in params:
                if is_cryptic(arg.arg):
                    findings.append(("C004", "warn", node.lineno, f"{node.name}() parameter {arg.arg!r} says nothing"))

            if len(params) > MAX_PARAMS - 1:
                defaults = node.args.defaults + [None] * (len(node.args.args) - len(node.args.defaults))
                for arg, default in zip(node.args.args, defaults[-len(node.args.args):], strict=True):
                    if isinstance(default, ast.Constant) and isinstance(default.value, bool):
                        findings.append(
                            ("C006", "warn", node.lineno, f"{node.name}() flag parameter {arg.arg!r} hides a second behaviour")
                        )

            if is_public(node.name) and length >= 5 and ast.get_docstring(node) is None:
                findings.append(("C008", "warn", node.lineno, f"{node.name}() has no docstring"))

        if isinstance(node, ast.ExceptHandler) and node.type is None:
            findings.append(("C007", "warn", node.lineno, "bare except swallows every error"))

        if (
            isinstance(node, ast.Constant)
            and isinstance(node.value, (int, float))
            and not isinstance(node.value, bool)
            and node.value not in (0, 1, 2, -1)
            and not isinstance(getattr(node, "parent", None), (ast.AnnAssign, ast.Assign))
        ):
            findings.append(("C005", "warn", node.lineno, f"magic number {node.value}"))

    findings.extend(duplicate_blocks(lines))
    return findings


def nesting_depth(node: ast.AST) -> int:
    """Deepest chain of control-flow blocks inside a function."""
    blocks = (ast.If, ast.For, ast.While, ast.With, ast.Try, ast.AsyncFor, ast.AsyncWith)

    def walk(current: ast.AST, depth: int) -> int:
        best = depth
        for child in ast.iter_child_nodes(current):
            if isinstance(child, blocks):
                best = max(best, walk(child, depth + 1))
            elif not isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda)):
                best = max(best, walk(child, depth))
        return best

    return walk(node, 0)


def is_cryptic(name: str) -> bool:
    return len(name) == 1 or name.lower() in CRYPTIC


def is_public(name: str) -> bool:
    return not name.startswith("_")


def duplicate_blocks(lines: list[str]) -> list[tuple[str, str, int, str]]:
    """Flag a four-line block that appears more than once, ignoring indentation."""
    normalised = [line.strip() for line in lines]
    seen: dict[tuple[str, ...], int] = {}
    findings: list[tuple[str, str, int, str]] = []

    for index in range(len(normalised) - BLOCK_SIZE):
        block = tuple(line for line in normalised[index:index + BLOCK_SIZE])
        if sum(1 for line in block if line) < BLOCK_SIZE:
            continue
        if block in seen:
            findings.append(("C009", "warn", index + 1, "block repeats an earlier block of four lines"))
            break
        seen[block] = index

    return findings


def scan_text(text: str) -> list[tuple[str, str, int, str]]:
    tree = ast.parse(text)
    for parent in ast.walk(tree):
        for child in ast.iter_child_nodes(parent):
            child.parent = parent
    return findings_for(tree, text.splitlines())


def scan_path(path: Path) -> list[tuple[str, str, int, str]]:
    files = [path] if path.is_file() else sorted(path.rglob("*.py"))
    collected: list[tuple[str, str, int, str]] = []
    for file in files:
        try:
            collected.extend(scan_text(file.read_text(encoding="utf-8")))
        except SyntaxError as error:
            collected.append(("C000", "error", error.lineno or 0, f"{file.name} does not parse"))
    return collected


def report(findings: list[tuple[str, str, int, str]], title: str) -> None:
    print(f"\n{title}: {len(findings)} finding(s)")
    for code, severity, line, message in findings[:12]:
        print(f"  {severity.upper():<5} {code}  line {line:<4} {message}")
    if len(findings) > 12:
        print(f"  … {len(findings) - 12} more")


SMELLY = '''\
LIMIT = 20


def process(records, f, mode, verbose, retries, data):
    out = []
    for record in records:
        if record:
            if record.get("value"):
                if record["value"] > LIMIT:
                    if mode == "strict":
                        print("strict failure", record)
                        out.append(record)
                    else:
                        out.append(record)
                else:
                    out.append(record)
    try:
        risky()
    except:
        pass
    for record in out:
        if record.get("value"):
            if record["value"] > LIMIT:
                if mode == "strict":
                    print("strict failure", record)
    return out


def total_for_everything_in_the_report_including_tax_and_service_charge_and_discount(rows, tax_rate, service_rate, discount_rate, currency_code):
    return sum(rows) * (1 + tax_rate + service_rate - discount_rate) * 13.5
'''

CLEAN = '''\
"""Report helpers, one job per function."""

STRICT_LIMIT = 20
REPORT_MULTIPLIER = 13.5


def filter_records(records, threshold):
    """Return the records whose value is above the threshold."""
    return [record for record in records if record.get("value", 0) > threshold]


def totals(rows, rates):
    """Return the gross total for the given rates."""
    factor = 1 + rates["tax"] + rates["service"] - rates["discount"]
    return sum(rows) * factor * REPORT_MULTIPLIER
'''


def main(argv: list[str]) -> int:
    if "--path" in argv:
        target = Path(argv[argv.index("--path") + 1])
        findings = scan_path(target)
        report(findings, f"{target}")
        blocking = [item for item in findings if item[1] == "error"]
        return 1 if blocking else 0

    smelly = scan_text(SMELLY)
    clean = scan_text(CLEAN)

    report(smelly, "BEFORE · process_everything.py")
    report(clean, "AFTER · report.py")

    codes = {code for code, _, _, _ in smelly}
    expected = {"C001", "C002", "C003", "C004", "C005", "C007", "C009"}

    print("\n" + "-" * 66)
    print(f"{'PASS' if len(smelly) >= 8 else 'FAIL'}   smelly module raised {len(smelly)} finding(s)")
    print(f"{'PASS' if expected <= codes else 'FAIL'}   found the expected smell codes: {sorted(expected & codes)}")
    print(f"{'PASS' if not clean else 'FAIL'}   clean module raised {len(clean)} finding(s)")
    print("-" * 66)

    if len(smelly) >= 8 and expected <= codes and not clean:
        print("The scanner separated the smelly module from the clean one.")
        return 0

    print("The scanner did not behave as expected.")
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
