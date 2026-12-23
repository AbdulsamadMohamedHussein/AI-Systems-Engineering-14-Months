"""
DAY 11 — REFACTORING II: SOLID APPLIED
One small export feature, two designs, five principles, proven by tests.

    SRP  the coupled service fetches, formats and writes; the SOLID one does not
    OCP  a new format is a registration, not an edit
    LSP  any source that returns rows can replace any other source
    ISP  sources read, sinks write — two small contracts, not one fat one
    DIP  the use case depends on protocols, so a fake is enough to test it

Usage
    python lesson_11.py            run every demonstration
    python lesson_11.py --show     print the coupled implementation

Exit code
    0  all five principles are demonstrated by a passing check
    1  a demonstration failed
"""

from __future__ import annotations

import json
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Protocol

ROWS = [
    {"day": "mon", "total": 1200},
    {"day": "tue", "total": 980},
]

# ---------------------------------------------------------------------------
# BEFORE — one class that knows how to fetch, format and write, and how to be
# extended only by editing itself.
# ---------------------------------------------------------------------------
COUPLED = '''\
from pathlib import Path


class ReportService:
    """Fetches, formats and writes. Every change touches this class."""

    def __init__(self, rows):
        self.rows = rows

    def run(self, kind: str, path: str) -> str:
        if kind == "csv":
            text = "\\n".join(f"{row['day']},{row['total']}" for row in self.rows)
        elif kind == "json":
            import json
            text = json.dumps(self.rows)
        else:
            raise ValueError(f"unsupported format: {kind}")

        Path(path).write_text(text, encoding="utf-8")
        return text
'''


class CoupledReportService:
    """The same class, written here so the lab can call it."""

    def __init__(self, rows):
        self.rows = rows

    def run(self, kind: str, path: str) -> str:
        if kind == "csv":
            text = "\n".join(f"{row['day']},{row['total']}" for row in self.rows)
        elif kind == "json":
            text = json.dumps(self.rows)
        else:
            raise ValueError(f"unsupported format: {kind}")

        Path(path).write_text(text, encoding="utf-8")
        return text


# ---------------------------------------------------------------------------
# AFTER — five small pieces, each with one reason to exist.
# ---------------------------------------------------------------------------
class RowSource(Protocol):
    """ISP: a source only reads rows."""

    def rows(self) -> list[dict]: ...


class TextSink(Protocol):
    """ISP: a sink only writes text."""

    def write(self, name: str, text: str) -> None: ...


class Formatter(Protocol):
    """OCP: a format is a new class, not a new branch."""

    def format(self, rows: list[dict]) -> str: ...


@dataclass(frozen=True)
class CsvFormatter:
    def format(self, rows: list[dict]) -> str:
        return "\n".join(f"{row['day']},{row['total']}" for row in rows)


@dataclass(frozen=True)
class JsonFormatter:
    def format(self, rows: list[dict]) -> str:
        return json.dumps(rows)


FORMATTERS: dict[str, Formatter] = {"csv": CsvFormatter(), "json": JsonFormatter()}


def register_formatter(name: str, formatter: Formatter) -> None:
    """OCP: extension happens here, and nowhere else."""
    FORMATTERS[name] = formatter


class ExportReport:
    """SRP: orchestrate. Formatting, reading and writing live elsewhere."""

    def __init__(self, source: RowSource, sink: TextSink):
        self.source = source
        self.sink = sink

    def run(self, kind: str, name: str) -> str:
        formatter = FORMATTERS.get(kind)
        if formatter is None:
            raise ValueError(f"unsupported format: {kind}")
        text = formatter.format(self.source.rows())
        self.sink.write(name, text)
        return text


# ---------------------------------------------------------------------------
# Test doubles: small enough to prove ISP and DIP
# ---------------------------------------------------------------------------
@dataclass
class MemorySource:
    """LSP: behaves like any other RowSource."""

    data: list[dict]

    def rows(self) -> list[dict]:
        return list(self.data)


@dataclass
class FilteredSource:
    """Also a RowSource: same contract, different data. Substitutable."""

    data: list[dict]
    minimum: int

    def rows(self) -> list[dict]:
        return [row for row in self.data if row["total"] >= self.minimum]


@dataclass
class RecordingSink:
    """ISP: only write(). No read, no path, no disk."""

    written: dict = None

    def __post_init__(self):
        self.written = {}

    def write(self, name: str, text: str) -> None:
        self.written[name] = text


@dataclass(frozen=True)
class MarkdownFormatter:
    """A format added without touching ExportReport."""

    def format(self, rows: list[dict]) -> str:
        header = "| day | total |\n|---|---|"
        body = "\n".join(f"| {row['day']} | {row['total']} |" for row in rows)
        return f"{header}\n{body}"


# ---------------------------------------------------------------------------
# Demonstrations
# ---------------------------------------------------------------------------
def check_srp() -> tuple[bool, str]:
    import inspect

    coupled_source = inspect.getsource(CoupledReportService.run)
    solid_source = inspect.getsource(ExportReport.run)

    coupled_does_all = "json.dumps" in coupled_source and "write_text" in coupled_source
    solid_delegates = "json.dumps" not in solid_source and "write_text" not in solid_source

    ok = coupled_does_all and solid_delegates
    return ok, (
        "coupled run() formats, writes and dispatches in one method; "
        "ExportReport.run() only orchestrates"
    )


def check_ocp() -> tuple[bool, str]:
    coupled = CoupledReportService(ROWS)
    try:
        coupled.run("md", "out.md")
        before_ok = False
    except ValueError:
        before_ok = True

    register_formatter("md", MarkdownFormatter())
    sink = RecordingSink()
    after_text = ExportReport(MemorySource(ROWS), sink).run("md", "out.md")

    ok = before_ok and after_text.startswith("| day | total |")
    return ok, "coupled rejects 'md'; SOLID accepts it after one registration and no edit"


def check_lsp() -> tuple[bool, str]:
    sink_a, sink_b = RecordingSink(), RecordingSink()
    full = ExportReport(MemorySource(ROWS), sink_a).run("csv", "a.csv")
    filtered = ExportReport(FilteredSource(ROWS, minimum=1000), sink_b).run("csv", "b.csv")

    ok = full == "mon,1200\ntue,980" and filtered == "mon,1200"
    return ok, "two different RowSource implementations are interchangeable in the same use case"


def check_isp() -> tuple[bool, str]:
    source_methods = [name for name in vars(RowSource) if not name.startswith("_")]
    sink_methods = [name for name in vars(TextSink) if not name.startswith("_")]
    sink = RecordingSink()
    ExportReport(MemorySource(ROWS), sink).run("json", "x.json")

    ok = source_methods == ["rows"] and sink_methods == ["write"] and "x.json" in sink.written
    return ok, f"RowSource has {source_methods}, TextSink has {sink_methods}; a fake sink is enough"


def check_dip() -> tuple[bool, str]:
    sink = RecordingSink()
    text = ExportReport(MemorySource(ROWS), sink).run("csv", "memory.csv")
    no_disk = not Path("memory.csv").exists()

    ok = no_disk and sink.written["memory.csv"] == text
    return ok, "the use case never touched the filesystem: it depends on protocols, not paths"


def main(argv: list[str]) -> int:
    if "--show" in argv:
        print("BEFORE · coupled.py")
        print("-" * 40)
        print(COUPLED)
        return 0

    checks = [
        ("SRP  single responsibility", check_srp),
        ("OCP  open for extension", check_ocp),
        ("LSP  substitutable sources", check_lsp),
        ("ISP  small interfaces", check_isp),
        ("DIP  depend on protocols", check_dip),
    ]

    results = []
    print("SOLID, ONE PRINCIPLE AT A TIME\n")
    for name, check in checks:
        ok, detail = check()
        results.append(ok)
        print(f"  {'PASS' if ok else 'FAIL'}  {name}")
        print(f"        {detail}\n")

    print("-" * 66)
    passed = sum(results)
    print(f"{passed}/{len(checks)} principles demonstrated")
    if passed == len(checks):
        print("The refactored design extends without edits and tests without infrastructure.")
        return 0

    print("A principle was not demonstrated.")
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
