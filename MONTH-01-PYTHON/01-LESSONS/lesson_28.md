<div align="center">

<img src="https://img.shields.io/badge/AI_SYSTEMS_ENGINEERING-DAY_28-2563EB?style=for-the-badge&logo=python&logoColor=white" />

# 🤖 DAY 28 — PYTHON AUTOMATION AND SCRIPTING

### CLI · ARGPARSE · FILE OPERATIONS · SUBPROCESS · SCHEDULING · EXIT CODES

<img src="https://img.shields.io/badge/PYTHON-AUTOMATION-3776AB?style=for-the-badge&logo=python&logoColor=white" />
<img src="https://img.shields.io/badge/SOFTWARE_ENGINEERING-SCRIPTING-8B5CF6?style=for-the-badge" />
<img src="https://img.shields.io/badge/MONTH_01-DAY_28-16A34A?style=for-the-badge" />

<br>

**PARSE · ORGANISE · EXECUTE · SCHEDULE · REPORT**

*Moving from programs that wait for users
to programs that work while nobody watches.*

</div>

---

# 📚 TABLE OF CONTENTS

1. Learning Objectives
2. Why Automation Matters
3. Scripts vs Applications
4. Anatomy of a Good Script
5. Command-Line Arguments
6. `sys.argv` Basics
7. `argparse`
8. Flags, Options and Defaults
9. Environment Variables
10. Working Directory
11. Path Handling
12. Reading and Writing Files
13. Listing and Matching Files
14. Copying and Moving
15. Renaming and Cleanup
16. Temporary Files
17. Directory Walking
18. Timestamps and Dates
19. Timestamped Filenames
20. Running External Programs
21. `subprocess` Safety
22. Capturing Output
23. Exit Codes
24. Logging in Scripts
25. Progress Reporting
26. Dry-Run Mode
27. Idempotent Automation
28. Error Handling in Scripts
29. Configuration Files
30. Scheduled Tasks
31. Cron and Task Scheduler
32. Batch Processing
33. Report Generation
34. Packaging Scripts
35. Testing Scripts
36. Security in Automation
37. Common Mistakes
38. Best Practices
39. Practical Project — File Organiser CLI
40. Exercises
41. Assessment
42. Revision Notes
43. Connection to AI Engineering
44. Completion Checklist

---

# 01. 🎯 LEARNING OBJECTIVES

Welcome to Day 28.

Month 01 ends with the skill that makes everything else compound:
**making the computer do repetitive work for you**.

Data cleanup, file organisation, report generation,
pipeline triggering — all of it is automation.

## Learning Outcomes

By the end of this lesson, we should be able to:

- Explain what makes a script different from an application.
- Structure a script professionally.
- Parse CLI arguments with `argparse`.
- Use flags, options and defaults.
- Read environment variables safely.
- Navigate and modify the file system.
- Copy, move, rename and clean up files.
- Use temporary files and directories.
- Walk directory trees.
- Format timestamps and build timestamped filenames.
- Run external programs with `subprocess`.
- Capture output and handle failures.
- Set meaningful exit codes.
- Log script activity.
- Build dry-run modes.
- Make automation idempotent.
- Schedule scripts.
- Generate reports.
- Test automation logic.

## Engineering Objectives

The objective is not to write quick-and-dirty scripts.

The objective is automation that is:

- Predictable.
- Repeatable.
- Safe to re-run.
- Observable.
- Trustworthy enough to run unattended.

An automation script is a system with one user: the future.

---

# 02. 🧠 WHY AUTOMATION MATTERS

## Manual Work Costs

- Time, every single time.
- Mistakes that vary.
- Knowledge trapped in one person's head.

## Automated Work Costs

- One build effort.
- Consistent execution.
- Documented, reviewable logic.

## What Engineers Automate

| Task | Tool |
|---|---|
| File organisation | `pathlib`, `shutil` |
| Data downloads | `requests` |
| Report generation | Templates + files |
| Backups | Copy + schedule |
| Environment setup | Scripts |
| Pipeline triggers | Schedulers |

## Rule of Three

If you do something manually three times,
automate it the fourth time.

---

# 03. ⚖️ SCRIPTS VS APPLICATIONS

| Aspect | Script | Application |
|---|---|---|
| Lifetime | One run | Long-running |
| Interface | CLI | GUI / API |
| State | Usually stateless | Persistent |
| Users | You | Many |
| Length | 20–200 lines | Thousands |

## The Grey Zone

Scripts grow into applications.

The habits are the same:

- Clear structure.
- Error handling.
- Logging.
- Tests.

Write scripts as if they will grow — they often do.

---

# 04. 🧱 ANATOMY OF A GOOD SCRIPT

```python
#!/usr/bin/env python3
"""Organise files in a directory by type."""

import argparse
import logging
import sys

logger = logging.getLogger(__name__)


def organise(directory, dry_run=False):
    ...


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory")
    parser.add_argument("--dry-run", action="store_true")

    args = parser.parse_args(argv)
    logging.basicConfig(level=logging.INFO)

    try:
        organise(args.directory, dry_run=args.dry_run)
    except Exception as error:
        logger.error("Failed: %s", error)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
```

## Key Parts

| Part | Purpose |
|---|---|
| Shebang | Direct execution on Unix |
| Docstring | Self-documenting help |
| `argparse` | Interface definition |
| `main(argv)` | Testable entry point |
| Exit code | Machine-readable result |
| Logging | Observability |

---

# 05. ⌨️ COMMAND-LINE ARGUMENTS

A script's interface is its arguments.

```text
python organiser.py ~/Downloads --dry-run --verbose
```

## Argument Types

| Type | Example | Meaning |
|---|---|---|
| Positional | `~/Downloads` | Required input |
| Option | `--dry-run` | Boolean flag |
| Option with value | `--limit 100` | Configurable value |
| Default | `--type pdf` | Optional behaviour |

Good interfaces are discoverable via `--help`.

---

# 06. 📥 `SYS.ARGV` BASICS

```python
import sys

print(sys.argv)
```

```text
python demo.py one two
['demo.py', 'one', 'two']
```

## Problems with Raw `argv`

- Manual type conversion.
- Manual validation.
- No help text.
- Fragile ordering.

`sys.argv` is fine for 0–1 arguments.
Beyond that, use `argparse`.

---

# 07. 🧰 `ARGPARSE`

```python
import argparse

parser = argparse.ArgumentParser(
    description="Organise files by extension.",
)

parser.add_argument("source", help="Directory to organise")
parser.add_argument("--dry-run", action="store_true")
parser.add_argument("--limit", type=int, default=10)

args = parser.parse_args()
```

## What You Get Free

- `--help` generation.
- Type conversion.
- Error messages for bad input.
- Consistent naming (`dry_run` from `--dry-run`).

`argparse` ships with Python. No installation needed.

---

# 08. 🚩 FLAGS, OPTIONS AND DEFAULTS

```python
parser.add_argument("--verbose", action="store_true")
parser.add_argument("--output", default="report.txt")
parser.add_argument("--workers", type=int, default=4)
parser.add_argument("--format", choices=["json", "csv"], default="json")
```

## Patterns

| Pattern | Use |
|---|---|
| `action="store_true"` | Switches |
| `default=` | Sensible fallbacks |
| `type=` | Conversion and validation |
| `choices=` | Enumerated values |

## Rule

Defaults make scripts usable with zero arguments.
Flags make them flexible without editing code.

---

# 09. 🌍 ENVIRONMENT VARIABLES

```python
import os

api_key = os.environ["API_KEY"]            # raises if missing
timeout = os.getenv("TIMEOUT", "30")       # returns None/default if missing
```

## Uses

- Secrets (never in code).
- Machine-specific paths.
- Behaviour toggles.

## Rule

Required values use `os.environ[...]` so the script
fails fast with a clear error.

Optional values use `os.getenv(...)` with a default.

---

# 10. 📂 WORKING DIRECTORY

```python
from pathlib import Path

current = Path.cwd()
script_dir = Path(__file__).resolve().parent
```

## Why It Matters

Relative paths depend on where the script is launched from.

## Rule

Resolve paths relative to `Path(__file__)` or
accept them as arguments.

Never assume the working directory.

---

# 11. 🛣️ PATH HANDLING

`pathlib` replaces string path surgery.

```python
from pathlib import Path

path = Path("data") / "reports" / "2026-12-14.csv"

print(path.name)       # 2026-12-14.csv
print(path.stem)       # 2026-12-14
print(path.suffix)     # .csv
print(path.parent)     # data/reports

print(path.exists())
print(path.is_file())
print(path.is_dir())
```

## Methods

| Method | Purpose |
|---|---|
| `mkdir(parents=True, exist_ok=True)` | Create safely |
| `resolve()` | Absolute path |
| `glob("*.csv")` | Pattern match |
| `unlink(missing_ok=True)` | Delete file |
| `stat()` | Size, timestamps |

Path objects are the modern standard.

---

# 12. 📄 READING AND WRITING FILES

```python
from pathlib import Path

path = Path("notes.txt")

path.write_text("Hello", encoding="utf-8")
text = path.read_text(encoding="utf-8")

path.write_bytes(b"\x00\x01")
data = path.read_bytes()
```

## Appending

```python
with path.open("a", encoding="utf-8") as file:
    file.write("more\n")
```

## Rules

- Always pass `encoding="utf-8"`.
- Always use `with` for writes you must flush.
- Check `exists()` before reading user-supplied paths.

---

# 13. 🔍 LISTING AND MATCHING FILES

```python
from pathlib import Path

root = Path("downloads")

pdfs = list(root.glob("*.pdf"))
all_files = list(root.rglob("*"))          # recursive
```

## Patterns

| Pattern | Matches |
|---|---|
| `*.csv` | Extension |
| `report_*.txt` | Prefix |
| `2026-*/*.pdf` | Nested pattern |
| `**/*` | Everything, recursive |

## Sorting

```python
files = sorted(root.glob("*.log"), key=lambda p: p.stat().st_mtime)
```

Sort by name, size or modification time.

---

# 14. 📋 COPYING AND MOVING

```python
import shutil

shutil.copy(source, destination)          # file contents
shutil.copy2(source, destination)         # contents + metadata
shutil.copytree(source_dir, dest_dir)     # whole tree
shutil.move(source, destination)          # rename or relocate
```

## Notes

- `copy2` preserves timestamps — usually what you want.
- `move` across drives copies then deletes.
- `copytree` requires the destination not to exist
  (unless using `dirs_exist_ok=True`).

---

# 15. 🧹 RENAMING AND CLEANUP

```python
from pathlib import Path

path = Path("old name.txt")
path.rename("new_name.txt")

old = Path("temp/")
if old.exists():
    shutil.rmtree(old)
```

## Safe Deletion Checklist

- Verify the path is what you expect.
- Never delete from user-provided strings without validation.
- Prefer trash/recycle utilities for irreversible removals.
- Log every deletion.

`rmtree` does not ask for forgiveness.

---

# 16. 🗃️ TEMPORARY FILES

```python
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as tmp:
    work = Path(tmp)
    (work / "draft.txt").write_text("in progress")
    # cleaned up automatically on exit
```

## Rules

- Never hard-code temp paths like `C:\temp`.
- Temp directories clean themselves up.
- Tests should use `TemporaryDirectory`, not real folders.

Temp files are for intermediate state only.

---

# 17. 🌲 DIRECTORY WALKING

```python
from pathlib import Path

for path in Path("project").rglob("*.py"):
    print(path)
```

## Manual Walk

```python
for current_dir, subdirs, files in os.walk("project"):
    for name in files:
        print(os.path.join(current_dir, name))
```

## Pruning

```python
for current_dir, subdirs, files in os.walk("project"):
    subdirs[:] = [d for d in subdirs if d != "node_modules"]
```

Skipping irrelevant subtrees keeps walks fast.

---

# 18. 🕐 TIMESTAMPS AND DATES

```python
import time
from datetime import datetime, timedelta

now = datetime.now()
utc = datetime.utcnow()

print(now.strftime("%Y-%m-%d %H:%M:%S"))
print(now.isoformat())

yesterday = now - timedelta(days=1)
epoch = time.time()
```

## Common Formats

| Format | Example |
|---|---|
| `%Y-%m-%d` | 2026-12-14 |
| `%H:%M` | 14:30 |
| `%Y%m%d_%H%M%S` | 20261214_143000 |
| ISO 8601 | 2026-12-14T14:30:00 |

## Rule

Use ISO 8601 for anything a machine reads again.

---

# 19. 🏷️ TIMESTAMPED FILENAMES

```python
from datetime import datetime
from pathlib import Path

stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
backup = Path(f"backup_{stamp}.zip")
```

## Why

- Backups never overwrite each other.
- Files sort chronologically by name.
- Retention policies can parse the date.

This one trick prevents most "I lost my old file" disasters.

---

# 20. 🚀 RUNNING EXTERNAL PROGRAMS

```python
import subprocess

result = subprocess.run(
    ["git", "status", "--short"],
    capture_output=True,
    text=True,
    timeout=30,
    check=True,
)

print(result.stdout)
```

## Key Parameters

| Parameter | Purpose |
|---|---|
| List form | No shell injection |
| `capture_output=True` | Collect stdout/stderr |
| `text=True` | Strings instead of bytes |
| `timeout=` | Never hang |
| `check=True` | Raise on failure |

## Rule

Pass arguments as a **list**.
Shell-string form is an injection risk.

---

# 21. 🛡️ `SUBPROCESS` SAFETY

## Dangerous

```python
subprocess.run(f"convert {user_filename}", shell=True)
```

## Attack

```text
user_filename = "x.jpg; rm -rf /"
```

## Safe

```python
subprocess.run(["convert", user_filename], check=True)
```

## Additional Rules

- Validate filenames before passing them on.
- Always set `timeout`.
- Always set `check=True` or inspect `returncode`.
- Log the command you ran.

 subprocess is a door out of Python.
Guard it.

---

# 22. 📤 CAPTURING OUTPUT

```python
result = subprocess.run(
    [sys.executable, "--version"],
    capture_output=True,
    text=True,
    check=True,
)

print(result.stdout.strip())
print(result.stderr.strip())
print(result.returncode)
```

## Failure Handling

```python
try:
    result = subprocess.run(cmd, capture_output=True, text=True, check=True)
except subprocess.CalledProcessError as error:
    print("Failed:", error.returncode)
    print("Stderr:", error.stderr)
```

On failure, `stderr` is where the reason lives.

---

# 23. 🚪 EXIT CODES

```python
sys.exit(0)   # success
sys.exit(1)   # generic failure
sys.exit(2)   # usage error
```

## Convention

| Code | Meaning |
|---|---|
| `0` | Success |
| `1` | Generic failure |
| `2` | Bad arguments |
| `130` | Interrupted by user |

## Why

Schedulers, CI pipelines and other scripts
check your exit code to decide what happens next.

A script that always exits 0 is lying to its callers.

---

# 24. 🪵 LOGGING IN SCRIPTS

```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)

logger = logging.getLogger("organiser")

logger.info("Started with source=%s", source)
logger.warning("Skipped locked file: %s", path)
logger.error("Failed to move %s: %s", path, error)
```

## Script Logging Rules

- Log start, end and every meaningful action.
- Include paths and counts, not full contents.
- Use `--verbose` to switch to DEBUG.
- Log to stderr-friendly format; data goes to files.

Print is for people. Logs are for diagnosis.

---

# 25. 📊 PROGRESS REPORTING

```python
total = len(files)

for index, file in enumerate(files, 1):
    process(file)

    if index % 10 == 0 or index == total:
        logger.info("Progress: %d/%d", index, total)
```

## Options

| Method | Best For |
|---|---|
| Periodic log lines | Scheduled/unattended runs |
| `print(..., end="\r")` | Interactive terminals |
| Progress bar libraries | Long interactive jobs |

Unattended scripts need logs, not animations.

---

# 26. 🧪 DRY-RUN MODE

```python
def move_file(source, destination, dry_run=False):
    if dry_run:
        logger.info("[dry-run] would move %s -> %s", source, destination)
        return

    shutil.move(source, destination)
    logger.info("Moved %s -> %s", source, destination)
```

## Why

Destructive scripts must be previewable.

## Standard Flags

- `--dry-run` — show, do not touch.
- `--verbose` — show details.

## Rule

Test with `--dry-run` before the first real run.
Every destructive automation deserves one.

---

# 27. 🔁 IDEMPOTENT AUTOMATION

Running twice should give the same result as running once.

## Techniques

| Technique | Example |
|---|---|
| Existence checks | Skip if output exists |
| Timestamped outputs | Never overwrite |
| Atomic moves | `os.replace` |
| Unique names | Date + counter |
| `exist_ok=True` | Idempotent `mkdir` |

```python
destination = target / source.name

if destination.exists():
    logger.warning("Already exists, skipping: %s", destination)
    return
```

## Why

Scheduled jobs re-run after failures.
Idempotency turns "run twice" from a bug into a no-op.

---

# 28. 🚨 ERROR HANDLING IN SCRIPTS

```python
try:
    process(batch)
except FileNotFoundError:
    logger.error("Input missing: %s", path)
    return 1
except PermissionError:
    logger.error("Access denied: %s", path)
    return 2
except Exception:
    logger.exception("Unexpected failure")
    return 3
```

## Principles

- Fail fast on missing requirements.
- Continue per-item where sensible; count failures.
- Never swallow errors silently.
- End with a summary and a truthful exit code.
- Use `logger.exception` to keep the traceback.

Partial success must be reported, not hidden.

---

# 29. ⚙️ CONFIGURATION FILES

```python
import json

config = json.loads(Path("config.json").read_text(encoding="utf-8"))
```

## Layering

```text
defaults  <  config file  <  environment  <  CLI arguments
```

More specific sources override general ones.

## Format Choices

| Format | Strength |
|---|---|
| JSON | Universal, no comments |
| YAML | Readable, comments |
| TOML | Python-native (pyproject) |
| `.env` | Secrets |

---

# 30. ⏰ SCHEDULED TASKS

| Platform | Tool |
|---|---|
| Windows | Task Scheduler |
| Linux/macOS | `cron` |
| Anywhere, in Python | `schedule` library |
| Cloud | Workflow triggers |

## Cron Example

```text
30 2 * * *  /usr/bin/python3 /opt/scripts/backup.py >> /var/log/backup.log 2>&1
```

## In-Python Scheduling

```python
import schedule

schedule.every().day.at("02:30").do(backup)

while True:
    schedule.run_pending()
    time.sleep(60)
```

## Guidance

Prefer the OS scheduler for production;
in-process schedulers die with the process.

---

# 31. 🗓️ CRON AND TASK SCHEDULER

## Design Rules for Scheduled Scripts

1. Idempotent — jobs re-run after failure.
2. Logged — you will not be watching.
3. Exit codes — the scheduler records them.
4. Timeout — a hung job must not pile up.
5. Locking — prevent overlapping runs.

## Overlap Guard

```python
if lock_file.exists():
    logger.warning("Previous run still active; exiting.")
    sys.exit(0)

lock_file.write_text(str(os.getpid()))
try:
    run()
finally:
    lock_file.unlink(missing_ok=True)
```

A scheduled script is unattended software.
Engineer it accordingly.

---

# 32. 📦 BATCH PROCESSING

```python
def process_in_batches(items, size=100):
    for start in range(0, len(items), size):
        yield items[start:start + size]
```

## Benefits

- Bounded memory.
- Resumable progress.
- Natural checkpoints.

## Rule

Log per batch, checkpoint per batch.
A crash after batch 40 should not redo batches 1–39.

---

# 33. 📑 REPORT GENERATION

```python
report = Path(f"report_{datetime.now():%Y%m%d}.md")
report.write_text(
    "\n".join([
        "# Daily Report",
        f"Generated: {datetime.now():%Y-%m-%d %H:%M}",
        "",
        "| Metric | Value |",
        "|---|---|",
        f"| Files processed | {processed} |",
        f"| Failures | {failures} |",
    ]),
    encoding="utf-8",
)
```

## Elements

- Timestamp.
- Scope of the run.
- Counts: processed, skipped, failed.
- Links to logs.

Reports turn automation into evidence.

---

# 34. 📦 PACKAGING SCRIPTS

## Options

| Approach | When |
|---|---|
| Single file + shebang | Personal tools |
| `pip install -e .` with entry points | Shared team tools |
| `pyproject.toml` console_scripts | Distributable CLIs |

```toml
[project.scripts]
organiser = "organiser.cli:main"
```

## Rule

Once a script has tests and options,
give it a real package structure.

---

# 35. 🧪 TESTING SCRIPTS

```python
def test_organise_moves_pdfs(tmp_path):
    source = tmp_path / "docs"
    source.mkdir()
    (source / "a.pdf").write_text("x")

    organise(source, dry_run=False)

    assert (source / "pdf" / "a.pdf").exists()
```

## What to Test

- Argument parsing (`parse_args([])`).
- Core functions with temp directories.
- Dry-run performs no writes.
- Error paths return correct exit codes.
- Idempotency: run twice, same result.

`main(argv)` being callable makes everything testable.

---

# 36. 🔐 SECURITY IN AUTOMATION

- Never hard-code credentials.
- Validate all external input paths.
- Beware symlink tricks and path traversal (`..`).
- Limit subprocess arguments; no shell strings.
- Restrict file permissions.
- Least privilege for the account that runs the job.

Automation often runs with more power than any human user —
and fewer second chances.

---

# 37. ⚠️ COMMON MISTAKES

| Mistake | Consequence |
|---|---|
| Hard-coded absolute paths | Breaks on any other machine |
| No dry-run | Destructive first run |
| Not idempotent | Re-runs duplicate or destroy |
| Always exits 0 | Callers cannot detect failure |
| `print` instead of logging | No diagnosis trail |
| Missing `timeout` on subprocess | Hung jobs |
| Deleting without validation | Catastrophe |
| No summary counts | Unknown result state |

Most automation incidents are preventable by design.

---

# 38. ✅ BEST PRACTICES

- Structure: docstring, argparse, `main(argv)`, `sys.exit`.
- Resolve paths; never trust the working directory.
- UTF-8 everywhere.
- Log actions with counts.
- Dry-run for anything destructive.
- Idempotent by construction.
- Bounded subprocesses with `check=True`.
- Truthful exit codes.
- Test with `TemporaryDirectory`.
- Schedule with locking and logging.

Automation you cannot trust is worse than no automation.

---

# 39. 🏗️ PRACTICAL PROJECT — FILE ORGANISER CLI

## Goal

Build a CLI that organises a directory by file type.

## Requirements

1. Positional `source` argument.
2. `--dry-run` flag previewing actions.
3. `--copy` mode as an alternative to moving.
4. Category mapping (images, documents, data, archives).
5. Timestamped subfolder option.
6. Duplicate-safe naming (`file_1.txt`).
7. Idempotent: running twice changes nothing.
8. Summary report: moved, copied, skipped, failed.
9. Logging with a `--verbose` flag.
10. Truthful exit codes.
11. Tests using temporary directories.

## Acceptance Criteria

- First run organises the directory.
- Second run changes nothing.
- `--dry-run` writes nothing.
- Failures are counted and reported.
- Tests run offline in temp directories.

---

# 40. 🏋️ EXERCISES

## Exercise 1

Print `sys.argv` and explain each element.

## Exercise 2

Build an `argparse` interface with one positional
and two flags.

## Exercise 3

Read a required environment variable and a default one.

## Exercise 4

List all `.csv` files recursively and sort by mtime.

## Exercise 5

Copy a tree with `copytree` and metadata.

## Exercise 6

Create a timestamped backup name.

## Exercise 7

Run `python --version` via `subprocess` and capture output.

## Exercise 8

Return different exit codes for different failures.

## Exercise 9

Add `--dry-run` to a file-moving function.

## Exercise 10

Prove a script is idempotent by running it twice.

---

# 41. 📊 ASSESSMENT

Answer the following.

1. What separates a script from an application?
2. What are the parts of a good script?
3. Why prefer `argparse` over `sys.argv`?
4. How do environment variables hold secrets safely?
5. Why resolve paths instead of trusting the working directory?
6. What does `copy2` preserve that `copy` does not?
7. Why pass subprocess commands as lists?
8. What do exit codes communicate?
9. What is a dry-run and why does it matter?
10. What makes automation idempotent?
11. How do you prevent overlapping scheduled runs?
12. Why batch processing?
13. What belongs in a report?

## Self-Assessment

| Skill | Rating (1–10) |
|---|---|
| CLI design | |
| `argparse` | |
| File operations | |
| Timestamps | |
| `subprocess` | |
| Exit codes | |
| Logging | |
| Idempotency | |
| Scheduling | |
| Testing | |

---

# 42. 📝 REVISION NOTES

## Key Ideas

- Scripts are small systems; treat them that way.
- `argparse` defines the interface.
- `pathlib` for paths, `shutil` for operations.
- ISO timestamps for filenames and reports.
- Lists, not shell strings, for subprocess.
- Exit codes are the contract with callers.
- Dry-run before every destructive action.
- Idempotency makes re-runs safe.
- Log actions and summarise results.
- Test in temporary directories.

## Quick Reference

```text
argparse.ArgumentParser()   → CLI interface
add_argument("--flag", action="store_true")
Path(__file__).resolve()    → script location
Path.glob("*.csv")          → pattern match
shutil.copy2 / move         → file operations
subprocess.run([...], check=True, timeout=30)
sys.exit(0 / 1 / 2)         → exit codes
logging.basicConfig(...)    → observability
schedule.every().day.at("02:30").do(job)
```

---

# 43. 🤖 CONNECTION TO AI ENGINEERING

Automation is the skeleton of every AI pipeline.

| Task | Automation |
|---|---|
| Dataset refresh | Scheduled download + validation |
| Model training | Triggered batch jobs |
| Embedding updates | Batch processing scripts |
| Evaluation runs | CLI + reports |
| Backups of indexes | Copy + timestamp |
| Deployment | CI/CD pipelines |
| Monitoring alerts | Scheduled checks |

## Key Insight

An AI product is a chain of automations:
data in, model updated, outputs delivered —
without a human pressing buttons.

Day 28's skills are what make Months 05–14 runnable
at 2:30 in the morning.

---

# 44. ✅ COMPLETION CHECKLIST

- [ ] I can structure a professional script.
- [ ] I can build CLI interfaces with `argparse`.
- [ ] I read secrets from environment variables.
- [ ] I handle paths with `pathlib`.
- [ ] I can copy, move and clean up files safely.
- [ ] I use temporary directories correctly.
- [ ] I can walk and prune directory trees.
- [ ] I can format timestamps and name files with them.
- [ ] I run external programs with list arguments.
- [ ] I capture output and handle subprocess failures.
- [ ] I set truthful exit codes.
- [ ] I log script activity with counts.
- [ ] I provide dry-run modes.
- [ ] I build idempotent automation.
- [ ] I can schedule scripts safely.
- [ ] I can test scripts in temp directories.

---

<div align="center">

# PARSE. ORGANISE. EXECUTE. REPORT. REPEAT.

### Day 28 — Python Automation and Scripting

*The best engineer is the one
who never does the same task twice by hand.*

</div>
