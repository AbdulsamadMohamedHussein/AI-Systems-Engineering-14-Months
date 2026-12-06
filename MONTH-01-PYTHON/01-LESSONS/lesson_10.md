
# DAY 10 — FILE HANDLING, DATA PERSISTENCE AND EXCEPTION HANDLING

## AI SYSTEMS ENGINEERING
### MONTH 01 — PYTHON PROGRAMMING

**Student:** Abdulsamad Mohamed Hussein  
**Lesson:** Day 10  
**Topic:** File Handling, Data Persistence and Exception Handling  
**Level:** Beginner to Intermediate  
**Learning Track:** Python Programming and AI Engineering

---

# TABLE OF CONTENTS

1. Introduction to File Handling
2. Understanding Files
3. Why File Handling Matters
4. Opening Files
5. Reading Files
6. Writing Files
7. Appending Files
8. File Modes
9. Closing Files
10. Context Managers
11. Reading Multiple Lines
12. Writing Multiple Lines
13. File Pointers
14. Pathlib
15. Creating Directories
16. Checking Files and Directories
17. Renaming Files
18. Deleting Files
19. Text Processing
20. Searching Text
21. CSV Files
22. Reading CSV
23. Writing CSV
24. CSV Dictionaries
25. JSON Files
26. JSON Serialization
27. JSON Deserialization
28. Exception Handling
29. Common Python Exceptions
30. Try and Except
31. Else and Finally
32. Raising Exceptions
33. Custom Exceptions
34. Logging
35. Data Persistence
36. Student Record Management
37. Dataset Management
38. AI Experiment Tracking
39. Configuration Management
40. Backup Management
41. Data Validation
42. File Management Systems
43. Machine Learning Applications
44. Deep Learning Applications
45. Professional File Organization
46. Common Mistakes
47. Best Practices
48. Beginner Exercises
49. Intermediate Exercises
50. Advanced Engineering Projects
51. Revision Questions
52. Practical Assessment
53. Day 10 Completion Checklist
54. Connection to the AI Engineering Roadmap

---

# PART 01 — INTRODUCTION TO FILE HANDLING

## 1.1 What Is File Handling?

File handling is the process of creating, reading, writing, updating and managing files using a programming language.

Python provides built-in functionality for working with files.

A Python program can use files to store information permanently.

For example, imagine building a student management application.

The program needs to save:

- Student names.
- Student identification numbers.
- Examination results.
- Course information.
- Academic records.

If information exists only in variables, it normally disappears when the program terminates.

File handling allows us to save that information for future use.

## 1.2 Why Is File Handling Important?

File handling is important because most real-world applications need to store information.

Examples:

1. Banking applications store transaction records.
2. Hospitals store administrative records.
3. Universities store student information.
4. E-commerce applications store order records.
5. Machine learning applications store datasets.
6. Deep learning applications save training configurations.
7. AI systems record experiment results.
8. Software applications maintain logs.

## 1.3 File Handling in AI Engineering

Imagine building an image classification application.

The application might need to store:

- Training images.
- Validation images.
- Testing images.
- Dataset labels.
- Model configurations.
- Training history.
- Model checkpoints.
- Prediction reports.

Without file management, organizing such a project becomes difficult.

---

# PART 02 — UNDERSTANDING FILES

## 2.1 What Is a File?

A file is a named collection of stored information.

Files can contain different types of data.

Examples:

| Extension | Purpose |
|---|---|
| .txt | Plain text |
| .py | Python source code |
| .md | Markdown documentation |
| .csv | Tabular data |
| .json | Structured data |
| .pdf | Portable document |
| .jpg | Image |
| .png | Image |
| .xlsx | Spreadsheet |
| .log | Application logs |
| .pt | Common PyTorch checkpoint extension |

Different formats are designed for different purposes.

## 2.2 Files and Directories

A directory is a container used to organize files and other directories.

Example:

```text
AI-SYSTEMS-ENGINEERING/
|
|-- MONTH-01-PYTHON/
|   |
|   |-- 01-LESSONS/
|   |   |-- lesson_9.md
|   |   |-- lesson_10.md
|   |
|   |-- 04-PYTHON-CODE/
|       |-- lesson_9.py
|       |-- lesson_10.py
|
|-- MONTH-07-NEURAL-NETWORKS/
|
|-- MONTH-08-PYTORCH-AND-TRANSFORMERS/
```

Organized directories make projects easier to maintain.

---

# PART 03 — OPENING FILES

## 3.1 The open() Function

Python uses the built-in `open()` function to open files.

General syntax:

```python
open(file, mode)
```

Example:

```python
file = open("notes.txt", "r")
```

The first argument specifies the file path.

The second argument specifies how the file should be accessed.

## 3.2 File Opening Modes

| Mode | Meaning |
|---|---|
| r | Read |
| w | Write and replace existing contents |
| a | Append |
| x | Create a new file exclusively |
| b | Binary mode |
| t | Text mode |
| r+ | Read and write |
| w+ | Write and read, replacing existing contents |
| a+ | Append and read |

## 3.3 Important Difference Between Modes

### Read Mode

```python
file = open("notes.txt", "r")
```

The file must exist.

### Write Mode

```python
file = open("notes.txt", "w")
```

Creates the file if necessary.

If the file already exists, its previous contents are replaced.

### Append Mode

```python
file = open("notes.txt", "a")
```

Adds information to the end of the file.

### Exclusive Creation Mode

```python
file = open("notes.txt", "x")
```

Creates a new file but raises FileExistsError if the file already exists.

---

# PART 04 — READING FILES

## 4.1 The read() Method

The `read()` method reads file contents.

Example:

```python
with open("notes.txt", "r", encoding="utf-8") as file:

    content = file.read()

    print(content)
```

## 4.2 Reading a Limited Number of Characters

```python
with open("notes.txt", "r", encoding="utf-8") as file:

    content = file.read(10)

    print(content)
```

This reads up to ten characters.

## 4.3 The readline() Method

`readline()` reads one line at a time.

```python
with open("notes.txt", "r", encoding="utf-8") as file:

    first_line = file.readline()

    print(first_line)
```

## 4.4 The readlines() Method

`readlines()` returns the file's lines as a list.

```python
with open("notes.txt", "r", encoding="utf-8") as file:

    lines = file.readlines()

    print(lines)
```

Be careful with very large files: reading everything into memory may be inefficient.

## 4.5 Iterating Through a File

For large text files, processing one line at a time is often more memory-efficient.

```python
with open("notes.txt", "r", encoding="utf-8") as file:

    for line in file:

        print(line.strip())
```

---

# PART 05 — WRITING FILES

## 5.1 The write() Method

The `write()` method writes text into a file.

Example:

```python
with open("notes.txt", "w", encoding="utf-8") as file:

    file.write("Learning Python File Handling.")
```

## 5.2 Writing Multiple Lines

```python
with open("notes.txt", "w", encoding="utf-8") as file:

    file.write("Python\n")
    file.write("Machine Learning\n")
    file.write("Deep Learning\n")
```

The `\n` character creates a new line.

## 5.3 The writelines() Method

```python
topics = [
    "Python\n",
    "Machine Learning\n",
    "Deep Learning\n"
]

with open("topics.txt", "w", encoding="utf-8") as file:

    file.writelines(topics)
```

Note that writelines() does not automatically add newline characters.

## 5.4 Overwriting Existing Files

Using write mode replaces existing file contents.

This is important when working with valuable information.

Always understand the selected mode before writing to a file.

---

# PART 06 — APPENDING FILES

## 6.1 What Is Appending?

Appending means adding new information to the end of an existing file without replacing its previous contents.

Example:

```python
with open("notes.txt", "a", encoding="utf-8") as file:

    file.write("\nNew lesson added.")
```

## 6.2 Applications

Appending is useful for:

- Application logs.
- Learning journals.
- Experiment history.
- Transaction records.
- Training summaries.

## 6.3 Example: Learning Journal

```python
from datetime import datetime

with open("learning_journal.txt", "a", encoding="utf-8") as file:

    file.write(
        f"Studied Python on {datetime.now()}\n"
    )
```

Every execution adds another entry.

---

# PART 07 — CLOSING FILES

## 7.1 Why Close Files?

When a program opens a file, the operating system manages a file resource.

Closing the file releases that resource.

Example:

```python
file = open("notes.txt", "r", encoding="utf-8")

content = file.read()

file.close()
```

## 7.2 Problems With Forgetting to Close Files

Forgetting to close files can cause:

- Resource leaks.
- Unexpected buffering behavior.
- File access problems.
- Problems when many files are opened.

## 7.3 The Better Approach

Use a context manager.

---

# PART 08 — CONTEXT MANAGERS

## 8.1 What Is a Context Manager?

A context manager manages resources and performs appropriate cleanup.

Python uses the `with` statement to work with context managers.

Example:

```python
with open("notes.txt", "r", encoding="utf-8") as file:

    content = file.read()

    print(content)
```

The file is automatically closed when the block finishes, including when an exception occurs.

## 8.2 Why Use with open()?

Advantages:

1. Automatic cleanup.
2. Cleaner code.
3. Fewer resource-management mistakes.
4. Better reliability.
5. Easier maintenance.

Professional Python code commonly uses context managers for file operations.

---

# PART 09 — FILE POINTERS

## 9.1 What Is a File Pointer?

A file pointer represents the current position in an opened file.

Python provides two important methods:

- tell()
- seek()

## 9.2 The tell() Method

Returns the current file position.

```python
with open("notes.txt", "r", encoding="utf-8") as file:

    print(file.tell())

    file.read(5)

    print(file.tell())
```

## 9.3 The seek() Method

Moves the file position.

```python
with open("notes.txt", "r", encoding="utf-8") as file:

    file.read(10)

    file.seek(0)

    print(file.read())
```

This returns the pointer to the beginning of the file.

---

# PART 10 — PATHLIB

## 10.1 Introduction

Pathlib provides an object-oriented approach to working with filesystem paths.

It is part of Python's standard library.

Example:

```python
from pathlib import Path

current_directory = Path.cwd()

print(current_directory)
```

## 10.2 Creating a Path

```python
from pathlib import Path

file_path = Path("data") / "students.csv"

print(file_path)
```

## 10.3 Checking Whether a Path Exists

```python
from pathlib import Path

path = Path("students.csv")

print(path.exists())
```

## 10.4 Checking Whether It Is a File

```python
print(path.is_file())
```

## 10.5 Checking Whether It Is a Directory

```python
print(path.is_dir())
```

## 10.6 Creating Directories

```python
from pathlib import Path

folder = Path("datasets")

folder.mkdir(exist_ok=True)
```

Creating nested directories:

```python
folder = Path("AI/data/training")

folder.mkdir(parents=True, exist_ok=True)
```

## 10.7 Getting File Information

```python
from pathlib import Path

path = Path("students.csv")

if path.exists():

    print(path.name)
    print(path.suffix)
    print(path.parent)
    print(path.stat().st_size)
```

Pathlib is particularly useful for machine learning datasets.

---

# PART 11 — RENAMING AND DELETING FILES

## 11.1 Renaming

Pathlib provides the rename() method.

```python
from pathlib import Path

old = Path("old.txt")
new = Path("new.txt")

if old.exists():

    old.rename(new)
```

Always check whether the destination already exists before renaming important files.

## 11.2 Deleting a File

```python
from pathlib import Path

path = Path("temporary.txt")

if path.exists():

    path.unlink()
```

## 11.3 Important Safety Principle

Do not delete unknown files.

Before deleting information:

1. Identify the exact path.
2. Check whether the file exists.
3. Confirm that it is the intended file.
4. Preserve important information through backups.

---

# PART 12 — TEXT PROCESSING

## 12.1 What Is Text Processing?

Text processing means analyzing and manipulating textual information.

Examples:

- Counting words.
- Counting characters.
- Finding keywords.
- Removing unnecessary whitespace.
- Replacing words.
- Splitting text.
- Extracting information.

## 12.2 Counting Words

```python
text = "Python is useful for artificial intelligence"

words = text.split()

print(len(words))
```

## 12.3 Counting Characters

```python
print(len(text))
```

## 12.4 Finding a Word

```python
if "Python" in text:

    print("Python found.")
```

## 12.5 Replacing Words

```python
text = text.replace("Python", "Programming")

print(text)
```

## 12.6 Applications in AI

Text processing is useful in:

- Natural Language Processing.
- Search systems.
- Document analysis.
- Text classification.
- Retrieval-Augmented Generation.
- Chatbots.

---

# PART 13 — CSV FILES

## 13.1 What Is CSV?

CSV stands for Comma-Separated Values.

It is a text-based format for storing tabular data.

Example:

```text
name,age,score
Ali,21,88
Sara,22,95
John,20,79
```

Each row represents a record.

Each column represents a field.

## 13.2 Why CSV Matters

CSV is commonly used for:

- Student datasets.
- Financial records.
- Research data.
- Machine learning datasets.
- Data exports.
- Statistical analysis.

## 13.3 Reading CSV Files

Python provides the csv module.

```python
import csv

with open("students.csv", "r", newline="", encoding="utf-8") as file:

    reader = csv.reader(file)

    for row in reader:

        print(row)
```

## 13.4 Writing CSV Files

```python
import csv

records = [
    ["Name", "Score"],
    ["Ali", 90],
    ["Sara", 95]
]

with open("scores.csv", "w", newline="", encoding="utf-8") as file:

    writer = csv.writer(file)

    writer.writerows(records)
```

## 13.5 CSV Dictionary Operations

The DictReader class reads rows as dictionaries.

```python
import csv

with open("students.csv", "r", newline="", encoding="utf-8") as file:

    reader = csv.DictReader(file)

    for student in reader:

        print(student["name"])
```

The DictWriter class writes dictionaries.

```python
import csv

students = [
    {"name": "Ali", "score": 90},
    {"name": "Sara", "score": 95}
]

with open("students.csv", "w", newline="", encoding="utf-8") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=["name", "score"]
    )

    writer.writeheader()

    writer.writerows(students)
```

---

# PART 14 — JSON FILES

## 14.1 What Is JSON?

JSON means JavaScript Object Notation.

It is a structured text format used to represent data.

Example:

```json
{
    "name": "Abdulsamad",
    "course": "Artificial Intelligence",
    "active": true,
    "skills": [
        "Python",
        "Machine Learning",
        "Deep Learning"
    ]
}
```

## 14.2 Why JSON Matters

JSON is widely used in:

- Web applications.
- APIs.
- Configuration files.
- AI application settings.
- Experiment metadata.
- Model information.

## 14.3 Python Dictionaries and JSON

Python dictionaries can be converted into JSON.

```python
import json

student = {
    "name": "Abdulsamad",
    "course": "Artificial Intelligence"
}

json_text = json.dumps(student, indent=4)

print(json_text)
```

## 14.4 JSON Serialization

Serialization means converting a Python object into a storable or transferable representation.

For JSON:

```python
json.dumps()
```

converts a compatible Python object into a JSON string.

```python
json.dump()
```

writes a compatible Python object into a JSON file.

## 14.5 JSON Deserialization

Deserialization means converting stored or transferred data back into a Python object.

```python
json.loads()
```

converts a JSON string into a Python object.

```python
json.load()
```

reads a JSON file and converts its contents into a Python object.

## 14.6 Example: Saving Model Configuration

```python
import json

configuration = {
    "model": "CNN",
    "learning_rate": 0.001,
    "epochs": 50,
    "batch_size": 32
}

with open("model_config.json", "w", encoding="utf-8") as file:

    json.dump(configuration, file, indent=4)
```

Later, another Python program can load that configuration.

---

# PART 15 — EXCEPTION HANDLING

## 15.1 What Is an Exception?

An exception is an event that interrupts the normal execution of a Python program.

Examples:

- Dividing by zero.
- Opening a missing file.
- Converting invalid text into an integer.
- Accessing a missing dictionary key.
- Using an unsupported operation.

## 15.2 Why Exception Handling Matters

Professional applications must handle unexpected conditions.

Imagine a machine learning application that tries to load a dataset.

If the dataset does not exist, the application should report the problem rather than terminate unexpectedly without useful information.

Exception handling improves reliability.

---

# PART 16 — COMMON PYTHON EXCEPTIONS

| Exception | Meaning |
|---|---|
| ValueError | Invalid value |
| TypeError | Unsupported type operation |
| FileNotFoundError | File does not exist |
| PermissionError | Operation not permitted |
| ZeroDivisionError | Division by zero |
| KeyError | Missing dictionary key |
| IndexError | Invalid sequence index |
| NameError | Undefined name |
| AttributeError | Missing attribute |
| ImportError | Import problem |
| ModuleNotFoundError | Module not found |
| OSError | Operating-system-related error |
| JSONDecodeError | Invalid JSON document |

Understanding these errors makes debugging easier.

---

# PART 17 — TRY AND EXCEPT

## 17.1 Basic Syntax

```python
try:

    # Code that may raise an exception

except ExceptionType:

    # Handle the error
```

## 17.2 Example

```python
try:

    number = int("hello")

except ValueError:

    print("Invalid integer.")
```

## 17.3 Handling File Errors

```python
try:

    with open("missing.txt", "r", encoding="utf-8") as file:

        print(file.read())

except FileNotFoundError:

    print("The requested file does not exist.")
```

## 17.4 Handling Multiple Exceptions

```python
try:

    number = int(input("Enter a number: "))

    result = 100 / number

except ValueError:

    print("Enter a valid integer.")

except ZeroDivisionError:

    print("Zero is not allowed.")
```

## 17.5 Why Avoid Broad Exception Handling?

Catching every possible exception without understanding it can hide bugs.

Prefer catching specific exceptions when possible.

Use broad exception handling only when there is a clear recovery or reporting strategy.

---

# PART 18 — ELSE AND FINALLY

## 18.1 The Else Block

The else block executes when the try block completes without an exception.

Example:

```python
try:

    number = int("100")

except ValueError:

    print("Invalid number.")

else:

    print("Conversion successful.")
```

## 18.2 The Finally Block

The finally block executes whether an exception occurred or not.

Example:

```python
try:

    print("Working...")

except Exception:

    print("An error occurred.")

finally:

    print("Operation finished.")
```

## 18.3 Applications

Finally blocks can be useful for cleanup operations.

However, context managers are generally preferable for managing files and similar resources.

---

# PART 19 — RAISING EXCEPTIONS

## 19.1 What Does raise Do?

The raise statement allows a developer to explicitly raise an exception.

Example:

```python
def validate_score(score):

    if score < 0:

        raise ValueError("Score cannot be negative.")

    return True
```

## 19.2 Why Raise Exceptions?

Raising exceptions helps enforce rules and prevent invalid data from entering an application.

Examples:

- Negative examination scores.
- Invalid ages.
- Missing configuration values.
- Incorrect model parameters.
- Invalid dataset formats.

---

# PART 20 — CUSTOM EXCEPTIONS

## 20.1 What Is a Custom Exception?

A custom exception is an exception class created by a developer.

Example:

```python
class InvalidScoreError(Exception):
    pass
```

## 20.2 Using It

```python
def validate_score(score):

    if not 0 <= score <= 100:

        raise InvalidScoreError("Invalid score.")

    return True
```

## 20.3 Why Create Custom Exceptions?

Custom exceptions make application errors more descriptive.

For example, an AI training application could define:

- InvalidDatasetError.
- ModelConfigurationError.
- InvalidTrainingParameterError.
- UnsupportedImageFormatError.

These are examples of application-specific error types.

---

# PART 21 — LOGGING

## 21.1 What Is Logging?

Logging records information about application execution.

Instead of relying only on print statements, applications can maintain structured records.

Example:

```python
import logging

logging.basicConfig(level=logging.INFO)

logging.info("Application started.")

logging.warning("Dataset is small.")

logging.error("Training failed.")
```

## 21.2 Logging Levels

| Level | Purpose |
|---|---|
| DEBUG | Detailed diagnostic information |
| INFO | Normal application events |
| WARNING | Something unexpected |
| ERROR | An operation failed |
| CRITICAL | A serious application problem |

## 21.3 Saving Logs to a File

```python
import logging

logging.basicConfig(
    filename="application.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logging.info("Dataset loaded.")
logging.info("Model training started.")
logging.info("Model training completed.")
```

## 21.4 Why Logging Matters in AI?

Logging helps track:

- Dataset loading.
- Training progress.
- Evaluation results.
- Model failures.
- Application errors.
- Deployment events.

For larger applications, configure logging centrally rather than repeatedly calling basicConfig in different modules.

---

# PART 22 — DATA PERSISTENCE

## 22.1 What Is Data Persistence?

Data persistence means preserving information beyond the lifetime of a running program.

Consider:

```python
student = {
    "name": "Ali",
    "score": 90
}
```

This variable exists while the program is running.

When the program finishes, its ordinary in-memory data is no longer available.

If we save the dictionary to JSON, we can load it later.

## 22.2 Persistence Methods

| Method | Common Use |
|---|---|
| TXT | Simple text records |
| CSV | Tabular information |
| JSON | Structured configuration and records |
| SQLite | Relational data storage |
| SQL databases | Larger structured applications |
| Binary files | Specialized binary data |

Different storage technologies solve different problems.

## 22.3 Why Persistence Matters

Without persistence, applications would lose important information every time they stopped.

Persistence is essential for:

- Learning management systems.
- Business applications.
- Machine learning pipelines.
- AI experiment tracking.
- Model metadata.
- User preferences.

---

# PART 23 — STUDENT RECORD MANAGEMENT

## 23.1 Project Objective

Build an application that saves student records.

The application should support:

1. Adding students.
2. Saving student information.
3. Loading student information.
4. Displaying records.
5. Preserving records between executions.

## 23.2 Example Structure

```text
student_management/
    main.py
    students.json
```

## 23.3 Example Data

```json
[
    {
        "id": 1,
        "name": "Ali",
        "score": 88
    },
    {
        "id": 2,
        "name": "Sara",
        "score": 95
    }
]
```

## 23.4 Engineering Lessons

This project introduces:

- File persistence.
- JSON.
- Classes.
- Methods.
- Data validation.
- Reusable functionality.

---

# PART 24 — DATASET MANAGEMENT

## 24.1 What Is a Dataset?

A dataset is a collection of related observations used for analysis or machine learning.

A dataset can contain:

- Rows.
- Columns.
- Features.
- Labels.
- Metadata.

Example:

| Hours Studied | Attendance | Score |
|---:|---:|---:|
| 2 | 80 | 65 |
| 4 | 85 | 75 |
| 6 | 90 | 88 |
| 8 | 95 | 96 |

## 24.2 Saving Datasets

Datasets may be stored in CSV or other formats.

Example:

```python
import csv

data = [
    ["Hours", "Attendance", "Score"],
    [2, 80, 65],
    [4, 85, 75],
    [6, 90, 88]
]

with open("dataset.csv", "w", newline="", encoding="utf-8") as file:

    writer = csv.writer(file)

    writer.writerows(data)
```

## 24.3 Dataset Organization

A practical machine learning project might use:

```text
dataset_project/
    data/
        raw/
        processed/
        external/
    reports/
    models/
```

Keep original raw datasets unchanged where possible, and save processed versions separately.

---

# PART 25 — AI EXPERIMENT TRACKING

## 25.1 What Is an Experiment?

An experiment is a controlled attempt to test an idea or configuration.

For example, you might train two neural networks using different learning rates.

Experiment A:

- Learning rate: 0.001
- Epochs: 50
- Accuracy: 91%

Experiment B:

- Learning rate: 0.0005
- Epochs: 100
- Accuracy: 95%

## 25.2 Why Record Experiments?

Experiment records help engineers:

- Compare model configurations.
- Track performance.
- Reproduce experiments.
- Identify improvements.
- Document failures.

## 25.3 Example Experiment Record

```json
{
    "model": "ImageClassifier",
    "learning_rate": 0.001,
    "epochs": 50,
    "accuracy": 0.91,
    "timestamp": "2026-12-05T10:00:00"
}
```

The timestamp here is an illustrative example.

Later, we'll explore more specialized experiment tracking systems.

---

# PART 26 — CONFIGURATION MANAGEMENT

## 26.1 What Is Configuration?

Configuration describes settings that control application behavior.

Example:

```json
{
    "model": "CNN",
    "learning_rate": 0.001,
    "epochs": 50,
    "batch_size": 32,
    "image_size": 224
}
```

## 26.2 Why Store Configurations Separately?

Separating configuration from code makes applications easier to change.

You can modify a training parameter without rewriting the entire application.

## 26.3 AI Application Example

A deep learning training program may load:

- Learning rate.
- Batch size.
- Number of epochs.
- Image dimensions.
- Model architecture.
- Dataset location.

Important: Do not put passwords, private API keys or other secrets into public configuration files.

---

# PART 27 — BACKUP MANAGEMENT

## 27.1 What Is a Backup?

A backup is a separate copy of information that can help recover data.

## 27.2 Why Are Backups Important?

Backups help protect against:

- Accidental deletion.
- File corruption.
- Hardware problems.
- Incorrect updates.
- Unexpected software failures.

## 27.3 Python Backup Example

```python
import shutil

shutil.copy2(
    "students.csv",
    "students_backup.csv"
)
```

## 27.4 Professional Considerations

A serious backup strategy should consider:

- Multiple copies.
- Different storage locations.
- Versioning.
- Access controls.
- Recovery testing.

A simple file copy is useful for learning but is not a complete backup strategy.

---

# PART 28 — DATA VALIDATION

## 28.1 What Is Data Validation?

Data validation checks whether information satisfies specified rules.

Example:

A student score should be numeric and between 0 and 100.

## 28.2 Example

```python
def validate_score(score):

    if not isinstance(score, (int, float)):

        raise TypeError("Score must be numeric.")

    if not 0 <= score <= 100:

        raise ValueError("Score must be between 0 and 100.")

    return True
```

## 28.3 Why Is Validation Important in AI?

Incorrect data can negatively affect machine learning.

Examples:

- Missing feature values.
- Incorrect labels.
- Invalid image dimensions.
- Unexpected data types.
- Duplicate records.
- Incorrect numerical ranges.

Data validation is a major part of reliable AI engineering.

---

# PART 29 — FILE MANAGEMENT SYSTEMS

A file management application can combine several concepts.

Possible operations:

1. Create a file.
2. Read a file.
3. Rename a file.
4. Delete a file.
5. List directory contents.
6. Check file existence.
7. Display file size.
8. Create directories.
9. Copy files.
10. Generate reports.

This is an excellent beginner software engineering project.

---

# PART 30 — FILE HANDLING IN MACHINE LEARNING

Machine learning applications depend on data.

A typical workflow looks like:

```text
Raw Dataset
     |
     v
File Loading
     |
     v
Data Validation
     |
     v
Data Cleaning
     |
     v
Feature Engineering
     |
     v
Model Training
     |
     v
Model Evaluation
     |
     v
Save Results
```

File handling supports several steps in this workflow.

Later, Pandas and NumPy will make data processing much more powerful.

---

# PART 31 — FILE HANDLING IN DEEP LEARNING

Deep learning systems also need organized storage.

A computer vision project might contain:

```text
image_classifier/
    data/
        train/
        validation/
        test/

    configs/
        model_config.json

    models/
        cnn.py

    checkpoints/

    logs/

    reports/

    train.py
    evaluate.py
    predict.py
```

## 31.1 Training Data

Stores the images used during training.

## 31.2 Validation Data

Used to monitor model performance during development.

## 31.3 Testing Data

Used for final evaluation on held-out examples.

## 31.4 Checkpoints

Store saved model states so training can be resumed or a model can be evaluated later.

## 31.5 Logs

Record training and application events.

File management becomes increasingly important as deep learning projects grow.

---

# PART 32 — COMMON FILE HANDLING MISTAKES

## Mistake 1: Forgetting to Close Files

Solution: Prefer context managers.

## Mistake 2: Using Write Mode Accidentally

Write mode replaces existing contents.

Solution: Understand the selected mode before writing.

## Mistake 3: Ignoring Encoding

Solution: Specify UTF-8 when working with text.

## Mistake 4: Ignoring Missing Files

Solution: Handle FileNotFoundError.

## Mistake 5: Reading Huge Files Entirely

Solution: Iterate through files when appropriate.

## Mistake 6: Using Incorrect Paths

Solution: Use pathlib and inspect the current working directory.

## Mistake 7: Ignoring Data Validation

Solution: Validate input before processing or storing it.

## Mistake 8: Saving Everything in One Directory

Solution: Organize files by responsibility.

## Mistake 9: Deleting Important Files

Solution: Check paths and create backups before destructive operations.

## Mistake 10: Ignoring Application Errors

Solution: Use specific exception handling and logging.

---

# PART 33 — PROFESSIONAL BEST PRACTICES

1. Prefer context managers.
2. Specify file encodings.
3. Use pathlib for paths.
4. Organize directories logically.
5. Validate information before saving.
6. Handle expected exceptions.
7. Avoid silently ignoring errors.
8. Keep backups of important data.
9. Use JSON for suitable structured data.
10. Use CSV for suitable tabular data.
11. Use logging for application records.
12. Separate raw and processed datasets.
13. Keep secrets out of repositories.
14. Avoid unnecessary file duplication.
15. Document file formats.
16. Test file operations.
17. Avoid destructive operations without checks.
18. Use meaningful filenames.
19. Keep storage and application logic separate.
20. Make data recovery a design consideration.

---

# PART 34 — BEGINNER EXERCISES

Complete these independently.

1. Create a file called introduction.txt.
2. Write five lines about Python.
3. Read and display the file.
4. Append three additional lines.
5. Count the words in the file.
6. Count the number of lines.
7. Create a directory called practice.
8. Create five text files inside it.
9. Display all filenames.
10. Rename one file.
11. Check whether a file exists.
12. Display the size of a file.
13. Write ten programming topics into a text file.
14. Read those topics using a loop.
15. Create a backup of a text file.

---

# PART 35 — INTERMEDIATE EXERCISES

16. Create a CSV file containing ten students.
17. Read the CSV file using csv.reader.
18. Read the same file using csv.DictReader.
19. Create a JSON student record.
20. Save the JSON record.
21. Load the JSON record.
22. Update a JSON record.
23. Handle a missing file.
24. Handle invalid JSON.
25. Handle invalid numeric input.
26. Create a custom exception.
27. Create a logging file.
28. Record application events.
29. Build a student record manager.
30. Create a configuration management class.

---

# PART 36 — ADVANCED ENGINEERING EXERCISES

31. Build a dataset management application.
32. Build an experiment tracking application.
33. Create a backup management system.
34. Build a file management application.
35. Create a data validation module.
36. Create a report generation system.
37. Build a JSON-based student database.
38. Build a CSV-based examination analysis tool.
39. Design a machine learning dataset directory.
40. Design a deep learning checkpoint directory.
41. Create a configuration loader for a CNN.
42. Create a reusable file utility module.
43. Build an application that records training history.
44. Build a project workspace analyzer.
45. Create a complete file-based student management system.

---

# PART 37 — REVISION QUESTIONS

Answer these without looking at the notes.

1. What is file handling?
2. Why do applications need persistent storage?
3. What does open() do?
4. What is the difference between read and write modes?
5. What does append mode do?
6. What is exclusive file creation?
7. What does close() do?
8. Why use context managers?
9. What is the difference between read() and readline()?
10. What does readlines() return?
11. What is a file pointer?
12. What do seek() and tell() do?
13. What is pathlib?
14. How do you create a directory?
15. How do you check whether a file exists?
16. What does unlink() do?
17. What is CSV?
18. What is the difference between csv.reader and csv.DictReader?
19. What is JSON?
20. What is serialization?
21. What is deserialization?
22. What is an exception?
23. What is the purpose of try and except?
24. When does else execute?
25. When does finally execute?
26. What does raise do?
27. What is a custom exception?
28. What is logging?
29. What is data persistence?
30. Why is data validation important in AI?
31. Why are backups useful?
32. Why do machine learning projects need configuration files?
33. What is experiment tracking?
34. How do checkpoints help deep learning?
35. Why should raw and processed datasets be separated?

---

# PART 38 — PRACTICAL ASSESSMENT

**Total: 100 marks**

| Assessment | Marks |
|---|---:|
| File opening and reading | 10 |
| Writing and appending | 10 |
| File modes and context managers | 10 |
| Pathlib and directories | 10 |
| CSV operations | 10 |
| JSON operations | 10 |
| Exception handling | 10 |
| Logging | 10 |
| Data persistence | 10 |
| AI dataset management project | 10 |
| **TOTAL** | **100** |

### Performance targets

- 90–100: Excellent.
- 80–89: Strong understanding.
- 70–79: Good progress.
- 60–69: More practice needed.
- Below 60: Review the concepts and repeat the exercises.

---

# PART 39 — DAY 10 COMPLETION CHECKLIST

## Theory

- [ ] Understand file handling.
- [ ] Understand file modes.
- [ ] Understand reading and writing.
- [ ] Understand appending.
- [ ] Understand context managers.
- [ ] Understand file pointers.
- [ ] Understand pathlib.
- [ ] Understand CSV.
- [ ] Understand JSON.
- [ ] Understand exceptions.
- [ ] Understand custom exceptions.
- [ ] Understand logging.
- [ ] Understand persistence.
- [ ] Understand backups.
- [ ] Understand data validation.

## Practical

- [ ] Save lesson_10.py.
- [ ] Save lesson_10.md.
- [ ] Run the complete Python lesson.
- [ ] Inspect the generated workspace.
- [ ] Read the generated CSV.
- [ ] Read the generated JSON.
- [ ] Inspect the application log.
- [ ] Inspect the experiment records.
- [ ] Build a student manager.
- [ ] Build a dataset manager.
- [ ] Complete the exercises.
- [ ] Push both files to GitHub.

---

# PART 40 — CONNECTION TO THE 14-MONTH ROADMAP

Day 10 is important for the subjects we will study later.

| Future Subject | Application of Today's Knowledge |
|---|---|
| NumPy | Loading numerical data |
| Pandas | Reading CSV datasets |
| Matplotlib | Saving visualization reports |
| Scikit-learn | Loading and saving experiment information |
| Machine Learning | Dataset management |
| Neural Networks | Saving training configurations |
| Computer Vision | Organizing image datasets |
| PyTorch | Saving model checkpoints |
| Transformers | Managing model configurations |
| LLM Engineering | Working with structured data |
| RAG | Loading and managing documents |
| AI Agents | Saving application state |
| Production AI | Logging and data persistence |

---

# PART 41 — PERSONAL LEARNING JOURNAL

## 1. What I learned today

Explain file handling and data persistence in your own words.

## 2. What I built today

List the files, classes and applications you created.

## 3. What I found difficult

Write down the concepts that need more practice.

## 4. What I want to improve

Identify three areas you want to understand better.

## 5. How this connects to AI engineering

Explain how file handling will help you build machine learning and deep learning applications.

---

# FINAL DAY 10 SUMMARY

Today we learned how Python applications interact with files and preserve information.

We studied text files, CSV files, JSON files, directory management, exception handling, custom exceptions, logging, backups and data validation.

We also applied these concepts to student records, dataset management and AI experiment tracking.

The most important lesson is that writing code is only one part of software engineering.

Professional applications must also manage information reliably.

A good AI engineer must understand how to collect, organize, validate, store, retrieve and protect data.

## ENGINEERING PHILOSOPHY

**LEARN → UNDERSTAND → CODE → EXPERIMENT → BUILD → DOCUMENT → IMPROVE**

---

**AI SYSTEMS ENGINEERING**

**MONTH 01 — PYTHON PROGRAMMING**

**DAY 10 — FILE HANDLING, DATA PERSISTENCE AND EXCEPTION HANDLING**

*Learn deeply. Build consistently. Improve endlessly.*
