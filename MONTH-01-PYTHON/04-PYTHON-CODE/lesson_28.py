"""
============================================================
DAY 28 — PYTHON AUTOMATION AND SCRIPTING
14-MONTH AI SYSTEMS ENGINEERING PROGRAMME

Topics:
1. Command-Line Arguments
2. argparse
3. Environment Variables
4. Path Handling
5. File Operations
6. Directory Walking
7. Timestamps
8. subprocess
9. Exit Codes
10. Logging
11. Dry-Run Mode
12. Idempotency
13. Batch Processing
14. Report Generation
15. The File Organiser CLI
16. Testing Automation

Author: Abdulsamad Mohamed Hussein
============================================================
"""

import argparse
import logging
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime
from pathlib import Path

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s %(name)s: %(message)s",
)

logger = logging.getLogger("day28")


# ==========================================================
# SECTION 1: COMMAND-LINE ARGUMENTS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 1: COMMAND-LINE ARGUMENTS")
print("=" * 65)

print("sys.argv for this run:", sys.argv)
print("""
Positional argument  → required input
--flag               → boolean switch
--option VALUE       → configurable value
--help               → generated documentation
""")


# ==========================================================
# SECTION 2: ARGPARSE
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 2: ARGPARSE")
print("=" * 65)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="organiser",
        description="Organise files in a directory by type.",
    )
    parser.add_argument("source", help="Directory to organise")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--copy", action="store_true")
    parser.add_argument("--limit", type=int, default=5)
    parser.add_argument("--format", choices=["json", "csv"], default="json")
    return parser


demo_args = build_parser().parse_args(["downloads", "--dry-run", "--limit", "3"])

print("Parsed source:", demo_args.source)
print("Parsed dry_run:", demo_args.dry_run)
print("Parsed limit:", demo_args.limit)
print("Parsed format:", demo_args.format)


# ==========================================================
# SECTION 3: ENVIRONMENT VARIABLES
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 3: ENVIRONMENT VARIABLES")
print("=" * 65)

os.environ["DEMO_MODE"] = "automation"

mode = os.environ["DEMO_MODE"]
timeout = os.getenv("DEMO_TIMEOUT", "30")

print("Required DEMO_MODE:", mode)
print("Optional DEMO_TIMEOUT (default 30):", timeout)
print("Required keys raise KeyError when missing; os.getenv returns None.")


# ==========================================================
# SECTION 4: PATH HANDLING
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 4: PATH HANDLING")
print("=" * 65)

script_path = Path(__file__).resolve()
sample = Path("data") / "reports" / "2026-12-14.csv"

print("Script location:", script_path.parent)
print("Sample name:", sample.name)
print("Sample stem:", sample.stem)
print("Sample suffix:", sample.suffix)
print("Sample parent:", sample.parent)


# ==========================================================
# SECTION 5: FILE OPERATIONS IN A TEMP DIRECTORY
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 5: FILE OPERATIONS")
print("=" * 65)

temp_root = tempfile.TemporaryDirectory()
work = Path(temp_root.name)
project = work / "project"
project.mkdir()

(project / "report.txt").write_text("Q4 summary", encoding="utf-8")
(project / "data.csv").write_text("id,name\n1,Ahmed\n", encoding="utf-8")

shutil.copy2(project / "report.txt", project / "report_copy.txt")
shutil.move(project / "report_copy.txt", project / "moved_report.txt")

print("Files in project:", sorted(path.name for path in project.iterdir()))
print("Copy then move works:", (project / "moved_report.txt").exists())


# ==========================================================
# SECTION 6: DIRECTORY WALKING
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 6: DIRECTORY WALKING")
print("=" * 65)

nested = project / "nested" / "deep"
nested.mkdir(parents=True)
(nested / "deep_note.md").write_text("found", encoding="utf-8")

found = sorted(path.relative_to(project) for path in project.rglob("*") if path.is_file())

print("Recursive walk found:")
for path in found:
    print("  ", path)


# ==========================================================
# SECTION 7: TIMESTAMPS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 7: TIMESTAMPS")
print("=" * 65)

now = datetime.now()

print("ISO format:", now.isoformat(timespec="seconds"))
print("Filename stamp:", now.strftime("%Y%m%d_%H%M%S"))
print("Timestamped backup name:", f"backup_{now:%Y%m%d_%H%M%S}.zip")


# ==========================================================
# SECTION 8: SUBPROCESS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 8: SUBPROCESS")
print("=" * 65)

result = subprocess.run(
    [sys.executable, "--version"],
    capture_output=True,
    text=True,
    timeout=30,
    check=True,
)

print("Command:", " ".join([Path(sys.executable).name, "--version"]))
print("Captured stdout:", result.stdout.strip())
print("Return code:", result.returncode)
print("Arguments passed as a list: no shell, no injection.")


# ==========================================================
# SECTION 9: EXIT CODES
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 9: EXIT CODES")
print("=" * 65)

print("""
0   → success
1   → generic failure
2   → bad arguments
130 → interrupted

Callers (CI, schedulers, other scripts) read these codes.
""")


# ==========================================================
# SECTION 10: LOGGING
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 10: LOGGING")
print("=" * 65)

logger.info("Started processing source=%s", "downloads")
logger.warning("Skipped locked file: %s", "report.lock")
logger.info("Finished processing files=%d", 42)
print("Logs record actions; print is only for quick human output.")


# ==========================================================
# SECTION 11: THE FILE ORGANISER
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 11: THE FILE ORGANISER")
print("=" * 65)

CATEGORY_MAP = {
    "images": {".png", ".jpg", ".jpeg", ".gif", ".webp"},
    "documents": {".pdf", ".docx", ".txt", ".md"},
    "data": {".csv", ".json", ".xlsx"},
    "archives": {".zip", ".tar", ".gz"},
}


def categorise(suffix: str) -> str:
    for category, extensions in CATEGORY_MAP.items():
        if suffix.lower() in extensions:
            return category

    return "other"


def unique_destination(destination: Path) -> Path:
    if not destination.exists():
        return destination

    counter = 1

    while True:
        candidate = destination.with_name(
            f"{destination.stem}_{counter}{destination.suffix}"
        )

        if not candidate.exists():
            return candidate

        counter += 1


class OrganiseReport:
    def __init__(self) -> None:
        self.moved = 0
        self.copied = 0
        self.skipped = 0
        self.failed = 0

    def summary(self) -> str:
        return (
            f"moved={self.moved} copied={self.copied} "
            f"skipped={self.skipped} failed={self.failed}"
        )


def organise_directory(
    source: Path,
    dry_run: bool = False,
    copy_mode: bool = False,
    report: OrganiseReport | None = None,
) -> OrganiseReport:
    report = report or OrganiseReport()

    for file_path in sorted(source.iterdir()):
        if not file_path.is_file():
            continue

        category = categorise(file_path.suffix)
        category_dir = source / category
        destination = unique_destination(category_dir / file_path.name)

        if destination == file_path:
            report.skipped += 1
            continue

        try:
            if dry_run:
                logger.info("[dry-run] would %s %s -> %s",
                            "copy" if copy_mode else "move",
                            file_path.name, category)
                report.skipped += 1
                continue

            category_dir.mkdir(exist_ok=True)

            if copy_mode:
                shutil.copy2(file_path, destination)
                report.copied += 1
            else:
                shutil.move(str(file_path), str(destination))
                report.moved += 1

        except OSError as error:
            logger.error("Failed on %s: %s", file_path.name, error)
            report.failed += 1

    return report


demo_dir = work / "downloads"
demo_dir.mkdir()

for name in (
    "photo.png", "essay.pdf", "notes.txt", "table.csv",
    "backup.zip", "chart.jpg", "unknown.xyz",
):
    (demo_dir / name).write_text("content", encoding="utf-8")

print("Before:", sorted(path.name for path in demo_dir.iterdir()))

dry_report = organise_directory(demo_dir, dry_run=True)
print("Dry-run report:", dry_report.summary())
print("After dry-run (unchanged):",
      sorted(path.name for path in demo_dir.iterdir()))

first_run = organise_directory(demo_dir)
print("First run report:", first_run.summary())
print("After first run:",
      sorted(path.name for path in demo_dir.iterdir()))

second_run = organise_directory(demo_dir)
print("Second run report:", second_run.summary())
print("Idempotent:", first_run.moved > 0 and second_run.moved == 0)


# ==========================================================
# SECTION 12: BATCH PROCESSING
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 12: BATCH PROCESSING")
print("=" * 65)


def process_in_batches(items: list, size: int = 3):
    for start in range(0, len(items), size):
        yield items[start:start + size]


numbers = list(range(10))

for batch_number, batch in enumerate(process_in_batches(numbers), 1):
    print(f"Batch {batch_number}: {batch}")


# ==========================================================
# SECTION 13: REPORT GENERATION
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 13: REPORT GENERATION")
print("=" * 65)

report_path = work / f"report_{datetime.now():%Y%m%d}.md"

report_path.write_text(
    "\n".join([
        "# Organiser Run Report",
        f"Generated: {datetime.now():%Y-%m-%d %H:%M}",
        "",
        "| Metric | Value |",
        "|---|---|",
        f"| Files moved | {first_run.moved} |",
        f"| Files skipped | {first_run.skipped} |",
        f"| Failures | {first_run.failed} |",
        f"| Idempotent second run | {second_run.summary()} |",
    ]),
    encoding="utf-8",
)

print("Report written:", report_path.name)
print(report_path.read_text(encoding="utf-8"))


# ==========================================================
# SECTION 14: UNIT TESTS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 14: UNIT TESTS")
print("=" * 65)


class TestOrganiser(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.source = Path(self.temp.name) / "inbox"
        self.source.mkdir()

        for name in ("a.png", "b.pdf", "c.csv", "d.txt"):
            (self.source / name).write_text("x", encoding="utf-8")

    def tearDown(self) -> None:
        self.temp.cleanup()

    def test_moves_files_by_category(self) -> None:
        organise_directory(self.source)

        self.assertTrue((self.source / "images" / "a.png").exists())
        self.assertTrue((self.source / "documents" / "b.pdf").exists())
        self.assertTrue((self.source / "data" / "c.csv").exists())

    def test_first_run_moves(self) -> None:
        report = organise_directory(self.source)

        self.assertEqual(report.moved, 4)
        self.assertEqual(report.failed, 0)

    def test_second_run_is_idempotent(self) -> None:
        organise_directory(self.source)
        second = organise_directory(self.source)

        self.assertEqual(second.moved, 0)

    def test_dry_run_changes_nothing(self) -> None:
        report = organise_directory(self.source, dry_run=True)

        self.assertEqual(report.moved, 0)
        self.assertTrue((self.source / "a.png").exists())
        self.assertFalse((self.source / "images").exists())

    def test_copy_mode_keeps_originals(self) -> None:
        report = organise_directory(self.source, copy_mode=True)

        self.assertEqual(report.copied, 4)
        self.assertTrue((self.source / "a.png").exists())
        self.assertTrue((self.source / "images" / "a.png").exists())

    def test_unknown_extension_goes_to_other(self) -> None:
        (self.source / "blob.xyz").write_text("x", encoding="utf-8")
        organise_directory(self.source)

        self.assertTrue((self.source / "other" / "blob.xyz").exists())

    def test_duplicate_names_are_renamed(self) -> None:
        images = self.source / "images"
        images.mkdir()
        (images / "a.png").write_text("existing", encoding="utf-8")

        organise_directory(self.source)

        self.assertTrue((images / "a_1.png").exists())

    def test_categorise(self) -> None:
        self.assertEqual(categorise(".PNG"), "images")
        self.assertEqual(categorise(".pdf"), "documents")
        self.assertEqual(categorise(".CSV"), "data")
        self.assertEqual(categorise(".zip"), "archives")
        self.assertEqual(categorise(".xyz"), "other")

    def test_parser_defaults(self) -> None:
        args = build_parser().parse_args(["dir"])

        self.assertEqual(args.source, "dir")
        self.assertFalse(args.dry_run)
        self.assertEqual(args.limit, 5)
        self.assertEqual(args.format, "json")

    def test_parser_accepts_flags(self) -> None:
        args = build_parser().parse_args(
            ["dir", "--dry-run", "--copy", "--limit", "9", "--format", "csv"]
        )

        self.assertTrue(args.dry_run)
        self.assertTrue(args.copy)
        self.assertEqual(args.limit, 9)
        self.assertEqual(args.format, "csv")


result = unittest.TextTestRunner(verbosity=1).run(
    unittest.defaultTestLoader.loadTestsFromTestCase(TestOrganiser)
)

print(f"TestOrganiser: {result.testsRun} tests, "
      f"failures={len(result.failures)}, errors={len(result.errors)}")


# ==========================================================
# SECTION 15: KNOWLEDGE CHECK
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 15: KNOWLEDGE CHECK")
print("=" * 65)


questions = [
    (
        "Why prefer argparse over sys.argv?",
        "Free help text, type conversion and validation."
    ),
    (
        "How should secrets reach a script?",
        "Through environment variables, never hard-coded."
    ),
    (
        "Why use pathlib over string paths?",
        "Portable, readable, safe path construction and checks."
    ),
    (
        "What does copy2 preserve that copy does not?",
        "File metadata such as timestamps."
    ),
    (
        "Why pass subprocess commands as lists?",
        "No shell interpretation, so no injection risk."
    ),
    (
        "What does exit code 0 mean?",
        "Success; any other code signals a specific failure."
    ),
    (
        "What is a dry-run?",
        "A mode that previews actions without performing them."
    ),
    (
        "What makes automation idempotent?",
        "Running it again produces the same result, with no duplicates."
    ),
    (
        "How do you prevent overlapping scheduled runs?",
        "A lock file or similar guard checked at startup."
    ),
    (
        "Why batch process?",
        "Bounded memory, resumable progress and checkpoints."
    ),
    (
        "What belongs in a run report?",
        "Timestamp, scope, counts of moved, skipped and failed items."
    ),
]

for number, (question, answer) in enumerate(questions, 1):
    print(f"\n{number}. {question}")
    print("Answer:", answer)


# ==========================================================
# SECTION 16: FINAL SUMMARY
# ==========================================================

print("\n" + "=" * 65)

print("DAY 28 — AUTOMATION AND SCRIPTING COMPLETED")

print("=" * 65)

print("""
Today we studied:

1. Scripts vs Applications
2. Anatomy of a Good Script
3. sys.argv and argparse
4. Flags, Options and Defaults
5. Environment Variables
6. Working Directory and Path Handling
7. File Reading and Writing
8. Listing, Copying, Moving, Renaming
9. Temporary Directories
10. Directory Walking
11. Timestamps and Timestamped Filenames
12. subprocess Execution and Output Capture
13. Exit Codes
14. Logging in Scripts
15. Dry-Run Mode
16. Idempotent Automation
17. Batch Processing
18. Report Generation
19. Scheduling Concepts
20. Testing Scripts

NEXT:
DAY 29 — PYTHON WEB DEVELOPMENT WITH FLASK.
""")

print("=" * 65)

temp_root.cleanup()
logger.info("Temporary workspace cleaned up.")
