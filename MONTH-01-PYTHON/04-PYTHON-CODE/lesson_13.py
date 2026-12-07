
"""
=========================================================
DAY 13: FILE HANDLING IN PYTHON
AI SYSTEMS ENGINEERING - 14 MONTHS
=========================================================

Topics:
1. Understanding file handling
2. Opening files
3. Reading files
4. Writing files
5. Appending data
6. Using the with statement
7. Working with file paths
8. Handling file exceptions
9. Reading and writing JSON files
10. Practical mini project

=========================================================
"""

from pathlib import Path
import json


# =========================================================
# 1. INTRODUCTION TO FILE HANDLING
# =========================================================

print("\n========== 1. FILE HANDLING ==========")

"""
File handling allows Python programs to store information
permanently and retrieve it whenever needed.

Common file types:
- .txt  : Text files
- .csv  : Spreadsheet data
- .json : Structured data
- .py   : Python files
"""


# =========================================================
# 2. CREATING A FILE
# =========================================================

print("\n========== 2. CREATING A FILE ==========")

file_path = Path("day13_notes.txt")

file_path.write_text(
    "Welcome to Day 13 of Python Programming!\n",
    encoding="utf-8"
)

print("File created successfully!")


# =========================================================
# 3. READING A FILE
# =========================================================

print("\n========== 3. READING A FILE ==========")

content = file_path.read_text(encoding="utf-8")

print(content)


# =========================================================
# 4. WRITING TO A FILE
# =========================================================

print("\n========== 4. WRITING TO A FILE ==========")

with open("students.txt", "w", encoding="utf-8") as file:
    file.write("Alice\n")
    file.write("John\n")
    file.write("David\n")

print("Student records written successfully!")


# =========================================================
# 5. APPENDING DATA
# =========================================================

print("\n========== 5. APPENDING DATA ==========")

with open("students.txt", "a", encoding="utf-8") as file:
    file.write("Sarah\n")
    file.write("Michael\n")

print("New students added!")


# =========================================================
# 6. READING ALL LINES
# =========================================================

print("\n========== 6. READING ALL LINES ==========")

with open("students.txt", "r", encoding="utf-8") as file:
    students = file.readlines()

for student in students:
    print(student.strip())


# =========================================================
# 7. FILE MODES
# =========================================================

print("\n========== 7. FILE MODES ==========")

"""
'r' = Read
'w' = Write (overwrites existing content)
'a' = Append
'x' = Create a new file (fails if it exists)
'b' = Binary mode
't' = Text mode
"""


# =========================================================
# 8. USING THE WITH STATEMENT
# =========================================================

print("\n========== 8. WITH STATEMENT ==========")

"""
The with statement automatically closes a file
after the operation is completed.
"""

with open("students.txt", "r", encoding="utf-8") as file:
    print(file.read())

print("File automatically closed:", file.closed)


# =========================================================
# 9. FILE EXCEPTION HANDLING
# =========================================================

print("\n========== 9. EXCEPTION HANDLING ==========")

try:
    with open("missing_file.txt", "r", encoding="utf-8") as file:
        print(file.read())

except FileNotFoundError:
    print("Error: The requested file does not exist.")

except PermissionError:
    print("Error: Permission denied.")

except OSError as error:
    print("File operation failed:", error)


# =========================================================
# 10. WORKING WITH FILE PATHS
# =========================================================

print("\n========== 10. FILE PATHS ==========")

current_directory = Path.cwd()

print("Current directory:", current_directory)

print("File exists:", file_path.exists())

print("File name:", file_path.name)

print("File extension:", file_path.suffix)


# =========================================================
# 11. WRITING JSON DATA
# =========================================================

print("\n========== 11. JSON FILE HANDLING ==========")

student = {
    "name": "Abdulsamad",
    "course": "Artificial Intelligence",
    "level": "Beginner",
    "day": 13,
    "skills": [
        "Python",
        "File Handling",
        "Programming"
    ]
}

with open("student.json", "w", encoding="utf-8") as file:
    json.dump(student, file, indent=4)

print("JSON data saved successfully!")


# =========================================================
# 12. READING JSON DATA
# =========================================================

print("\n========== 12. READING JSON DATA ==========")

with open("student.json", "r", encoding="utf-8") as file:
    loaded_student = json.load(file)

print("Student Name:", loaded_student["name"])
print("Course:", loaded_student["course"])
print("Skills:", loaded_student["skills"])


# =========================================================
# 13. PRACTICAL MINI PROJECT
# STUDENT RECORD MANAGEMENT SYSTEM
# =========================================================

print("\n========== 13. STUDENT RECORD SYSTEM ==========")

records_file = Path("student_records.txt")


def add_student(name, course):
    """Save a student record."""

    with open(records_file, "a", encoding="utf-8") as file:
        file.write(f"{name},{course}\n")

    print(f"{name} added successfully!")


def display_students():
    """Display all saved student records."""

    if not records_file.exists():
        print("No student records found.")
        return

    with open(records_file, "r", encoding="utf-8") as file:
        records = file.readlines()

    if not records:
        print("The student database is empty.")
        return

    print("\nSTUDENT DATABASE")

    for index, record in enumerate(records, start=1):
        name, course = record.strip().split(",", maxsplit=1)

        print(f"{index}. Name: {name} | Course: {course}")


# Add sample records
add_student("Abdulsamad", "Artificial Intelligence")
add_student("John", "Computer Science")
add_student("Sarah", "Data Science")

# Display records
display_students()


# =========================================================
# 14. FINAL SUMMARY
# =========================================================

print("\n========== DAY 13 COMPLETED ==========")

print("""
Today we learned:

1. Creating files
2. Reading files
3. Writing files
4. Appending information
5. File modes
6. The with statement
7. File paths
8. File exception handling
9. JSON file handling
10. Building a student record system

NEXT:
Day 14 - Review, Practice and Mini Project.
""")

print("KEEP LEARNING. KEEP BUILDING. KEEP ENGINEERING.")
