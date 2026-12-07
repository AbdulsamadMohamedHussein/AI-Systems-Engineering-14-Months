
# DAY 13: FILE HANDLING IN PYTHON

## AI SYSTEMS ENGINEERING — 14-MONTH PROGRAMME

**Month:** 01 — Python Programming Foundations  
**Day:** 13  
**Topic:** File Handling in Python  
**Level:** Beginner to Intermediate  
**Status:** In Progress

---

## 1. LEARNING OBJECTIVES

By the end of this lesson, I should understand how to:

- Explain file handling in Python.
- Create files.
- Open and close files.
- Read information from files.
- Write information into files.
- Append new information.
- Understand different file modes.
- Use the `with` statement.
- Work with file paths using pathlib.
- Handle file-related exceptions.
- Read and write JSON files.
- Build a basic file-based record management system.

---

## 2. WHAT IS FILE HANDLING?

File handling is the process of creating, reading, writing,
updating and managing files using a programming language.

In Python, file handling allows programs to store information
permanently rather than keeping everything in memory.

### Why is file handling important?

Real-world software applications need to store information.

Examples include:

- Student management systems.
- Banking applications.
- Customer databases.
- AI datasets.
- Configuration files.
- Application logs.
- Machine learning datasets.

File handling is an important foundation for building
real-world software and AI applications.

---

## 3. CREATING FILES

Python can create files using:

```python
with open("example.txt", "w", encoding="utf-8") as file:
    file.write("Hello Python!")
```

The `open()` function opens a file.

The `"w"` mode creates a file if it does not exist.

**Important:** Write mode replaces existing file content.

---

## 4. READING FILES

Python provides different methods for reading files.

### read()

Reads the entire file.

```python
with open("example.txt", "r", encoding="utf-8") as file:
    content = file.read()

print(content)
```

### readline()

Reads one line at a time.

```python
with open("example.txt", "r", encoding="utf-8") as file:
    first_line = file.readline()

print(first_line)
```

### readlines()

Returns all lines as a list.

```python
with open("example.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()

print(lines)
```

---

## 5. WRITING FILES

The `write()` method writes information into a file.

```python
with open("notes.txt", "w", encoding="utf-8") as file:
    file.write("Learning Python File Handling")
```

Multiple lines can be written using newline characters.

```python
with open("notes.txt", "w", encoding="utf-8") as file:
    file.write("Python\n")
    file.write("Artificial Intelligence\n")
    file.write("Machine Learning\n")
```

---

## 6. APPENDING FILES

Appending means adding new information without deleting
the existing content.

```python
with open("notes.txt", "a", encoding="utf-8") as file:
    file.write("\nDeep Learning")
```

The `"a"` mode adds information to the end of a file.

---

## 7. PYTHON FILE MODES

| Mode | Meaning |
|---|---|
| r | Read an existing file |
| w | Write and overwrite |
| a | Append information |
| x | Create a new file |
| b | Binary mode |
| t | Text mode |

Examples:

```python
open("data.txt", "r")
open("data.txt", "w")
open("data.txt", "a")
open("data.txt", "x")
```

---

## 8. THE WITH STATEMENT

The `with` statement is the recommended way to work with files.

Example:

```python
with open("data.txt", "r", encoding="utf-8") as file:
    content = file.read()
    print(content)
```

### Why use with?

- Automatically closes the file.
- Makes code cleaner.
- Helps manage resources.
- Reduces the risk of leaving files open.

---

## 9. FILE EXCEPTION HANDLING

File operations can produce errors.

Common examples:

- FileNotFoundError
- PermissionError
- IsADirectoryError
- OSError

Example:

```python
try:
    with open("unknown.txt", "r", encoding="utf-8") as file:
        print(file.read())

except FileNotFoundError:
    print("File does not exist.")

except PermissionError:
    print("Permission denied.")

except OSError as error:
    print("An operating system error occurred:", error)
```

Exception handling helps programs respond to unexpected
file operations safely.

---

## 10. WORKING WITH FILE PATHS

Python provides the `pathlib` module for working with paths.

```python
from pathlib import Path

file = Path("example.txt")

print(file.exists())
print(file.name)
print(file.suffix)
print(file.parent)
print(Path.cwd())
```

Useful methods:

| Method | Purpose |
|---|---|
| exists() | Checks whether a path exists |
| name | Returns the file name |
| suffix | Returns the file extension |
| parent | Returns the parent directory |
| cwd() | Returns the current directory |

---

## 11. JSON FILE HANDLING

JSON stands for JavaScript Object Notation.

It is a common format for storing and exchanging structured data.

Python provides the built-in `json` module.

### Writing JSON

```python
import json

student = {
    "name": "Abdulsamad",
    "course": "Artificial Intelligence",
    "level": "Beginner"
}

with open("student.json", "w", encoding="utf-8") as file:
    json.dump(student, file, indent=4)
```

### Reading JSON

```python
import json

with open("student.json", "r", encoding="utf-8") as file:
    data = json.load(file)

print(data["name"])
print(data["course"])
```

JSON is especially useful when working with APIs,
configuration files and AI applications.

---

## 12. PRACTICAL PROJECT

### Student Record Management System

**Objective:**

Build a simple system that stores student records in a text file.

The application should:

1. Add a student.
2. Store the student's name.
3. Store the student's course.
4. Display saved students.
5. Read information from the file.
6. Preserve records between program executions.

### Skills demonstrated

- Functions.
- File handling.
- Reading and writing.
- Appending data.
- Exception handling.
- String manipulation.
- Python standard library.

The implementation is available in:

`04-PYTHON-CODE/lesson_13.py`

---

## 13. PRACTICE EXERCISES

### Exercise 1: Create a File

Create a file named `my_profile.txt`.

Write your name, course and learning goals.

### Exercise 2: Read a File

Read the contents of `my_profile.txt` and display them.

### Exercise 3: Append Information

Add a new learning goal without deleting the previous content.

### Exercise 4: Student Database

Create a program that stores at least five student records.

### Exercise 5: JSON

Create a dictionary containing personal learning information
and save it as a JSON file.

### Exercise 6: Exception Handling

Try reading a file that does not exist.

Handle the resulting exception appropriately.

---

## 14. IMPORTANT CONCEPTS LEARNED

| Concept | Understanding |
|---|---|
| open() | Opens a file |
| read() | Reads file content |
| write() | Writes file content |
| readline() | Reads one line |
| readlines() | Reads all lines |
| append mode | Adds new content |
| with statement | Manages file resources |
| pathlib | Works with file paths |
| try/except | Handles file errors |
| json.dump() | Writes JSON data |
| json.load() | Reads JSON data |

---

## 15. CONNECTION TO AI SYSTEMS ENGINEERING

File handling is an important foundation for AI engineering.

It helps engineers work with:

- Training datasets.
- Model configuration files.
- Experiment results.
- Application logs.
- JSON API responses.
- Data preprocessing pipelines.
- Saved model metadata.

Understanding how to manage data is essential before
building more advanced machine learning systems.

---

## 16. LESSON COMPLETION CHECKLIST

- [ ] Understand file handling.
- [ ] Create files.
- [ ] Read files.
- [ ] Write files.
- [ ] Append information.
- [ ] Understand file modes.
- [ ] Use the with statement.
- [ ] Work with pathlib.
- [ ] Handle file exceptions.
- [ ] Read and write JSON.
- [ ] Complete the student record project.
- [ ] Complete practice exercises.

---

## 17. FINAL REFLECTION

Today I learned how Python programs interact with files
and how information can be stored permanently.

I also explored JSON, file paths and exception handling.

These skills provide an important foundation for working
with datasets, APIs and real-world AI applications.

**LEARN → UNDERSTAND → CODE → EXPERIMENT → BUILD → DOCUMENT → IMPROVE**

---

**NEXT LESSON: DAY 14 — REVIEW, PRACTICE AND MINI PROJECT**

AI SYSTEMS ENGINEERING — 14-MONTH PROGRAMME
