
"""
====================================================================
AI SYSTEMS ENGINEERING
MONTH 01 - PYTHON PROGRAMMING
DAY 10 - FILE HANDLING, DATA PERSISTENCE AND EXCEPTIONS
====================================================================

AUTHOR: Abdulsamad Mohamed Hussein

TODAY'S TOPICS:
01. Introduction to File Handling
02. Opening Files
03. Reading Files
04. Writing Files
05. Appending Files
06. File Modes
07. Closing Files
08. Context Managers
09. Reading Multiple Lines
10. Writing Multiple Lines
11. File Pointers
12. Pathlib
13. Creating Directories
14. Checking Files
15. Renaming and Deleting Files
16. Text Processing
17. CSV Reading
18. CSV Writing
19. CSV Dictionaries
20. JSON Serialization
21. JSON Deserialization
22. Exception Handling
23. Multiple Exceptions
24. Else and Finally
25. Raising Exceptions
26. Custom Exceptions
27. Logging
28. Saving Student Records
29. Dataset Management
30. AI Experiment Tracking
31. Configuration Management
32. Backup Management
33. Data Validation
34. Mini File Management System
35. Final AI Engineering Project

====================================================================
"""

import csv
import json
import logging
import shutil
import tempfile
from pathlib import Path
from datetime import datetime
from typing import Any, Optional


# ====================================================================
# SECTION 00: PROJECT DIRECTORY
# ====================================================================

BASE_DIR = Path("day10_workspace")

BASE_DIR.mkdir(exist_ok=True)

TEXT_DIR = BASE_DIR / "text_files"
DATA_DIR = BASE_DIR / "data"
BACKUP_DIR = BASE_DIR / "backups"
LOG_DIR = BASE_DIR / "logs"
REPORT_DIR = BASE_DIR / "reports"

for folder in [
    TEXT_DIR,
    DATA_DIR,
    BACKUP_DIR,
    LOG_DIR,
    REPORT_DIR
]:
    folder.mkdir(parents=True, exist_ok=True)

print("=" * 70)
print("DAY 10 - FILE HANDLING AND DATA PERSISTENCE")
print("=" * 70)

print("Workspace:", BASE_DIR.resolve())


# ====================================================================
# SECTION 01: INTRODUCTION TO FILE HANDLING
# ====================================================================

print("\nSECTION 01: INTRODUCTION")

print("""
File handling allows Python programs to interact with files.

Files can store:
- Text
- Student records
- Dataset information
- JSON configurations
- CSV tables
- Experiment results
- Application logs

Files allow information to remain available after
a Python program finishes running.
""")


# ====================================================================
# SECTION 02: CREATING A TEXT FILE
# ====================================================================

print("\nSECTION 02: CREATING A TEXT FILE")

welcome_file = TEXT_DIR / "welcome.txt"

with open(welcome_file, "w", encoding="utf-8") as file:
    file.write("Welcome to AI Systems Engineering!\n")
    file.write("Python Day 10 - File Handling.\n")
    file.write("Learn, practice, build and improve.\n")

print("Text file created:", welcome_file)


# ====================================================================
# SECTION 03: READING A TEXT FILE
# ====================================================================

print("\nSECTION 03: READING A TEXT FILE")

with open(welcome_file, "r", encoding="utf-8") as file:
    content = file.read()

print(content)


# ====================================================================
# SECTION 04: WRITING A TEXT FILE
# ====================================================================

print("\nSECTION 04: WRITING A TEXT FILE")

notes_file = TEXT_DIR / "python_notes.txt"

with open(notes_file, "w", encoding="utf-8") as file:
    file.write("PYTHON FILE HANDLING NOTES\n")
    file.write("=" * 40 + "\n")
    file.write("Files store persistent information.\n")
    file.write("Python provides several file modes.\n")
    file.write("Always handle errors appropriately.\n")

print("Notes saved successfully.")


# ====================================================================
# SECTION 05: APPENDING TO A FILE
# ====================================================================

print("\nSECTION 05: APPENDING TO A FILE")

with open(notes_file, "a", encoding="utf-8") as file:
    file.write("Additional topic: Exception handling.\n")
    file.write("Additional topic: Logging.\n")

print("Additional information appended.")


# ====================================================================
# SECTION 06: FILE MODES
# ====================================================================

print("\nSECTION 06: FILE MODES")

print("""
r = Read an existing file.
w = Write and replace existing contents.
a = Append to the end of a file.
x = Create a new file; fail if it exists.
b = Binary mode.
t = Text mode.
r+ = Read and write an existing file.
w+ = Write and read, replacing existing contents.
a+ = Append and read.

Be careful:
The w mode replaces existing file contents.
The x mode protects against accidental replacement.
""")


# ====================================================================
# SECTION 07: EXCLUSIVE FILE CREATION
# ====================================================================

print("\nSECTION 07: EXCLUSIVE FILE CREATION")

exclusive_file = TEXT_DIR / "exclusive.txt"

try:
    with open(exclusive_file, "x", encoding="utf-8") as file:
        file.write("This file was created using x mode.")

    print("New file created.")

except FileExistsError:
    print("File already exists. Existing contents preserved.")


# ====================================================================
# SECTION 08: READING LINES
# ====================================================================

print("\nSECTION 08: READING LINES")

with open(notes_file, "r", encoding="utf-8") as file:
    lines = file.readlines()

for number, line in enumerate(lines, start=1):
    print(f"Line {number}: {line.strip()}")


# ====================================================================
# SECTION 09: ITERATING THROUGH A FILE
# ====================================================================

print("\nSECTION 09: FILE ITERATION")

with open(notes_file, "r", encoding="utf-8") as file:
    for line in file:
        print(line.strip())


# ====================================================================
# SECTION 10: WRITING MULTIPLE LINES
# ====================================================================

print("\nSECTION 10: WRITING MULTIPLE LINES")

programming_topics = [
    "Variables",
    "Data Types",
    "Functions",
    "Classes",
    "Modules",
    "Packages",
    "File Handling",
    "Exception Handling"
]

topics_file = TEXT_DIR / "programming_topics.txt"

with open(topics_file, "w", encoding="utf-8") as file:
    file.writelines(
        topic + "\n" for topic in programming_topics
    )

print("Multiple lines saved.")


# ====================================================================
# SECTION 11: FILE POINTER
# ====================================================================

print("\nSECTION 11: FILE POINTER")

with open(welcome_file, "r", encoding="utf-8") as file:

    print("First position:", file.tell())

    first_characters = file.read(7)

    print("Read:", first_characters)
    print("New position:", file.tell())

    file.seek(0)

    print("Position after reset:", file.tell())


# ====================================================================
# SECTION 12: PATHLIB BASICS
# ====================================================================

print("\nSECTION 12: PATHLIB")

sample_path = TEXT_DIR / "welcome.txt"

print("File name:", sample_path.name)
print("Suffix:", sample_path.suffix)
print("Parent:", sample_path.parent)
print("Exists:", sample_path.exists())
print("Is file:", sample_path.is_file())
print("Absolute path:", sample_path.resolve())


# ====================================================================
# SECTION 13: CREATING DIRECTORIES
# ====================================================================

print("\nSECTION 13: CREATING DIRECTORIES")

new_folder = BASE_DIR / "practice_folder"

new_folder.mkdir(exist_ok=True)

nested_folder = BASE_DIR / "projects" / "python" / "day10"

nested_folder.mkdir(parents=True, exist_ok=True)

print("Directories created.")


# ====================================================================
# SECTION 14: CHECKING FILES
# ====================================================================

print("\nSECTION 14: CHECKING FILES")

if welcome_file.exists():
    print("Welcome file exists.")

if welcome_file.is_file():
    print("It is a file.")

if TEXT_DIR.is_dir():
    print("Text directory exists.")

print("File size:", welcome_file.stat().st_size, "bytes")


# ====================================================================
# SECTION 15: FILE RENAMING
# ====================================================================

print("\nSECTION 15: FILE RENAMING")

original_file = TEXT_DIR / "old_name.txt"
renamed_file = TEXT_DIR / "new_name.txt"

original_file.write_text(
    "This is a renaming demonstration.",
    encoding="utf-8"
)

original_file.rename(renamed_file)

print("Renamed successfully:", renamed_file.name)


# ====================================================================
# SECTION 16: FILE DELETION
# ====================================================================

print("\nSECTION 16: FILE DELETION")

temporary_file = TEXT_DIR / "temporary.txt"

temporary_file.write_text(
    "Temporary demonstration file.",
    encoding="utf-8"
)

if temporary_file.exists():
    temporary_file.unlink()
    print("Temporary file deleted.")

# Only delete files deliberately created for an exercise.
# Never use unlink() on unknown or important files.


# ====================================================================
# SECTION 17: TEXT PROCESSING
# ====================================================================

print("\nSECTION 17: TEXT PROCESSING")

article = """
Python is a programming language.
Python is useful for artificial intelligence.
Machine learning uses data.
Deep learning uses neural networks.
Python supports data processing.
"""

article_file = TEXT_DIR / "article.txt"

article_file.write_text(article, encoding="utf-8")

text_content = article_file.read_text(encoding="utf-8")

words = text_content.split()

print("Word count:", len(words))
print("Character count:", len(text_content))
print("Line count:", len(text_content.splitlines()))

print("Python occurrences:", text_content.count("Python"))


# ====================================================================
# SECTION 18: SEARCHING TEXT
# ====================================================================

print("\nSECTION 18: SEARCHING TEXT")

search_term = "machine learning"

if search_term.lower() in text_content.lower():
    print("Search term found.")

else:
    print("Search term not found.")


# ====================================================================
# SECTION 19: CSV WRITING
# ====================================================================

print("\nSECTION 19: CSV WRITING")

students = [
    ["Name", "Age", "Course", "Score"],
    ["Ali", 21, "Python", 88],
    ["Sara", 22, "AI", 95],
    ["John", 20, "Data Science", 79],
    ["Mary", 23, "Machine Learning", 92]
]

students_csv = DATA_DIR / "students.csv"

with open(
    students_csv,
    "w",
    newline="",
    encoding="utf-8"
) as file:

    writer = csv.writer(file)

    writer.writerows(students)

print("Student CSV created.")


# ====================================================================
# SECTION 20: CSV READING
# ====================================================================

print("\nSECTION 20: CSV READING")

with open(
    students_csv,
    "r",
    newline="",
    encoding="utf-8"
) as file:

    reader = csv.reader(file)

    for row in reader:
        print(row)


# ====================================================================
# SECTION 21: CSV DICTIONARY WRITING
# ====================================================================

print("\nSECTION 21: CSV DICTIONARY WRITING")

student_records = [
    {
        "name": "Ali",
        "age": 21,
        "score": 88
    },
    {
        "name": "Sara",
        "age": 22,
        "score": 95
    },
    {
        "name": "John",
        "age": 20,
        "score": 79
    }
]

dictionary_csv = DATA_DIR / "student_records.csv"

with open(
    dictionary_csv,
    "w",
    newline="",
    encoding="utf-8"
) as file:

    fieldnames = ["name", "age", "score"]

    writer = csv.DictWriter(
        file,
        fieldnames=fieldnames
    )

    writer.writeheader()
    writer.writerows(student_records)


# ====================================================================
# SECTION 22: CSV DICTIONARY READING
# ====================================================================

print("\nSECTION 22: CSV DICTIONARY READING")

with open(
    dictionary_csv,
    "r",
    newline="",
    encoding="utf-8"
) as file:

    reader = csv.DictReader(file)

    for record in reader:
        print(dict(record))


# ====================================================================
# SECTION 23: JSON SERIALIZATION
# ====================================================================

print("\nSECTION 23: JSON SERIALIZATION")

student_data = {
    "name": "Abdulsamad Mohamed Hussein",
    "course": "Artificial Intelligence",
    "skills": [
        "Python",
        "Machine Learning",
        "Deep Learning"
    ],
    "year": 2026,
    "active": True
}

student_json = DATA_DIR / "student.json"

with open(student_json, "w", encoding="utf-8") as file:
    json.dump(student_data, file, indent=4)

print("JSON file saved.")


# ====================================================================
# SECTION 24: JSON DESERIALIZATION
# ====================================================================

print("\nSECTION 24: JSON DESERIALIZATION")

with open(student_json, "r", encoding="utf-8") as file:
    loaded_student = json.load(file)

print("Name:", loaded_student["name"])
print("Course:", loaded_student["course"])
print("Skills:", loaded_student["skills"])


# ====================================================================
# SECTION 25: JSON STRING CONVERSION
# ====================================================================

print("\nSECTION 25: JSON STRING CONVERSION")

json_string = json.dumps(student_data, indent=4)

print(json_string)

restored_dictionary = json.loads(json_string)

print("Restored type:", type(restored_dictionary))


# ====================================================================
# SECTION 26: EXCEPTION HANDLING
# ====================================================================

print("\nSECTION 26: EXCEPTION HANDLING")

try:
    result = 10 / 0

except ZeroDivisionError:
    print("Cannot divide by zero.")


# ====================================================================
# SECTION 27: MULTIPLE EXCEPTIONS
# ====================================================================

print("\nSECTION 27: MULTIPLE EXCEPTIONS")

try:
    number = int("hello")

except ValueError:
    print("The supplied value is not a valid integer.")

except TypeError:
    print("The supplied value has an unexpected type.")


# ====================================================================
# SECTION 28: FILE NOT FOUND
# ====================================================================

print("\nSECTION 28: FILE NOT FOUND")

missing_file = DATA_DIR / "missing_file.txt"

try:
    content = missing_file.read_text(encoding="utf-8")

except FileNotFoundError:
    print("The requested file does not exist.")


# ====================================================================
# SECTION 29: ELSE AND FINALLY
# ====================================================================

print("\nSECTION 29: ELSE AND FINALLY")

try:
    answer = 100 / 5

except ZeroDivisionError:
    print("Division failed.")

else:
    print("Division succeeded:", answer)

finally:
    print("This block executes whether an exception occurs or not.")


# ====================================================================
# SECTION 30: RAISING EXCEPTIONS
# ====================================================================

print("\nSECTION 30: RAISING EXCEPTIONS")


def calculate_age(birth_year):

    if not isinstance(birth_year, int):
        raise TypeError("Birth year must be an integer.")

    if birth_year <= 0:
        raise ValueError("Birth year must be positive.")

    current_year = datetime.now().year

    if birth_year > current_year:
        raise ValueError("Birth year cannot be in the future.")

    return current_year - birth_year


try:
    print("Age:", calculate_age(2004))

except (TypeError, ValueError) as error:
    print("Validation error:", error)


# ====================================================================
# SECTION 31: CUSTOM EXCEPTIONS
# ====================================================================

print("\nSECTION 31: CUSTOM EXCEPTIONS")


class InvalidScoreError(Exception):
    """Raised when a student score is invalid."""


def validate_score(score):

    if not isinstance(score, (int, float)):
        raise TypeError("Score must be numeric.")

    if not 0 <= score <= 100:
        raise InvalidScoreError(
            "Score must be between 0 and 100."
        )

    return True


try:
    validate_score(95)
    print("Score accepted.")

except (TypeError, InvalidScoreError) as error:
    print("Score error:", error)


# ====================================================================
# SECTION 32: LOGGING
# ====================================================================

print("\nSECTION 32: LOGGING")

log_file = LOG_DIR / "application.log"

logging.basicConfig(
    filename=str(log_file),
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    encoding="utf-8",
    force=True
)

logging.info("Day 10 application started.")
logging.info("Workspace initialized.")
logging.warning("This is a demonstration warning.")
logging.error("This is a demonstration error message.")

print("Logging demonstration completed.")


# ====================================================================
# SECTION 33: STUDENT RECORD MANAGEMENT
# ====================================================================

print("\nSECTION 33: STUDENT RECORD MANAGEMENT")


class StudentManager:

    def __init__(self, file_path):
        self.file_path = Path(file_path)

    def save_students(self, students):
        with open(
            self.file_path,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(students, file, indent=4)

    def load_students(self):
        if not self.file_path.exists():
            return []

        with open(
            self.file_path,
            "r",
            encoding="utf-8"
        ) as file:

            return json.load(file)

    def add_student(self, student):
        students = self.load_students()

        students.append(student)

        self.save_students(students)

    def display_students(self):
        for student in self.load_students():
            print(student)


student_manager = StudentManager(
    DATA_DIR / "managed_students.json"
)

student_manager.add_student({
    "id": 1,
    "name": "Ali",
    "score": 88
})

student_manager.add_student({
    "id": 2,
    "name": "Sara",
    "score": 95
})

student_manager.display_students()


# ====================================================================
# SECTION 34: DATASET MANAGEMENT
# ====================================================================

print("\nSECTION 34: DATASET MANAGEMENT")


class DatasetManager:

    def __init__(self, directory):
        self.directory = Path(directory)
        self.directory.mkdir(parents=True, exist_ok=True)

    def save_dataset(self, name, records):
        file_path = self.directory / f"{name}.json"

        with open(
            file_path,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(records, file, indent=4)

        return file_path

    def load_dataset(self, name):
        file_path = self.directory / f"{name}.json"

        if not file_path.exists():
            raise FileNotFoundError(file_path)

        with open(
            file_path,
            "r",
            encoding="utf-8"
        ) as file:

            return json.load(file)

    def list_datasets(self):
        return list(self.directory.glob("*.json"))


dataset_manager = DatasetManager(
    DATA_DIR / "datasets"
)

sample_dataset = [
    {"feature_1": 10, "feature_2": 20, "label": 0},
    {"feature_1": 15, "feature_2": 25, "label": 1},
    {"feature_1": 20, "feature_2": 30, "label": 1}
]

dataset_manager.save_dataset(
    "sample_training_data",
    sample_dataset
)

loaded_dataset = dataset_manager.load_dataset(
    "sample_training_data"
)

print("Dataset records:", len(loaded_dataset))

for dataset_path in dataset_manager.list_datasets():
    print("Dataset:", dataset_path.name)


# ====================================================================
# SECTION 35: AI EXPERIMENT TRACKER
# ====================================================================

print("\nSECTION 35: AI EXPERIMENT TRACKER")


class ExperimentTracker:

    def __init__(self, file_path):
        self.file_path = Path(file_path)

    def load_experiments(self):
        if not self.file_path.exists():
            return []

        with open(
            self.file_path,
            "r",
            encoding="utf-8"
        ) as file:

            return json.load(file)

    def record_experiment(
        self,
        model_name,
        learning_rate,
        epochs,
        accuracy
    ):

        experiments = self.load_experiments()

        experiment = {
            "model_name": model_name,
            "learning_rate": learning_rate,
            "epochs": epochs,
            "accuracy": accuracy,
            "timestamp": datetime.now().isoformat()
        }

        experiments.append(experiment)

        with open(
            self.file_path,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(experiments, file, indent=4)

    def display_experiments(self):
        for experiment in self.load_experiments():
            print(experiment)


tracker = ExperimentTracker(
    REPORT_DIR / "experiments.json"
)

tracker.record_experiment(
    "NeuralNetwork",
    0.001,
    50,
    0.91
)

tracker.record_experiment(
    "ImageClassifier",
    0.0005,
    100,
    0.95
)

tracker.display_experiments()


# ====================================================================
# SECTION 36: CONFIGURATION MANAGEMENT
# ====================================================================

print("\nSECTION 36: CONFIGURATION MANAGEMENT")


class ConfigManager:

    def __init__(self, file_path):
        self.file_path = Path(file_path)

    def save_config(self, config):
        with open(
            self.file_path,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(config, file, indent=4)

    def load_config(self):
        if not self.file_path.exists():
            return {}

        with open(
            self.file_path,
            "r",
            encoding="utf-8"
        ) as file:

            return json.load(file)


model_config = {
    "model": "CNN",
    "learning_rate": 0.001,
    "epochs": 25,
    "batch_size": 32,
    "image_size": 224
}

config_manager = ConfigManager(
    DATA_DIR / "model_config.json"
)

config_manager.save_config(model_config)

loaded_config = config_manager.load_config()

print("Model:", loaded_config["model"])
print("Learning rate:", loaded_config["learning_rate"])


# ====================================================================
# SECTION 37: DATA VALIDATION
# ====================================================================

print("\nSECTION 37: DATA VALIDATION")


def validate_student_record(record):

    required_fields = [
        "name",
        "age",
        "score"
    ]

    for field in required_fields:

        if field not in record:
            raise ValueError(f"Missing field: {field}")

    if not isinstance(record["name"], str):
        raise TypeError("Name must be text.")

    if not isinstance(record["age"], int):
        raise TypeError("Age must be an integer.")

    if not isinstance(record["score"], (int, float)):
        raise TypeError("Score must be numeric.")

    if not 0 <= record["score"] <= 100:
        raise ValueError("Score must be between 0 and 100.")

    return True


valid_record = {
    "name": "Abdulsamad",
    "age": 22,
    "score": 95
}

try:
    validate_student_record(valid_record)
    print("Record is valid.")

except (ValueError, TypeError) as error:
    print("Invalid record:", error)


# ====================================================================
# SECTION 38: FILE BACKUP MANAGEMENT
# ====================================================================

print("\nSECTION 38: FILE BACKUP MANAGEMENT")


def create_backup(source, destination):

    source = Path(source)
    destination = Path(destination)

    if not source.exists():
        raise FileNotFoundError(source)

    destination.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    shutil.copy2(source, destination)

    return destination


backup_path = create_backup(
    students_csv,
    BACKUP_DIR / "students_backup.csv"
)

print("Backup created:", backup_path)


# ====================================================================
# SECTION 39: FILE SIZE ANALYSIS
# ====================================================================

print("\nSECTION 39: FILE SIZE ANALYSIS")


def get_file_size(file_path):

    file_path = Path(file_path)

    if not file_path.is_file():
        raise FileNotFoundError(file_path)

    return file_path.stat().st_size


print(
    "Student CSV size:",
    get_file_size(students_csv),
    "bytes"
)


# ====================================================================
# SECTION 40: MINI FILE MANAGEMENT SYSTEM
# ====================================================================

print("\nSECTION 40: MINI FILE MANAGEMENT SYSTEM")


class FileManager:

    def __init__(self, workspace):
        self.workspace = Path(workspace)
        self.workspace.mkdir(parents=True, exist_ok=True)

    def create_file(self, name, content):

        path = self.workspace / name

        if path.exists():
            raise FileExistsError(path)

        path.write_text(content, encoding="utf-8")

        return path

    def read_file(self, name):

        path = self.workspace / name

        if not path.is_file():
            raise FileNotFoundError(path)

        return path.read_text(encoding="utf-8")

    def list_files(self):

        return [
            path.name
            for path in self.workspace.iterdir()
            if path.is_file()
        ]


file_manager = FileManager(
    BASE_DIR / "managed_files"
)

try:
    file_manager.create_file(
        "project.txt",
        "AI Systems Engineering Project"
    )

except FileExistsError:
    print("Project file already exists.")

print(file_manager.read_file("project.txt"))
print("Managed files:", file_manager.list_files())


# ====================================================================
# SECTION 41: SAFE JSON LOADING
# ====================================================================

print("\nSECTION 41: SAFE JSON LOADING")


def safe_json_load(file_path):

    path = Path(file_path)

    try:
        with open(path, "r", encoding="utf-8") as file:
            return json.load(file)

    except FileNotFoundError:
        print("JSON file not found.")
        return None

    except json.JSONDecodeError:
        print("JSON content is invalid.")
        return None

    except OSError as error:
        print("File system error:", error)
        return None


safe_data = safe_json_load(student_json)

if safe_data is not None:
    print("Safe JSON loading successful.")


# ====================================================================
# SECTION 42: GENERATING A TEXT REPORT
# ====================================================================

print("\nSECTION 42: REPORT GENERATION")


def generate_report(title, information, output_path):

    output_path = Path(output_path)

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with open(
        output_path,
        "w",
        encoding="utf-8"
    ) as file:

        file.write("=" * 60 + "\n")
        file.write(title + "\n")
        file.write("=" * 60 + "\n")

        for key, value in information.items():
            file.write(f"{key}: {value}\n")


report_data = {
    "Student": "Abdulsamad",
    "Lesson": "Day 10",
    "Topic": "File Handling",
    "Status": "Completed",
    "Workspace": str(BASE_DIR.resolve())
}

generate_report(
    "DAY 10 LEARNING REPORT",
    report_data,
    REPORT_DIR / "day10_report.txt"
)

print("Report generated.")


# ====================================================================
# SECTION 43: WORKSPACE SUMMARY
# ====================================================================

print("\nSECTION 43: WORKSPACE SUMMARY")


def summarize_workspace(directory):

    directory = Path(directory)

    files = [
        path for path in directory.rglob("*")
        if path.is_file()
    ]

    total_size = sum(
        path.stat().st_size
        for path in files
    )

    print("Workspace:", directory)
    print("Total files:", len(files))
    print("Total size:", total_size, "bytes")

    for path in files:
        print("-", path.relative_to(directory))


summarize_workspace(BASE_DIR)


# ====================================================================
# SECTION 44: DATA PERSISTENCE DEMONSTRATION
# ====================================================================

print("\nSECTION 44: DATA PERSISTENCE")

print("""
Data persistence means information survives beyond
the lifetime of the running program.

In this lesson, we saved:
- Text notes.
- Student records.
- CSV datasets.
- JSON configurations.
- Experiment history.
- Application logs.
- Reports.

Run this program again and inspect the workspace.
Previously saved files will still exist.
""")


# ====================================================================
# SECTION 45: REVISION
# ====================================================================

print("\nSECTION 45: DAY 10 REVISION")

revision_topics = [
    "File handling",
    "Opening files",
    "Reading files",
    "Writing files",
    "Appending files",
    "File modes",
    "Context managers",
    "File pointers",
    "Pathlib",
    "Directories",
    "CSV files",
    "JSON files",
    "Exception handling",
    "Custom exceptions",
    "Logging",
    "Student records",
    "Dataset management",
    "Experiment tracking",
    "Configuration management",
    "Backup management",
    "Data persistence"
]

for number, topic in enumerate(revision_topics, start=1):
    print(f"{number:02d}. {topic}")


# ====================================================================
# SECTION 46: COMPLETION
# ====================================================================

print("\n" + "=" * 70)
print("DAY 10 COMPLETED SUCCESSFULLY!")
print("=" * 70)

print("""
CONGRATULATIONS, ABDULSAMAD!

You have practiced:

1. Text file handling.
2. File and directory management.
3. CSV and JSON storage.
4. Exception handling.
5. Logging.
6. Data validation.
7. Student record management.
8. Dataset management.
9. AI experiment tracking.
10. Backup creation.
11. Report generation.
12. Data persistence.

IMPORTANT ENGINEERING PRINCIPLE:

DATA MUST BE ORGANIZED.
DATA MUST BE VALIDATED.
DATA MUST BE STORED CAREFULLY.
ERRORS MUST BE HANDLED.
APPLICATIONS MUST BE MAINTAINABLE.

NEXT LESSON:
DAY 11 - ERROR HANDLING, DEBUGGING AND TESTING.

LEARN -> UNDERSTAND -> CODE -> EXPERIMENT -> BUILD.

AI SYSTEMS ENGINEERING
MONTH 01 - PYTHON PROGRAMMING
DAY 10 COMPLETE!
""")

print("=" * 70)
 