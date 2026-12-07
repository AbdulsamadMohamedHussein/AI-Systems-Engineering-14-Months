"""
====================================================================
AI SYSTEMS ENGINEERING — 14-MONTH PROGRAMME
MONTH 01: PYTHON PROGRAMMING
DAY 14: JSON, CSV AND STRUCTURED DATA PROCESSING
====================================================================

Student: Abdulsamad Mohamed Hussein

PURPOSE:
Learn how Python applications store, retrieve, validate, transform,
and process structured data using JSON and CSV.

TOPICS:
1. Introduction to structured data
2. Python dictionaries and lists
3. JSON fundamentals
4. JSON serialization
5. JSON deserialization
6. Reading JSON files
7. Writing JSON files
8. Updating JSON records
9. CSV fundamentals
10. Reading CSV files
11. Writing CSV files
12. Working with DictReader and DictWriter
13. Data validation
14. Data cleaning
15. Exception handling
16. Data conversion
17. Practical mini-projects

====================================================================
"""

# ================================================================
# SECTION 01 — IMPORTS
# ================================================================

import json
import csv
import os
import sys
import time
import math
import logging

from pathlib import Path
from datetime import datetime
from collections import Counter, defaultdict
from typing import Any, Optional


# ================================================================
# SECTION 02 — PROGRAM CONFIGURATION
# ================================================================

PROGRAM_NAME = "AI Systems Engineering"
LESSON_NUMBER = 14
LESSON_TOPIC = "JSON and CSV Processing"

DATA_DIRECTORY = Path("day14_data")

JSON_FILE = DATA_DIRECTORY / "students.json"
CSV_FILE = DATA_DIRECTORY / "students.csv"
OUTPUT_JSON = DATA_DIRECTORY / "processed_students.json"
OUTPUT_CSV = DATA_DIRECTORY / "processed_students.csv"

APP_VERSION = "1.0.0"


# ================================================================
# SECTION 03 — LOGGING CONFIGURATION
# ================================================================

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger(__name__)


# ================================================================
# SECTION 04 — INTRODUCTION TO STRUCTURED DATA
# ================================================================

def introduction():
    """Display the lesson introduction."""

    print("=" * 65)
    print("DAY 14: JSON, CSV AND STRUCTURED DATA PROCESSING")
    print("=" * 65)

    print("Programme:", PROGRAM_NAME)
    print("Lesson:", LESSON_NUMBER)
    print("Topic:", LESSON_TOPIC)
    print("Version:", APP_VERSION)

    print("=" * 65)


# ================================================================
# SECTION 05 — PYTHON DATA STRUCTURES
# ================================================================

def demonstrate_python_dictionary():
    """Demonstrate a Python dictionary."""

    student = {
        "id": 101,
        "name": "Abdulsamad",
        "course": "Artificial Intelligence",
        "grade": 92
    }

    print("\nSTUDENT DICTIONARY")
    print(student)

    print("\nStudent name:", student["name"])
    print("Student grade:", student["grade"])

    return student


def demonstrate_python_list():
    """Demonstrate a list containing multiple records."""

    students = [
        {"id": 101, "name": "Abdulsamad", "grade": 92},
        {"id": 102, "name": "Ahmed", "grade": 85},
        {"id": 103, "name": "Fatima", "grade": 89}
    ]

    print("\nSTUDENT RECORDS")

    for student in students:
        print(student)

    return students


# ================================================================
# SECTION 06 — INTRODUCTION TO JSON
# ================================================================

def explain_json():
    """Explain the JSON data format."""

    print("\nWHAT IS JSON?")
    print("-" * 40)

    print("""
JSON means JavaScript Object Notation.

It is a lightweight data-interchange format.

JSON is commonly used for:

1. APIs
2. Web applications
3. Configuration files
4. Data exchange
5. Machine learning datasets
6. Application storage
7. AI system communication

JSON supports:

- Objects
- Arrays
- Strings
- Numbers
- Booleans
- Null values
    """)


# ================================================================
# SECTION 07 — PYTHON OBJECT TO JSON
# ================================================================

def python_to_json():
    """Convert a Python dictionary into JSON text."""

    student = {
        "id": 101,
        "name": "Abdulsamad",
        "age": 20,
        "department": "Artificial Intelligence",
        "skills": [
            "Python",
            "Machine Learning",
            "Data Science"
        ],
        "active": True
    }

    json_data = json.dumps(student)

    print("\nPYTHON TO JSON")
    print(json_data)

    return json_data


# ================================================================
# SECTION 08 — FORMATTED JSON OUTPUT
# ================================================================

def formatted_json():
    """Create readable JSON using indentation."""

    student = {
        "name": "Abdulsamad",
        "programme": "AI Systems Engineering",
        "learning": {
            "language": "Python",
            "month": 1,
            "lesson": 14
        }
    }

    formatted = json.dumps(
        student,
        indent=4
    )

    print("\nFORMATTED JSON")
    print(formatted)

    return formatted


# ================================================================
# SECTION 09 — JSON SORTING
# ================================================================

def sorted_json():
    """Sort dictionary keys when producing JSON."""

    information = {
        "zebra": 3,
        "apple": 1,
        "banana": 2
    }

    result = json.dumps(
        information,
        indent=4,
        sort_keys=True
    )

    print("\nSORTED JSON")
    print(result)

    return result


# ================================================================
# SECTION 10 — JSON TO PYTHON
# ================================================================

def json_to_python():
    """Convert JSON text into a Python object."""

    json_text = """
    {
        "name": "Abdulsamad",
        "course": "Artificial Intelligence",
        "completed": true,
        "score": 95
    }
    """

    student = json.loads(json_text)

    print("\nJSON TO PYTHON")
    print(student)

    print("Name:", student["name"])
    print("Score:", student["score"])

    return student


# ================================================================
# SECTION 11 — JSON DATA TYPES
# ================================================================

def demonstrate_json_types():
    """Demonstrate common JSON-compatible Python types."""

    data = {
        "string": "Python",
        "integer": 14,
        "float": 95.5,
        "boolean": True,
        "null_value": None,
        "list": [1, 2, 3],
        "object": {
            "language": "Python"
        }
    }

    print("\nJSON DATA TYPES")

    print(json.dumps(data, indent=4))

    return data


# ================================================================
# SECTION 12 — CREATE DATA DIRECTORY
# ================================================================

def create_data_directory():
    """Create the application's data directory."""

    DATA_DIRECTORY.mkdir(
        parents=True,
        exist_ok=True
    )

    print("\nData directory created:")
    print(DATA_DIRECTORY.resolve())


# ================================================================
# SECTION 13 — WRITE JSON FILE
# ================================================================

def write_json_file(filename, data):
    """Write Python data into a JSON file."""

    try:
        filename = Path(filename)

        filename.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        with filename.open(
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                data,
                file,
                indent=4,
                ensure_ascii=False
            )

        logger.info("JSON file successfully written: %s", filename)

        return True

    except (OSError, TypeError, ValueError) as error:

        logger.error("JSON writing failed: %s", error)

        return False


# ================================================================
# SECTION 14 — READ JSON FILE
# ================================================================

def read_json_file(filename):
    """Read structured information from a JSON file."""

    try:
        filename = Path(filename)

        with filename.open(
            "r",
            encoding="utf-8"
        ) as file:

            data = json.load(file)

        logger.info("JSON file successfully loaded.")

        return data

    except FileNotFoundError:

        logger.error("JSON file does not exist.")

    except json.JSONDecodeError:

        logger.error("JSON file contains invalid JSON.")

    except OSError as error:

        logger.error("File reading error: %s", error)

    return None


# ================================================================
# SECTION 15 — CREATE SAMPLE STUDENT DATA
# ================================================================

def create_student_records():
    """Generate sample student records."""

    students = [
        {
            "id": 101,
            "name": "Abdulsamad",
            "age": 20,
            "course": "Artificial Intelligence",
            "grade": 92,
            "active": True
        },
        {
            "id": 102,
            "name": "Ahmed",
            "age": 21,
            "course": "Computer Science",
            "grade": 85,
            "active": True
        },
        {
            "id": 103,
            "name": "Fatima",
            "age": 19,
            "course": "Data Science",
            "grade": 89,
            "active": True
        },
        {
            "id": 104,
            "name": "Mohamed",
            "age": 22,
            "course": "Software Engineering",
            "grade": 78,
            "active": False
        },
        {
            "id": 105,
            "name": "Aisha",
            "age": 20,
            "course": "Machine Learning",
            "grade": 96,
            "active": True
        }
    ]

    return students


# ================================================================
# SECTION 16 — DISPLAY STUDENT RECORDS
# ================================================================

def display_students(students):
    """Display student records in a readable format."""

    print("\nSTUDENT DATABASE")
    print("=" * 65)

    for student in students:

        print(
            f"ID: {student['id']} | "
            f"Name: {student['name']} | "
            f"Course: {student['course']} | "
            f"Grade: {student['grade']}"
        )


# ================================================================
# SECTION 17 — SEARCH JSON RECORDS
# ================================================================

def find_student_by_id(students, student_id):
    """Search student records using their IDs."""

    for student in students:

        if student["id"] == student_id:

            return student

    return None


def find_student_by_name(students, name):
    """Search student records using their names."""

    search_name = name.strip().lower()

    for student in students:

        if student["name"].lower() == search_name:

            return student

    return None


# ================================================================
# SECTION 18 — UPDATE STUDENT RECORDS
# ================================================================

def update_student_grade(students, student_id, new_grade):
    """Update a student's grade."""

    if not isinstance(new_grade, (int, float)):
        raise TypeError("Grade must be numeric.")

    if not 0 <= new_grade <= 100:
        raise ValueError("Grade must be between 0 and 100.")

    student = find_student_by_id(
        students,
        student_id
    )

    if student is None:
        return False

    student["grade"] = new_grade

    return True


# ================================================================
# SECTION 19 — ADD STUDENT RECORD
# ================================================================

def add_student(students, student):
    """Add a new student while preventing duplicate IDs."""

    required_fields = {
        "id",
        "name",
        "age",
        "course",
        "grade",
        "active"
    }

    if not required_fields.issubset(student):
        raise ValueError("Student record is missing required fields.")

    if find_student_by_id(students, student["id"]):
        raise ValueError("Student ID already exists.")

    students.append(student)

    return True


# ================================================================
# SECTION 20 — DELETE STUDENT RECORD
# ================================================================

def delete_student(students, student_id):
    """Delete a student by ID."""

    student = find_student_by_id(
        students,
        student_id
    )

    if student is None:
        return False

    students.remove(student)

    return True


# ================================================================
# SECTION 21 — FILTER STUDENTS
# ================================================================

def filter_students_by_grade(students, minimum_grade):
    """Return students whose grades meet a minimum."""

    return [
        student
        for student in students
        if student["grade"] >= minimum_grade
    ]


def filter_active_students(students):
    """Return only active students."""

    return [
        student
        for student in students
        if student["active"]
    ]


# ================================================================
# SECTION 22 — SORT STUDENT RECORDS
# ================================================================

def sort_students_by_grade(students):
    """Sort students from highest to lowest grade."""

    return sorted(
        students,
        key=lambda student: student["grade"],
        reverse=True
    )


def sort_students_by_name(students):
    """Sort student names alphabetically."""

    return sorted(
        students,
        key=lambda student: student["name"].lower()
    )


# ================================================================
# SECTION 23 — BASIC DATA ANALYSIS
# ================================================================

def calculate_average_grade(students):
    """Calculate the average grade."""

    if not students:
        return 0

    total = sum(
        student["grade"]
        for student in students
    )

    return total / len(students)


def find_highest_grade(students):
    """Find the student with the highest grade."""

    if not students:
        return None

    return max(
        students,
        key=lambda student: student["grade"]
    )


def find_lowest_grade(students):
    """Find the student with the lowest grade."""

    if not students:
        return None

    return min(
        students,
        key=lambda student: student["grade"]
    )


# ================================================================
# SECTION 24 — JSON VALIDATION
# ================================================================

def validate_student_record(student):
    """Validate the structure of a student record."""

    required_fields = [
        "id",
        "name",
        "age",
        "course",
        "grade",
        "active"
    ]

    errors = []

    for field in required_fields:

        if field not in student:
            errors.append(f"Missing field: {field}")

    if "name" in student:

        if not isinstance(student["name"], str):
            errors.append("Name must be a string.")

    if "grade" in student:

        if not isinstance(student["grade"], (int, float)):
            errors.append("Grade must be numeric.")

        elif not 0 <= student["grade"] <= 100:
            errors.append("Grade must be between 0 and 100.")

    return errors


# ================================================================
# SECTION 25 — JSON ROUND-TRIP TEST
# ================================================================

def json_round_trip(data):
    """Convert Python data to JSON and back."""

    serialized = json.dumps(data)

    deserialized = json.loads(serialized)

    print("\nJSON ROUND-TRIP")
    print("Original:", data)
    print("Recovered:", deserialized)

    return deserialized


# ================================================================
# SECTION 26 — INTRODUCTION TO CSV
# ================================================================

def explain_csv():
    """Explain the CSV format."""

    print("\nWHAT IS CSV?")
    print("-" * 40)

    print("""
CSV means Comma-Separated Values.

It stores tabular data in rows and columns.

Common applications include:

1. Student databases
2. Business reports
3. Financial records
4. Data science datasets
5. Machine learning training data
6. Spreadsheet exchange
7. Research datasets
    """)


# ================================================================
# SECTION 27 — WRITE CSV FILE
# ================================================================

def write_csv_file(filename, students):
    """Write student records into a CSV file."""

    if not students:
        logger.warning("No records available for CSV export.")
        return False

    try:

        filename = Path(filename)

        filename.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        fieldnames = list(students[0].keys())

        with filename.open(
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.DictWriter(
                file,
                fieldnames=fieldnames
            )

            writer.writeheader()

            writer.writerows(students)

        logger.info("CSV file successfully written.")

        return True

    except (OSError, csv.Error) as error:

        logger.error("CSV writing failed: %s", error)

        return False


# ================================================================
# SECTION 28 — READ CSV FILE
# ================================================================

def read_csv_file(filename):
    """Read CSV records into a list of dictionaries."""

    try:

        filename = Path(filename)

        with filename.open(
            "r",
            newline="",
            encoding="utf-8"
        ) as file:

            reader = csv.DictReader(file)

            records = list(reader)

        logger.info("CSV records successfully loaded.")

        return records

    except FileNotFoundError:

        logger.error("CSV file does not exist.")

    except (OSError, csv.Error) as error:

        logger.error("CSV reading failed: %s", error)

    return []


# ================================================================
# SECTION 29 — CSV USING READER
# ================================================================

def demonstrate_csv_reader():
    """Demonstrate csv.reader with rows and columns."""

    sample_data = [
        ["ID", "Name", "Grade"],
        [101, "Abdulsamad", 92],
        [102, "Ahmed", 85],
        [103, "Fatima", 89]
    ]

    print("\nCSV READER CONCEPT")

    for row in sample_data:
        print(row)


# ================================================================
# SECTION 30 — CSV USING DICTREADER
# ================================================================

def demonstrate_dictreader(filename):
    """Demonstrate accessing CSV data using column names."""

    records = read_csv_file(filename)

    for record in records:

        print(
            "Name:",
            record.get("name"),
            "| Grade:",
            record.get("grade")
        )


# ================================================================
# SECTION 31 — CSV AND JSON CONVERSION
# ================================================================

def csv_to_json(csv_filename, json_filename):
    """Convert CSV records into a JSON file."""

    records = read_csv_file(csv_filename)

    if not records:
        return False

    success = write_json_file(
        json_filename,
        records
    )

    return success


def json_to_csv(json_filename, csv_filename):
    """Convert JSON records into a CSV file."""

    records = read_json_file(json_filename)

    if not isinstance(records, list) or not records:
        return False

    return write_csv_file(
        csv_filename,
        records
    )


# ================================================================
# SECTION 32 — DATA TYPE CONVERSION
# ================================================================

def convert_student_types(records):
    """Convert CSV string values into appropriate Python types."""

    converted = []

    for record in records:

        try:

            student = {
                "id": int(record["id"]),
                "name": str(record["name"]),
                "age": int(record["age"]),
                "course": str(record["course"]),
                "grade": float(record["grade"]),
                "active": str(record["active"]).lower() == "true"
            }

            converted.append(student)

        except (ValueError, KeyError) as error:

            logger.warning(
                "Skipping invalid record: %s",
                error
            )

    return converted


# ================================================================
# SECTION 33 — REMOVE DUPLICATES
# ================================================================

def remove_duplicate_students(students):
    """Remove duplicate student IDs."""

    unique_students = {}

    for student in students:

        unique_students[student["id"]] = student

    return list(unique_students.values())


# ================================================================
# SECTION 34 — DATA CLEANING
# ================================================================

def clean_student_records(students):
    """Clean whitespace and normalize student information."""

    cleaned = []

    for student in students:

        record = student.copy()

        if isinstance(record.get("name"), str):
            record["name"] = record["name"].strip()

        if isinstance(record.get("course"), str):
            record["course"] = record["course"].strip()

        cleaned.append(record)

    return cleaned


# ================================================================
# SECTION 35 — DATA SUMMARY
# ================================================================

def generate_student_summary(students):
    """Generate a summary of student performance."""

    if not students:
        return {}

    grades = [
        student["grade"]
        for student in students
    ]

    summary = {
        "total_students": len(students),
        "average_grade": sum(grades) / len(grades),
        "highest_grade": max(grades),
        "lowest_grade": min(grades),
        "active_students": len(filter_active_students(students))
    }

    return summary


# ================================================================
# SECTION 36 — DISPLAY SUMMARY
# ================================================================

def display_summary(summary):
    """Display student statistics."""

    print("\nSTUDENT PERFORMANCE SUMMARY")
    print("=" * 45)

    for key, value in summary.items():

        print(f"{key.replace('_', ' ').title()}: {value}")


# ================================================================
# SECTION 37 — DATA EXPORT
# ================================================================

def export_student_data(students):
    """Export student records into JSON and CSV."""

    json_success = write_json_file(
        OUTPUT_JSON,
        students
    )

    csv_success = write_csv_file(
        OUTPUT_CSV,
        students
    )

    print("\nEXPORT RESULTS")
    print("JSON:", json_success)
    print("CSV:", csv_success)


# ================================================================
# SECTION 38 — TEST JSON AND CSV OPERATIONS
# ================================================================

def run_data_processing_demo():
    """Run the main demonstration."""

    introduction()

    create_data_directory()

    students = create_student_records()

    display_students(students)

    write_json_file(
        JSON_FILE,
        students
    )

    write_csv_file(
        CSV_FILE,
        students
    )

    loaded_students = read_json_file(
        JSON_FILE
    )

    if loaded_students is None:
        print("Could not load student data.")
        return

    print("\nSEARCH RESULT")

    result = find_student_by_id(
        loaded_students,
        101
    )

    print(result)

    print("\nTOP PERFORMING STUDENTS")

    top_students = sort_students_by_grade(
        loaded_students
    )

    for student in top_students:
        print(student["name"], student["grade"])

    summary = generate_student_summary(
        loaded_students
    )

    display_summary(summary)

    export_student_data(
        loaded_students
    )


# ================================================================
# SECTION 39 — MAIN ENTRY POINT
# ================================================================

if __name__ == "__main__":

    run_data_processing_demo()

# ================================================================
# END OF PART 1
# ================================================================
