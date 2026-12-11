"""
============================================================
DAY 22 — FILE HANDLING AND DATA PERSISTENCE
14-MONTH AI SYSTEMS ENGINEERING PROGRAMME

Topics:
1. File Modes
2. Writing and Reading Text
3. Appending and Reading Line by Line
4. Encoding
5. pathlib Paths
6. Listing Files
7. CSV Reading and Writing
8. JSON Reading and Writing
9. Binary Files
10. Atomic Writes
11. File Error Handling
12. JSON Repository Persistence
13. CSV Export
14. Unit Testing with tempfile

Author: Abdulsamad Mohamed Hussein
============================================================
"""

import csv
import json
import os
import shutil
import tempfile
import unittest
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Dict, List


# ==========================================================
# SECTION 1: FILE MODES
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 1: FILE MODES")
print("=" * 65)

modes = {
    "r": "read (default)",
    "w": "write (truncates)",
    "a": "append",
    "x": "create, fail if exists",
    "b": "binary",
    "t": "text (default)",
}

for mode, description in modes.items():
    print(f'"{mode}" -> {description}')


# A temporary working directory keeps the lesson clean.
work_dir = Path(tempfile.mkdtemp(prefix="day22_"))
print("\nWorking directory:", work_dir)


# ==========================================================
# SECTION 2: WRITING AND READING TEXT
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 2: WRITING AND READING TEXT")
print("=" * 65)

notes_path = work_dir / "notes.txt"

with open(notes_path, "w", encoding="utf-8") as file:
    file.write("First line\n")
    file.write("Second line\n")

with open(notes_path, "r", encoding="utf-8") as file:
    content = file.read()

print("File content:")
print(content)


# ==========================================================
# SECTION 3: APPENDING AND READING LINE BY LINE
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 3: APPENDING AND READING LINES")
print("=" * 65)

with open(notes_path, "a", encoding="utf-8") as file:
    file.write("Third line\n")

print("Lines after append:")

with open(notes_path, "r", encoding="utf-8") as file:
    for line in file:
        print("-", line.strip())


# ==========================================================
# SECTION 4: ENCODING
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 4: ENCODING")
print("=" * 65)

unicode_path = work_dir / "unicode.txt"

with open(unicode_path, "w", encoding="utf-8") as file:
    file.write("Hello — こんにちは — مرحبا")

print("Written with utf-8:")
print(unicode_path.read_text(encoding="utf-8"))


# ==========================================================
# SECTION 5: PATHLIB PATHS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 5: PATHLIB PATHS")
print("=" * 65)

data_dir = work_dir / "data"
data_dir.mkdir(parents=True, exist_ok=True)

sample_path = data_dir / "students.csv"

print("Name:", sample_path.name)
print("Suffix:", sample_path.suffix)
print("Parent:", sample_path.parent.name)
print("Exists before writing:", sample_path.exists())


# ==========================================================
# SECTION 6: LISTING FILES
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 6: LISTING FILES")
print("=" * 65)

(work_dir / "a.txt").write_text("a", encoding="utf-8")
(work_dir / "b.txt").write_text("b", encoding="utf-8")
(work_dir / "c.csv").write_text("x,y\n1,2", encoding="utf-8")

print("All files in working directory:")
for item in work_dir.iterdir():
    print("-", item.name)

print("\nOnly .txt files:")
for item in work_dir.glob("*.txt"):
    print("-", item.name)


# ==========================================================
# SECTION 7: CSV READING AND WRITING
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 7: CSV READING AND WRITING")
print("=" * 65)

csv_path = data_dir / "students.csv"

csv_rows = [
    {"student_id": 1, "name": "Ahmed", "course": "Artificial Intelligence"},
    {"student_id": 2, "name": "Fatima", "course": "Data Engineering"},
    {"student_id": 3, "name": "Samad", "course": "Python Engineering"},
]

with open(csv_path, "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["student_id", "name", "course"],
    )
    writer.writeheader()
    writer.writerows(csv_rows)

print("CSV written to:", csv_path)

with open(csv_path, "r", encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)

    print("\nCSV read back:")
    for row in reader:
        print(row)


# ==========================================================
# SECTION 8: JSON READING AND WRITING
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 8: JSON READING AND WRITING")
print("=" * 65)

json_path = data_dir / "students.json"

json_data = {
    "students": [
        {"student_id": 1, "name": "Ahmed", "course": "Artificial Intelligence"},
        {"student_id": 2, "name": "Fatima", "course": "Data Engineering"},
    ]
}

with open(json_path, "w", encoding="utf-8") as file:
    json.dump(json_data, file, indent=2, ensure_ascii=False)

print("JSON written to:", json_path)

with open(json_path, "r", encoding="utf-8") as file:
    loaded = json.load(file)

print("Loaded names:")
for student in loaded["students"]:
    print("-", student["name"])


# ==========================================================
# SECTION 9: BINARY FILES
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 9: BINARY FILES")
print("=" * 65)

binary_path = work_dir / "binary.bin"

binary_path.write_bytes(bytes([0, 1, 2, 3, 255]))

print("Binary size:", binary_path.stat().st_size)
print("Binary bytes:", list(binary_path.read_bytes()))


# ==========================================================
# SECTION 10: ATOMIC WRITES
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 10: ATOMIC WRITES")
print("=" * 65)


def atomic_write(path: Path, content: str) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(content, encoding="utf-8")
    os.replace(temporary, path)


atomic_target = work_dir / "atomic.txt"
atomic_write(atomic_target, "Complete content written atomically.")

print("Atomic file content:", atomic_target.read_text(encoding="utf-8"))
print("Temporary file left behind:", (work_dir / "atomic.txt.tmp").exists())


# ==========================================================
# SECTION 11: FILE ERROR HANDLING
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 11: FILE ERROR HANDLING")
print("=" * 65)

try:
    work_dir.joinpath("missing.txt").read_text(encoding="utf-8")
except FileNotFoundError:
    print("Handled: file does not exist.")

broken_json = work_dir / "broken.json"
broken_json.write_text("{invalid}", encoding="utf-8")

try:
    json.loads(broken_json.read_text(encoding="utf-8"))
except json.JSONDecodeError as error:
    print("Handled: invalid JSON at line", error.lineno)


# ==========================================================
# SECTION 12: JSON REPOSITORY PERSISTENCE
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 12: JSON REPOSITORY PERSISTENCE")
print("=" * 65)


@dataclass
class Student:
    student_id: int
    name: str
    course: str


class JsonStudentRepository:
    def __init__(self, path: Path) -> None:
        self.path = path

        if not self.path.exists():
            self._save([])

    def _load(self) -> List[Dict]:
        try:
            return json.loads(self.path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            raise ValueError(f"Corrupt repository file: {self.path}")

    def _save(self, rows: List[Dict]) -> None:
        content = json.dumps(rows, indent=2, ensure_ascii=False)
        atomic_write(self.path, content)

    def add(self, student: Student) -> None:
        rows = self._load()
        rows.append(asdict(student))
        self._save(rows)

    def list_all(self) -> List[Student]:
        return [Student(**row) for row in self._load()]

    def delete(self, student_id: int) -> None:
        rows = [
            row for row in self._load()
            if row["student_id"] != student_id
        ]
        self._save(rows)

    def export_csv(self, csv_path: Path) -> None:
        students = self.list_all()

        with open(csv_path, "w", encoding="utf-8", newline="") as file:
            writer = csv.DictWriter(
                file,
                fieldnames=["student_id", "name", "course"],
            )
            writer.writeheader()
            writer.writerows(asdict(student) for student in students)


repository_path = data_dir / "repository.json"
repository = JsonStudentRepository(repository_path)

repository.add(Student(1, "Ahmed", "Artificial Intelligence"))
repository.add(Student(2, "Fatima", "Data Engineering"))
repository.add(Student(3, "Samad", "Python Engineering"))

print("Students loaded from disk:")
for stored in repository.list_all():
    print("-", stored)

# A second instance proves the data persisted.
repository_again = JsonStudentRepository(repository_path)

print("\nNew instance reads persisted data:")
for stored in repository_again.list_all():
    print("-", stored)

repository.delete(2)

print("\nAfter delete:")
for stored in repository.list_all():
    print("-", stored)

export_path = data_dir / "export.csv"
repository.export_csv(export_path)

print("\nCSV export content:")
print(export_path.read_text(encoding="utf-8"))


# ==========================================================
# SECTION 13: UNIT TESTS WITH TEMPFILE
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 13: UNIT TESTS WITH TEMPFILE")
print("=" * 65)


class TestJsonStudentRepository(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary = tempfile.TemporaryDirectory()
        self.path = Path(self.temporary.name) / "students.json"
        self.repository = JsonStudentRepository(self.path)

    def tearDown(self) -> None:
        self.temporary.cleanup()

    def test_starts_empty(self) -> None:
        self.assertEqual(self.repository.list_all(), [])

    def test_add_scalar_values(self) -> None:
        self.repository.add(Student(1, "Ahmed", "AI"))

        students = self.repository.list_all()

        self.assertEqual(len(students), 1)
        self.assertEqual(students[0].name, "Ahmed")

    def test_persists_between_instances(self) -> None:
        self.repository.add(Student(1, "Fatima", "Data"))

        reopened = JsonStudentRepository(self.path)

        self.assertEqual(len(reopened.list_all()), 1)

    def test_delete_removes_student(self) -> None:
        self.repository.add(Student(1, "Ahmed", "AI"))
        self.repository.add(Student(2, "Fatima", "Data"))

        self.repository.delete(1)

        remaining = self.repository.list_all()

        self.assertEqual(len(remaining), 1)
        self.assertEqual(remaining[0].student_id, 2)

    def test_export_creates_csv(self) -> None:
        self.repository.add(Student(1, "Ahmed", "AI"))

        csv_path = Path(self.temporary.name) / "export.csv"
        self.repository.export_csv(csv_path)

        self.assertTrue(csv_path.exists())
        self.assertIn("Ahmed", csv_path.read_text(encoding="utf-8"))


class TestFileBasics(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary = tempfile.TemporaryDirectory()
        self.path = Path(self.temporary.name) / "sample.txt"

    def tearDown(self) -> None:
        self.temporary.cleanup()

    def test_write_and_read(self) -> None:
        self.path.write_text("hello", encoding="utf-8")

        self.assertEqual(self.path.read_text(encoding="utf-8"), "hello")

    def test_atomic_write_replaces_content(self) -> None:
        self.path.write_text("old", encoding="utf-8")
        atomic_write(self.path, "new")

        self.assertEqual(self.path.read_text(encoding="utf-8"), "new")

    def test_missing_file_raises(self) -> None:
        missing = Path(self.temporary.name) / "missing.txt"

        with self.assertRaises(FileNotFoundError):
            missing.read_text(encoding="utf-8")


for test_case in (TestJsonStudentRepository, TestFileBasics):
    result = unittest.TextTestRunner(verbosity=1).run(
        unittest.defaultTestLoader.loadTestsFromTestCase(test_case)
    )
    print(f"{test_case.__name__}: {result.testsRun} tests, "
          f"failures={len(result.failures)}, errors={len(result.errors)}")


# ==========================================================
# SECTION 14: KNOWLEDGE CHECK
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 14: KNOWLEDGE CHECK")
print("=" * 65)


questions = [
    (
        "What is the difference between text and binary files?",
        "Text files store encoded characters; binary files store raw bytes."
    ),
    (
        "What does mode 'w' do?",
        "It truncates an existing file before writing."
    ),
    (
        "Why use the with statement?",
        "It guarantees the file is closed, even on error."
    ),
    (
        "Why specify utf-8 encoding?",
        "To make text handling predictable across platforms."
    ),
    (
        "Why does CSV need newline=''?",
        "To prevent doubled newlines on Windows."
    ),
    (
        "When should we use JSON instead of CSV?",
        "For nested or structured data."
    ),
    (
        "Why is pickle dangerous?",
        "Unpickling untrusted data can execute arbitrary code."
    ),
    (
        "What is an atomic write?",
        "Writing to a temporary file then replacing the target in one step."
    ),
    (
        "How do temporary directories help tests?",
        "They isolate tests and clean up automatically."
    ),
    (
        "How do we stream a large file?",
        "Iterate over it line by line instead of loading it fully."
    ),
    (
        "Why validate file content?",
        "A file can exist yet contain invalid or corrupt data."
    ),
]

for number, (question, answer) in enumerate(questions, 1):
    print(f"\n{number}. {question}")
    print("Answer:", answer)


# ==========================================================
# SECTION 15: FINAL SUMMARY
# ==========================================================

print("\n" + "=" * 65)

print("DAY 22 — FILE HANDLING AND PERSISTENCE COMPLETED")

print("=" * 65)

print("""
Today we studied:

1. File Modes
2. Writing Text Files
3. Reading Text Files
4. Appending
5. Reading Line by Line
6. Encoding
7. pathlib Paths
8. Listing Files
9. CSV Reading and Writing
10. JSON Reading and Writing
11. Binary Files
12. Atomic Writes
13. File Error Handling
14. JSON Repository Persistence
15. CSV Export
16. Testing with tempfile

NEXT:
DAY 23 — PYTHON ITERATORS, GENERATORS
AND EFFICIENT DATA PROCESSING.
""")

print("=" * 65)

# Clean up the temporary working directory.
shutil.rmtree(work_dir, ignore_errors=True)
print("Temporary working directory cleaned up.")
