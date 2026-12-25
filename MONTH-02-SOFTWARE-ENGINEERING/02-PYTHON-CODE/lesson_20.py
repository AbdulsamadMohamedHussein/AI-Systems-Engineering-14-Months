"""
DAY 20 — DOCUMENTATION THAT CANNOT ROT: ADRs, OPENAPI, DOCSTRINGS
Three documents, three mechanical checks, one shared idea: if a document can
be compared to the code, it can be tested.

    1. ADRs        required sections, an allowed status, and an index built
                   from the files instead of maintained by hand
    2. OpenAPI     the spec is compared against the routes the code actually
                   serves, in both directions
    3. docstrings  documented parameters are compared against the real
                   signature, using ast

Each part runs on a deliberately defective document and on its fixed version.

Usage
    python lesson_20.py

Exit code
    0  every defect was found, and every fixed document came back clean
    1  a check disagreed with the lesson
"""

from __future__ import annotations

import ast
import re
import sys
from dataclasses import dataclass

# ---------------------------------------------------------------------------
# Part 1: ADRs
# ---------------------------------------------------------------------------
ALLOWED_STATUS = {"Proposed", "Accepted", "Deprecated", "Superseded", "Rejected"}
REQUIRED_SECTIONS = ("## Context", "## Decision", "## Consequences")
ADR_NAME = re.compile(r"^(\d{4})-([a-z0-9-]+)\.md$")

BAD_ADRS = {
    "docs/adr/0001-record-decisions.md": """# 1. Record architecture decisions

- Status: Accepted
- Date: 2026-12-20

## Context

Decisions were being made in chat and lost.

## Decision

Every significant decision gets a numbered file here.

## Consequences

A small writing cost per decision; a searchable history in return.
""",
    "docs/adr/0002-use-sqlite.md": """# 2. Use SQLite for storage

- Status: Accepted
- Date: 2026-12-21

## Context

One user, one machine, no server to operate.

## Decision

SQLite, through the standard library, no ORM.

## Consequences

No network dependency; migrations must be written by hand.
""",
    "docs/adr/0003-add-a-cache.md": """# 3. Add a read cache

- Status: Pending
- Date: 2026-12-22

## Context

The service rereads the whole history on every write.

## Decision

Cache the history in memory and append to it.
""",
}


def adr_findings(path: str, text: str) -> list[str]:
    findings: list[str] = []
    match = ADR_NAME.match(path.rsplit("/", 1)[-1])
    if not match:
        findings.append(f"{path}: filename is not NNNN-title.md")
    heading = re.search(r"^#\s+(\d+)\.\s+(.+)$", text, re.M)
    if not heading:
        findings.append(f"{path}: no '# N. Title' heading")
    elif match and heading.group(1) != str(int(match.group(1))):
        findings.append(f"{path}: heading number {heading.group(1)} does not match the filename")
    status = re.search(r"^-\s+Status:\s*(\w+)", text, re.M)
    if not status:
        findings.append(f"{path}: no Status line")
    elif status.group(1) not in ALLOWED_STATUS:
        findings.append(f"{path}: status {status.group(1)!r} is not one of {sorted(ALLOWED_STATUS)}")
    for section in REQUIRED_SECTIONS:
        body = re.search(rf"^{re.escape(section)}\n+(.*?)(?=^##\s|\Z)", text, re.M | re.S)
        if not body:
            findings.append(f"{path}: missing {section}")
        elif len(body.group(1).strip()) < 20:
            findings.append(f"{path}: {section} is empty or too thin")
    return findings


def adr_index(adrs: dict[str, str]) -> str:
    rows: list[str] = ["| ADR | Status |", "|---|---|"]
    for path in sorted(adrs):
        text = adrs[path]
        number = re.search(r"^#\s+(\d+)\.", text, re.M)
        title = re.search(r"^#\s+\d+\.\s+(.+)$", text, re.M)
        status = re.search(r"^-\s+Status:\s*(\w+)", text, re.M)
        label = title.group(1) if title else path
        number_text = number.group(1) if number else "?"
        rows.append(
            f"| [{number_text}. {label}]({path}) | {status.group(1) if status else '?'} |"
        )
    return "\n".join(rows)


# ---------------------------------------------------------------------------
# Part 2: OpenAPI, compared against the routes the code serves
# ---------------------------------------------------------------------------
@dataclass(frozen=True)
class Route:
    method: str
    path: str
    handler: str
    status: int


ROUTES = [
    Route("post", "/sessions", "log_session", 201),
    Route("get", "/sessions", "list_sessions", 200),
    Route("get", "/total", "get_total", 200),
]


def spec_from(routes: list[Route]) -> dict:
    """A spec generated from the routes: cannot drift, because it is derived."""
    spec: dict = {"openapi": "3.1.0", "info": {"title": "Study Tracker", "version": "1.0.0"}, "paths": {}}
    for route in routes:
        spec["paths"].setdefault(route.path, {})[route.method] = {
            "operationId": route.handler,
            "responses": {str(route.status): {"description": "ok"}},
        }
    return spec


HANDWRITTEN_SPEC: dict = {
    "openapi": "3.1.0",
    "info": {"title": "Study Tracker", "version": "1.0.0"},
    "paths": {
        "/sessions": {
            "post": {"operationId": "createSession", "responses": {"200": {"description": "ok"}}},
            "get": {"operationId": "list_sessions", "responses": {"200": {"description": "ok"}}},
        },
        "/stats": {"get": {"operationId": "get_stats", "responses": {"200": {"description": "ok"}}}},
    },
}


def spec_findings(routes: list[Route], spec: dict) -> list[str]:
    findings: list[str] = []
    paths = spec.get("paths", {})
    seen: dict[str, str] = {}

    for route in routes:
        entry = paths.get(route.path, {}).get(route.method)
        label = f"{route.method.upper()} {route.path}"
        if entry is None:
            findings.append(f"{label}: implemented but missing from the spec")
            continue
        operation = entry.get("operationId")
        if operation != route.handler:
            findings.append(f"{label}: operationId {operation!r}, handler is {route.handler!r}")
        if str(route.status) not in entry.get("responses", {}):
            findings.append(f"{label}: no {route.status} response documented")
        if operation in seen:
            findings.append(f"{label}: operationId {operation!r} already used by {seen[operation]}")
        elif operation:
            seen[operation] = label

    for path, methods in paths.items():
        for method in methods:
            if not any(route.path == path and route.method == method for route in routes):
                findings.append(f"{method.upper()} {path}: documented but not implemented")

    return findings


# ---------------------------------------------------------------------------
# Part 3: docstrings, compared against the signature
# ---------------------------------------------------------------------------
ARGS_BLOCK = re.compile(r"Args:\n((?:[ \t]+\S.*\n?)+)")


def documented_args(doc: str) -> list[str]:
    block = ARGS_BLOCK.search(doc)
    if not block:
        return []
    names: list[str] = []
    for line in block.group(1).splitlines():
        match = re.match(r"^\s+(\w+)\s*(?:\([^)]*\))?\s*:", line)
        if match:
            names.append(match.group(1))
    return names


def returns_a_value(node: ast.FunctionDef) -> bool:
    return any(
        isinstance(child, ast.Return) and child.value is not None
        for child in ast.walk(node)
    )


def docstring_findings(source: str) -> list[str]:
    findings: list[str] = []
    for node in ast.walk(ast.parse(source)):
        if not isinstance(node, ast.FunctionDef) or node.name.startswith("_"):
            continue
        label = f"{node.name}:"
        doc = ast.get_docstring(node)
        if not doc:
            findings.append(f"{label} missing docstring")
            continue
        params = [argument.arg for argument in node.args.args if argument.arg not in ("self", "cls")]
        documented = documented_args(doc)
        missing = [name for name in params if name not in documented]
        extra = [name for name in documented if name not in params]
        if missing:
            findings.append(f"{label} does not document {', '.join(missing)}")
        if extra:
            findings.append(f"{label} documents {', '.join(extra)}, which is not a parameter")
        if returns_a_value(node) and "Returns:" not in doc:
            findings.append(f"{label} returns a value but has no Returns: section")
    return findings


BAD_MODULE = '''
def add_session(minutes, day):
    """Add one study session."""


def total_minutes(sessions):
    """Sum the minutes in a list of sessions.

    Args:
        sessions: a list of session dictionaries.
        tz: the timezone to apply.

    Returns:
        The total number of minutes.
    """
    return sum(session["minutes"] for session in sessions)


def longest_streak(sessions):
    """Find the longest run of consecutive days.

    Args:
        sessions: a list of session dictionaries.
    """
    return len({session["day"] for session in sessions})
'''

FIXED_MODULE = '''
def add_session(minutes, day):
    """Add one study session.

    Args:
        minutes: how long the session lasted.
        day: the day it happened on.
    """


def total_minutes(sessions):
    """Sum the minutes in a list of sessions.

    Args:
        sessions: a list of session dictionaries.

    Returns:
        The total number of minutes.
    """
    return sum(session["minutes"] for session in sessions)


def longest_streak(sessions):
    """Find the longest run of consecutive days.

    Args:
        sessions: a list of session dictionaries.

    Returns:
        The number of distinct days seen, as a stand-in for a real streak.
    """
    return len({session["day"] for session in sessions})
'''


def main() -> int:
    print("ADR 1 — SECTIONS AND STATUS\n")
    adr_findings_all: list[str] = []
    for path, text in BAD_ADRS.items():
        findings = adr_findings(path, text)
        adr_findings_all.extend(findings)
        status = "ok" if not findings else f"{len(findings)} finding(s)"
        print(f"  {path.rsplit('/', 1)[-1]:<32}{status}")
        for finding in findings:
            print(f"      {finding}")

    print("\n  the index is generated, not maintained:\n")
    for line in adr_index(BAD_ADRS).splitlines():
        print(f"    {line}")

    print("\nOPENAPI 2 — THE SPEC VERSUS THE ROUTES\n")
    drift = spec_findings(ROUTES, HANDWRITTEN_SPEC)
    for finding in drift:
        print(f"  {finding}")
    generated = spec_from(ROUTES)
    print(f"\n  the generated spec has {len(spec_findings(ROUTES, generated))} findings")

    print("\nDOCSTRINGS 3 — SIGNATURE VERSUS PROSE\n")
    doc_findings = docstring_findings(BAD_MODULE)
    for finding in doc_findings:
        print(f"  {finding}")
    fixed_doc_findings = docstring_findings(FIXED_MODULE)
    print(f"\n  the fixed module has {len(fixed_doc_findings)} findings")

    checks = [
        ("the bad adr set produces findings", len(adr_findings_all) >= 2),
        ("the pending status is rejected", any("Pending" in finding for finding in adr_findings_all)),
        ("the missing consequences section is named", any("Consequences" in finding for finding in adr_findings_all)),
        ("the index lists all three decision records", adr_index(BAD_ADRS).count("](") == 3),
        ("the handwritten spec has drift", len(drift) >= 3),
        ("the drift names the wrong operationId", any("createSession" in finding for finding in drift)),
        ("the drift names the wrong status code", any("201" in finding for finding in drift)),
        ("the drift names the unimplemented route", any("/stats" in finding for finding in drift)),
        ("the generated spec is clean", not spec_findings(ROUTES, generated)),
        ("the bad module has docstring findings", len(doc_findings) == 3),
        ("the missing parameter is named", any("minutes" in finding for finding in doc_findings)),
        ("the invented parameter is named", any("tz" in finding for finding in doc_findings)),
        ("the missing Returns section is named", any("Returns" in finding for finding in doc_findings)),
        ("the fixed module is clean", not fixed_doc_findings),
    ]

    print("\n" + "-" * 66)
    for label, ok in checks:
        print(f"{'PASS' if ok else 'FAIL'}   {label}")
    passed = sum(1 for _, ok in checks if ok)
    print(f"{passed}/{len(checks)} documentation checks passed")
    print("-" * 66)

    if passed == len(checks):
        print("A document that can be compared to the code can be tested. Compare it.")
        return 0

    print("A documentation check disagrees with this lesson.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
