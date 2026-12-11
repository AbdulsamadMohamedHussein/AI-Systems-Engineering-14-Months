<div align="center">

<img src="https://img.shields.io/badge/AI_SYSTEMS_ENGINEERING-DAY_22-2563EB?style=for-the-badge&logo=python&logoColor=white" />

# 💾 DAY 22 — FILE HANDLING AND DATA PERSISTENCE

### TEXT · CSV · JSON · BINARY · ATOMIC WRITES · PERSISTENCE LAYERS

<img src="https://img.shields.io/badge/PYTHON-FILE_IO-3776AB?style=for-the-badge&logo=python&logoColor=white" />
<img src="https://img.shields.io/badge/SOFTWARE_ENGINEERING-PERSISTENCE-8B5CF6?style=for-the-badge" />
<img src="https://img.shields.io/badge/MONTH_01-DAY_22-16A34A?style=for-the-badge" />

<br>

**WRITE · READ · PARSE · STORE · PROTECT · RECOVER**

*Moving from memory-only programs
to applications that remember.*

</div>

---

# 📚 TABLE OF CONTENTS

1. Learning Objectives
2. Why Persistence Matters
3. What Is a File
4. Text vs Binary Files
5. File Modes
6. The `with` Statement
7. Writing Text Files
8. Reading Text Files
9. Appending Data
10. Reading Line by Line
11. Encoding and UTF-8
12. Newlines and Cross-Platform Files
13. Working with Paths
14. Creating and Removing Directories
15. Listing Files
16. Copying, Moving and Renaming
17. File Metadata
18. Binary Files
19. CSV Files
20. Writing CSV
21. Reading CSV
22. CSV with Dictionaries
23. JSON Files
24. Writing JSON
25. Reading JSON
26. JSON vs CSV
27. Serialisation Concepts
28. Pickle and Its Risks
29. Atomic Writes
30. Temporary Files
31. File Locking
32. Error Handling for Files
33. Validating File Content
34. Large Files and Streaming
35. Memory-Efficient Reading
36. Data Persistence Patterns
37. Repository Pattern with JSON
38. Repository Pattern with CSV
39. Persistence Layer Architecture
40. Configuration for Data Paths
41. Backups
42. Data Integrity
43. Security Considerations
44. Testing File Operations
45. Using `tempfile` in Tests
46. Cleaning Up Test Data
47. Performance Considerations
48. Practical Project — Persistent Student Repository
49. Exercises
50. Assessment
51. Revision Notes
52. Connection to AI Engineering
53. Completion Checklist

---

# 01. 🎯 LEARNING OBJECTIVES

Welcome to Day 22.

On Day 21 we built a complete project
with an in-memory repository.

Memory disappears when the program closes.

Today we make data **persistent**.

## Learning Outcomes

By the end of this lesson, we should be able to:

- Explain text and binary files.
- Use file modes correctly.
- Read and write files safely with `with`.
- Handle encoding properly.
- Work with paths using `pathlib`.
- Create, list, move and delete files.
- Write and read CSV files.
- Write and read JSON files.
- Handle binary data.
- Perform atomic writes.
- Use temporary files and directories.
- Handle file errors gracefully.
- Validate file content.
- Stream large files.
- Build a persistence layer.
- Test file operations safely.

## Engineering Objectives

The objective is not merely to save data.

The objective is to save data **correctly**:

- Without corruption.
- Without losing information.
- Without leaking secrets.
- Without breaking on other operating systems.

Persistence turns a script into a tool.

---

# 02. 🧠 WHY PERSISTENCE MATTERS

Programs process data.

Users expect that data to survive:

- Closing the application.
- Restarting the computer.
- Running the program tomorrow.

## Without Persistence

```text
Start → Add data → Close → Data lost
```

## With Persistence

```text
Start → Load data → Use data → Save data → Close
```

Persistence enables:

- History.
- Reports.
- Reuse.
- Recovery.
- Integration with other systems.

Memory is temporary. Files are durable.

---

# 03. 📄 WHAT IS A FILE

A file is a named sequence of bytes
stored on a storage device.

## Parts of a File

| Part | Example |
|---|---|
| Directory | `data/` |
| Name | `students` |
| Extension | `.csv` |
| Content | Text or bytes |

## Files Are Managed by the Operating System

Python asks the operating system to:

- Open a file.
- Read from it.
- Write to it.
- Close it.

Always close what you open.

---

# 04. 🔤 TEXT VS BINARY FILES

## Text Files

Store characters encoded as bytes.

Examples:

- `.txt`
- `.csv`
- `.json`
- `.md`
- `.py`

```python
with open("notes.txt", "w", encoding="utf-8") as file:
    file.write("Hello")
```

## Binary Files

Store raw bytes.

Examples:

- `.png`
- `.jpg`
- `.pdf`
- `.zip`
- `.pkl`

```python
with open("image.png", "rb") as file:
    data = file.read()
```

## Rule

Use text mode for human-readable data.

Use binary mode for anything else.

---

# 05. 🚪 FILE MODES

| Mode | Meaning |
|---|---|
| `"r"` | Read (default) |
| `"w"` | Write (truncates) |
| `"a"` | Append |
| `"x"` | Create, fail if exists |
| `"b"` | Binary |
| `"t"` | Text (default) |
| `"r+"` | Read and write |

## Combinations

```python
open("file.txt", "r", encoding="utf-8")
open("file.txt", "w", encoding="utf-8")
open("file.txt", "a", encoding="utf-8")
open("image.png", "rb")
```

## Warning

Mode `"w"` erases the existing file immediately.

Use `"a"` to add without destroying data.

---

# 06. 🧹 THE `with` STATEMENT

Always prefer `with` for file operations.

```python
with open("notes.txt", "w", encoding="utf-8") as file:
    file.write("Hello, world.")
```

## Why

- Guarantees the file is closed.
- Closes even when an error occurs.
- Cleaner code.

## Without `with`

```python
file = open("notes.txt", "w", encoding="utf-8")
try:
    file.write("Hello")
finally:
    file.close()
```

`with` performs this automatically.

---

# 07. ✍️ WRITING TEXT FILES

```python
with open("notes.txt", "w", encoding="utf-8") as file:
    file.write("First line\n")
    file.write("Second line\n")
```

## Overwriting

Mode `"w"` replaces the entire file.

## Writing Multiple Lines

```python
lines = ["First\n", "Second\n", "Third\n"]

with open("notes.txt", "w", encoding="utf-8") as file:
    file.writelines(lines)
```

`writelines` does not add newlines automatically.

---

# 08. 📖 READING TEXT FILES

## Read Everything

```python
with open("notes.txt", "r", encoding="utf-8") as file:
    content = file.read()
```

## Read One Line

```python
with open("notes.txt", "r", encoding="utf-8") as file:
    first_line = file.readline()
```

## Read All Lines

```python
with open("notes.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()
```

`readlines` loads the whole file into memory.

For large files, iterate instead.

---

# 09. ➕ APPENDING DATA

```python
with open("notes.txt", "a", encoding="utf-8") as file:
    file.write("Another line\n")
```

## Append Behaviour

- Keeps existing content.
- Adds new content at the end.
- Creates the file if missing.

Append is useful for logs and journals.

---

# 10. 🔁 READING LINE BY LINE

```python
with open("notes.txt", "r", encoding="utf-8") as file:
    for line in file:
        print(line.strip())
```

## Why Iterate

- Memory efficient.
- Works for huge files.
- Simple and readable.

This is the preferred way to process large text files.

---

# 11. 🌍 ENCODING AND UTF-8

An encoding maps characters to bytes.

## Common Encodings

| Encoding | Use |
|---|---|
| `utf-8` | Modern default |
| `ascii` | English only |
| `latin-1` | Legacy |
| `utf-16` | Some Windows files |

## Always Specify Encoding

```python
with open("notes.txt", "w", encoding="utf-8") as file:
    file.write("こんにちは")
```

## Why

Default encodings differ by platform.

Explicit `utf-8` makes behaviour predictable.

Encoding bugs are common and confusing.

---

# 12. ↩️ NEWLINES AND CROSS-PLATFORM FILES

Different systems use different newline characters.

| System | Newline |
|---|---|
| Windows | `\r\n` |
| Linux / macOS | `\n` |

## Text Mode Handles Translation

Python translates newlines automatically in text mode.

## CSV Caveat

For CSV files, open with `newline=""`:

```python
with open("data.csv", "w", encoding="utf-8", newline="") as file:
    ...
```

This prevents doubled newlines on Windows.

---

# 13. 🗺️ WORKING WITH PATHS

`pathlib` provides an object-oriented path API.

```python
from pathlib import Path

path = Path("data") / "students.csv"

print(path.name)
print(path.suffix)
print(path.parent)
print(path.exists())
```

## Why `pathlib`

- Cross-platform.
- Readable.
- Safe path joining.
- Rich methods.

Prefer `pathlib` over string concatenation.

---

# 14. 📁 CREATING AND REMOVING DIRECTORIES

```python
from pathlib import Path

directory = Path("data")

directory.mkdir(parents=True, exist_ok=True)
```

## Removing

```python
import shutil

shutil.rmtree("data", ignore_errors=True)
```

## Notes

- `parents=True` creates missing parents.
- `exist_ok=True` avoids errors if it exists.
- `rmtree` is powerful and dangerous.

Be careful with deletion.

---

# 15. 📃 LISTING FILES

```python
from pathlib import Path

for path in Path("data").iterdir():
    print(path.name)
```

## Filter by Pattern

```python
for path in Path("data").glob("*.csv"):
    print(path.name)
```

## Recursive Search

```python
for path in Path("data").rglob("*.json"):
    print(path)
```

Useful for batch processing.

---

# 16. 📦 COPYING, MOVING AND RENAMING

```python
import shutil

shutil.copy("source.txt", "backup.txt")
shutil.move("old.txt", "archive/old.txt")
```

## With `pathlib`

```python
from pathlib import Path

Path("old.txt").rename("new.txt")
```

## Guidance

- Copy for backups.
- Move for organisation.
- Rename for clarity.
- Never overwrite without checking.

---

# 17. 🏷️ FILE METADATA

```python
from pathlib import Path

path = Path("notes.txt")
stat = path.stat()

print(stat.st_size)
print(stat.st_mtime)
```

## Useful Metadata

| Field | Meaning |
|---|---|
| `st_size` | Size in bytes |
| `st_mtime` | Last modified time |
| `st_ctime` | Creation/change time |

Metadata supports reporting and monitoring.

---

# 18. 🧱 BINARY FILES

```python
data = bytes([0, 1, 2, 3, 255])

with open("binary.bin", "wb") as file:
    file.write(data)
```

Reading:

```python
with open("binary.bin", "rb") as file:
    content = file.read()

print(content)
```

## When to Use Binary Mode

- Images.
- Audio.
- Compressed archives.
- Serialised models.

Never decode binary data as text.

---

# 19. 📊 CSV FILES

CSV stands for Comma-Separated Values.

Example:

```text
student_id,name,course
1,Ahmed,Artificial Intelligence
2,Fatima,Data Engineering
```

## Why CSV

- Simple.
- Human-readable.
- Supported everywhere.
- Good for tables and reports.

## Limitations

- No nested structures.
- Limited type information.
- Quoting rules can be subtle.

Use CSV for flat tabular data.

---

# 20. ✍️ WRITING CSV

```python
import csv

rows = [
    {"student_id": 1, "name": "Ahmed", "course": "AI"},
    {"student_id": 2, "name": "Fatima", "course": "Data"},
]

with open("students.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["student_id", "name", "course"],
    )
    writer.writeheader()
    writer.writerows(rows)
```

## Why `DictWriter`

- Named columns.
- Clear code.
- Fewer mistakes.

Always include `newline=""`.

---

# 21. 📖 READING CSV

```python
import csv

with open("students.csv", "r", encoding="utf-8", newline="") as file:
    reader = csv.reader(file)

    for row in reader:
        print(row)
```

## Result

Each row is a list of strings.

Numeric values must be converted manually.

---

# 22. 🧾 CSV WITH DICTIONARIES

```python
import csv

with open("students.csv", "r", encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        print(row["name"], row["course"])
```

## Benefits

- Access by column name.
- More readable.
- Less error-prone.

`DictReader` is usually the better choice.

---

# 23. 🧾 JSON FILES

JSON stores structured data.

```json
{
  "students": [
    {"student_id": 1, "name": "Ahmed", "course": "AI"},
    {"student_id": 2, "name": "Fatima", "course": "Data"}
  ]
}
```

## Why JSON

- Nested structures.
- Language-independent.
- Standard for APIs.
- Easy to read.

JSON is the default for structured configuration and data exchange.

---

# 24. ✍️ WRITING JSON

```python
import json

data = {
    "students": [
        {"student_id": 1, "name": "Ahmed", "course": "AI"},
    ]
}

with open("students.json", "w", encoding="utf-8") as file:
    json.dump(data, file, indent=2)
```

## Options

| Option | Effect |
|---|---|
| `indent=2` | Pretty printing |
| `ensure_ascii=False` | Keep Unicode readable |
| `sort_keys=True` | Stable key order |

---

# 25. 📖 READING JSON

```python
import json

with open("students.json", "r", encoding="utf-8") as file:
    data = json.load(file)

for student in data["students"]:
    print(student["name"])
```

## Error Handling

```python
try:
    with open("students.json", "r", encoding="utf-8") as file:
        data = json.load(file)
except FileNotFoundError:
    data = {"students": []}
except json.JSONDecodeError as error:
    print("Invalid JSON:", error)
```

Never trust file contents blindly.

---

# 26. ⚖️ JSON VS CSV

| Feature | CSV | JSON |
|---|---|---|
| Flat tables | Excellent | Good |
| Nested data | Poor | Excellent |
| Human readable | Yes | Yes |
| File size | Smaller | Larger |
| Type information | None | Basic |
| API compatibility | Limited | Strong |

## Guidance

- CSV for spreadsheets and reports.
- JSON for structured data and configuration.
- Use a database for complex querying.

---

# 27. 🔄 SERIALISATION CONCEPTS

Serialisation converts objects to a storable format.

Deserialisation converts them back.

```text
Object → serialise → bytes/text → file
File → deserialise → object
```

## Examples

- Dataclass to JSON dictionary.
- Dictionary to JSON text.
- Model to binary format.

## Principle

Keep serialisation logic separate from business logic.

---

# 28. 🥒 PICKLE AND ITS RISKS

`pickle` serialises Python objects directly.

```python
import pickle

with open("data.pkl", "wb") as file:
    pickle.dump({"a": 1}, file)
```

## Warning

Never unpickle data from untrusted sources.

Pickle can execute arbitrary code.

## Prefer

- JSON for data exchange.
- CSV for tables.
- Database for persistence.
- `pickle` only for trusted, internal, short-lived data.

---

# 29. 🛡️ ATOMIC WRITES

A crash during writing can corrupt a file.

Atomic writes prevent half-written files.

```python
from pathlib import Path
import os

def atomic_write(path: Path, content: str) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(content, encoding="utf-8")
    os.replace(temporary, path)
```

`os.replace` is atomic on most systems.

## Why It Matters

- Prevents data loss.
- Prevents partial files.
- Keeps readers safe.

Use atomic writes for important data.

---

# 30. 🗂️ TEMPORARY FILES

Temporary files are useful for tests and intermediate work.

```python
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as directory:
    path = Path(directory) / "test.txt"
    path.write_text("data", encoding="utf-8")
    print(path.read_text(encoding="utf-8"))
```

## Benefits

- Automatic cleanup.
- No pollution of real data.
- Safe for tests.

---

# 31. 🔒 FILE LOCKING

Multiple processes may write the same file.

File locking prevents corruption.

## Simple Strategy

- Use unique temporary files.
- Replace atomically.
- Avoid concurrent writers.
- Use a database for heavy concurrency.

Python's `filelock` package provides cross-platform locks.

Locking is a design consideration, not an afterthought.

---

# 32. 🚨 ERROR HANDLING FOR FILES

Files fail in predictable ways.

```python
try:
    with open("data.csv", "r", encoding="utf-8") as file:
        content = file.read()
except FileNotFoundError:
    print("File is missing.")
except PermissionError:
    print("Permission denied.")
except UnicodeDecodeError:
    print("Wrong encoding.")
```

## Common File Errors

| Error | Cause |
|---|---|
| `FileNotFoundError` | Path does not exist |
| `PermissionError` | Access denied |
| `IsADirectoryError` | Expected a file |
| `UnicodeDecodeError` | Wrong encoding |
| `OSError` | Low-level failure |

Handle these explicitly, not with a silent `except`.

---

# 33. ✅ VALIDATING FILE CONTENT

A file can exist and still be wrong.

```python
def load_students(path):
    with open(path, "r", encoding="utf-8") as file:
        data = json.load(file)

    if not isinstance(data, list):
        raise ValueError("Expected a list of students.")

    for item in data:
        if "name" not in item:
            raise ValueError("Student is missing a name.")

    return data
```

## Validate

- Structure.
- Required fields.
- Data types.
- Ranges.

Existence is not validity.

---

# 34. 📏 LARGE FILES AND STREAMING

Do not load huge files into memory.

## Bad

```python
with open("huge.log", "r", encoding="utf-8") as file:
    lines = file.readlines()
```

## Good

```python
with open("huge.log", "r", encoding="utf-8") as file:
    for line in file:
        process(line)
```

Streaming keeps memory usage stable.

---

# 35. 🧠 MEMORY-EFFICIENT READING

## Chunked Reading

```python
with open("large.bin", "rb") as file:
    while True:
        chunk = file.read(8192)

        if not chunk:
            break

        process(chunk)
```

## Generators

```python
def read_lines(path):
    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            yield line.strip()
```

Process data as it arrives.

---

# 36. 🏗️ DATA PERSISTENCE PATTERNS

Persistence can be implemented in several ways.

| Pattern | Complexity | Use Case |
|---|---|---|
| Plain text | Low | Logs and notes |
| CSV | Low | Tables and exports |
| JSON | Medium | Structured data |
| SQLite | Medium | Relational data |
| Server database | High | Multi-user systems |

## Principle

Hide persistence behind a repository interface.

The rest of the application should not care
where data is stored.

---

# 37. 🗄️ REPOSITORY PATTERN WITH JSON

```python
class JsonStudentRepository:
    def __init__(self, path):
        self.path = path

        if not self.path.exists():
            self._save([])

    def _load(self):
        return json.loads(self.path.read_text(encoding="utf-8"))

    def _save(self, rows):
        self.path.write_text(
            json.dumps(rows, indent=2),
            encoding="utf-8",
        )

    def add(self, student):
        rows = self._load()
        rows.append(student.__dict__)
        self._save(rows)
```

## Benefits

- Data survives restarts.
- Service layer unchanged.
- Easy to test with temporary paths.

---

# 38. 🗄️ REPOSITORY PATTERN WITH CSV

A CSV repository is useful for exports and imports.

```python
def export_csv(students, path):
    with open(path, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["student_id", "name", "course"],
        )
        writer.writeheader()
        writer.writerows(students)
```

## When to Use CSV

- Interchange with spreadsheets.
- Simple reports.
- Manual inspection.

Use CSV as an export format,
not always as the primary store.

---

# 39. 🏛️ PERSISTENCE LAYER ARCHITECTURE

```text
Presentation
     ↓
Services
     ↓
Repository Interface
     ↓
JSON / CSV / SQLite
```

## Rules

- Services depend on the interface.
- Repositories handle storage details.
- Storage can be replaced.
- Persistence failures are handled explicitly.

This keeps storage concerns isolated.

---

# 40. ⚙️ CONFIGURATION FOR DATA PATHS

```python
from dataclasses import dataclass
import os

@dataclass(frozen=True)
class Settings:
    data_dir: str = os.environ.get("DATA_DIR", "data")
    students_file: str = os.environ.get("STUDENTS_FILE", "students.json")
```

## Why

- Different paths per environment.
- Tests use temporary directories.
- Production uses configured storage.

Never hard-code file paths everywhere.

---

# 41. 🗃️ BACKUPS

Before risky operations, back up.

```python
import shutil

shutil.copy("students.json", "students.backup.json")
```

## Backup Strategies

- Copy before large changes.
- Keep timestamped versions.
- Store backups separately.
- Verify backups restore correctly.

A backup that cannot be restored is not a backup.

---

# 42. 🧩 DATA INTEGRITY

Ensure stored data remains correct.

## Techniques

- Validate before saving.
- Use atomic writes.
- Keep one source of truth.
- Avoid partial updates.
- Use transactions with databases.

## Signs of Trouble

- Duplicate IDs.
- Missing fields.
- Corrupted JSON.
- Truncated files.

Integrity is designed, not hoped for.

---

# 43. 🔐 SECURITY CONSIDERATIONS

- Never store secrets in data files.
- Set restrictive file permissions.
- Do not trust paths from user input.
- Avoid path traversal.
- Do not unpickle untrusted data.
- Sanitise data before display.
- Encrypt sensitive information.

## Path Traversal Example

```python
user_path = "../../etc/passwd"
```

Validate and restrict paths.

---

# 44. 🧪 TESTING FILE OPERATIONS

Tests should never touch real data.

```python
import tempfile
import unittest
from pathlib import Path

class TestJsonRepository(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.path = Path(self.temporary.name) / "students.json"
        self.repository = JsonStudentRepository(self.path)

    def tearDown(self):
        self.temporary.cleanup()
```

Temporary directories keep tests isolated.

---

# 45. 🧰 USING `tempfile` IN TESTS

```python
with tempfile.TemporaryDirectory() as directory:
    path = Path(directory) / "data.json"
    path.write_text("[]", encoding="utf-8")

    repository = JsonStudentRepository(path)
    self.assertEqual(repository.list_all(), [])
```

## Benefits

- Clean environment.
- No leftover files.
- Parallel-safe.
- Repeatable.

Tests must not depend on machine state.

---

# 46. 🧽 CLEANING UP TEST DATA

- Use `TemporaryDirectory` for automatic cleanup.
- Never write to the project data folder in tests.
- Remove fixtures after use.
- Keep tests deterministic.

Clean tests run anywhere.

---

# 47. ⚡ PERFORMANCE CONSIDERATIONS

## File Operation Costs

| Operation | Relative Cost |
|---|---|
| Memory access | Very low |
| Reading small file | Low |
| Writing small file | Low |
| Many small writes | High |
| Large file reads | High |

## Improvements

- Batch writes.
- Use streaming.
- Cache frequently read data.
- Avoid reopening files repeatedly.
- Use a database for heavy queries.

Measure before optimising.

---

# 48. 🏗️ PRACTICAL PROJECT — PERSISTENT STUDENT REPOSITORY

## Goal

Add persistence to the Day 21 project.

## Requirements

1. Store students in a JSON file.
2. Load students on startup.
3. Save after every change.
4. Export students to CSV.
5. Validate loaded data.
6. Handle missing or corrupt files.
7. Write tests using temporary directories.

## Acceptance Criteria

- Data survives program restarts.
- Corrupt files produce clear errors.
- Services remain unchanged.
- Tests do not touch real data.
- Writes are atomic.

---

# 49. 🏋️ EXERCISES

## Exercise 1

Write and read a text file.

## Exercise 2

Append log entries with timestamps.

## Exercise 3

Read a large file line by line.

## Exercise 4

Write a CSV file from a list of dictionaries.

## Exercise 5

Read a CSV file with `DictReader`.

## Exercise 6

Save and load a dictionary as JSON.

## Exercise 7

Implement an atomic write helper.

## Exercise 8

Build a JSON repository for students.

## Exercise 9

Export the repository to CSV.

## Exercise 10

Write tests using `TemporaryDirectory`.

---

# 50. 📊 ASSESSMENT

Answer the following.

1. What is the difference between text and binary files?
2. What does mode `"w"` do to an existing file?
3. Why use `with` for files?
4. Why is `utf-8` recommended?
5. Why does CSV need `newline=""`?
6. What does `pathlib` provide?
7. When should we use JSON instead of CSV?
8. Why is `pickle` dangerous?
9. What is an atomic write?
10. How do temporary directories help tests?
11. How do we stream large files?
12. Why validate file content?

## Self-Assessment

| Skill | Rating (1–10) |
|---|---|
| Reading/writing text | |
| Encoding | |
| `pathlib` | |
| CSV | |
| JSON | |
| Binary files | |
| Atomic writes | |
| Error handling | |
| Testing file operations | |

---

# 51. 📝 REVISION NOTES

## Key Ideas

- Always close files with `with`.
- Always specify encoding.
- Use `pathlib` for paths.
- CSV for tables, JSON for structures.
- Validate loaded data.
- Write atomically.
- Test with temporary directories.
- Hide storage behind repositories.

## Quick Reference

```text
"r" / "w" / "a" / "x"  → file modes
"b"                     → binary mode
encoding="utf-8"        → predictable text
newline=""              → correct CSV
pathlib.Path            → safe paths
csv.DictWriter/Reader   → table data
json.dump / json.load   → structured data
os.replace              → atomic replace
tempfile.TemporaryDirectory → clean tests
```

---

# 52. 🤖 CONNECTION TO AI ENGINEERING

AI systems depend on persistent data.

| Data | Storage |
|---|---|
| Datasets | CSV, Parquet, JSON |
| Model configs | JSON, YAML |
| Metrics | CSV, database |
| Embeddings | Vector database |
| Logs | Text, JSON lines |
| Artifacts | Binary files |
| Checkpoints | Binary formats |

## Why It Matters

- Reproducible experiments require saved configs.
- Evaluation requires stored metrics.
- RAG requires persisted documents and embeddings.
- Deployment requires stable configuration.

Persistent, validated data is the foundation
of reliable AI systems.

---

# 53. ✅ COMPLETION CHECKLIST

- [ ] I can explain text and binary files.
- [ ] I use file modes correctly.
- [ ] I always use `with`.
- [ ] I specify `utf-8` encoding.
- [ ] I can work with `pathlib` paths.
- [ ] I can create, list and delete files.
- [ ] I can write and read CSV.
- [ ] I can write and read JSON.
- [ ] I can handle binary data.
- [ ] I can perform atomic writes.
- [ ] I can use temporary files.
- [ ] I handle file errors explicitly.
- [ ] I validate file content.
- [ ] I stream large files.
- [ ] I can build a JSON repository.
- [ ] I test file operations safely.

---

<div align="center">

# WRITE. READ. PARSE. STORE. PROTECT. RECOVER.

### Day 22 — File Handling and Data Persistence

*Applications that remember
are applications that matter.*

</div>
