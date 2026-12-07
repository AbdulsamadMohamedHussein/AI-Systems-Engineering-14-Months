"""
====================================================================
AI SYSTEMS ENGINEERING — 14-MONTH PROGRAMME
MONTH 01 — PYTHON PROGRAMMING
DAY 16 — DATABASE PROGRAMMING WITH SQLITE
====================================================================

Student: Abdulsamad Mohamed Hussein

TOPIC:
Python Database Engineering and SQL Fundamentals

LEARNING AREAS:
1. Database fundamentals
2. Relational databases
3. SQL fundamentals
4. SQLite
5. Database connections
6. Database creation
7. Table creation
8. Primary keys
9. Foreign keys
10. Data types
11. INSERT operations
12. SELECT operations
13. UPDATE operations
14. DELETE operations
15. WHERE conditions
16. ORDER BY
17. GROUP BY
18. Aggregate functions
19. SQL JOIN operations
20. Database relationships
21. Transactions
22. Rollback and commit
23. SQL injection prevention
24. Error handling
25. Database backups
26. Object-oriented database programming
27. Student Management System
28. Database testing

Python standard library:
sqlite3

====================================================================
"""

# ================================================================
# SECTION 01 — IMPORTS
# ================================================================

import sqlite3
import logging
import os
import json
import shutil
import time

from datetime import datetime, timezone
from pathlib import Path
from contextlib import contextmanager


# ================================================================
# SECTION 02 — APPLICATION CONFIGURATION
# ================================================================

PROGRAM_NAME = "AI Systems Engineering"

LESSON_NUMBER = 16

LESSON_TITLE = "Python Database Programming"

DATABASE_NAME = "day16_students.db"

BACKUP_DIRECTORY = "database_backups"

APPLICATION_VERSION = "1.0.0"


# ================================================================
# SECTION 03 — LOGGING CONFIGURATION
# ================================================================

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger(__name__)


# ================================================================
# SECTION 04 — INTRODUCTION
# ================================================================

def display_introduction():

    print("=" * 70)

    print("DAY 16: PYTHON DATABASE ENGINEERING")

    print("=" * 70)

    print("Programme:", PROGRAM_NAME)

    print("Lesson:", LESSON_NUMBER)

    print("Topic:", LESSON_TITLE)

    print("Version:", APPLICATION_VERSION)

    print("=" * 70)


# ================================================================
# SECTION 05 — WHAT IS A DATABASE?
# ================================================================

def explain_database():

    print("""
WHAT IS A DATABASE?

A database is an organized collection of information.

Databases allow applications to:

1. Store information.
2. Retrieve information.
3. Update information.
4. Delete information.
5. Search information.
6. Organize large datasets.
7. Maintain data consistency.

Examples:

- Banking databases.
- Hospital databases.
- Student databases.
- E-commerce databases.
- AI application databases.
- Customer databases.
    """)


# ================================================================
# SECTION 06 — DATABASE TYPES
# ================================================================

DATABASE_TYPES = {

    "Relational": "Organizes information into related tables.",

    "Document": "Stores document-oriented information.",

    "Key-Value": "Stores values associated with keys.",

    "Graph": "Stores entities and their relationships.",

    "Time-Series": "Stores time-indexed information."

}


def explain_database_types():

    print("\nDATABASE TYPES")

    for database_type, description in DATABASE_TYPES.items():

        print(f"{database_type}: {description}")


# ================================================================
# SECTION 07 — WHAT IS SQLITE?
# ================================================================

def explain_sqlite():

    print("""
WHAT IS SQLITE?

SQLite is a lightweight relational database engine.

Important characteristics:

1. Serverless architecture.
2. Self-contained database.
3. Transaction support.
4. SQL language support.
5. File-based storage.
6. No separate database server required.

Python includes sqlite3 in its standard library.

This means we can create and manage databases
without installing an external Python package.
    """)


# ================================================================
# SECTION 08 — DATABASE CONNECTION
# ================================================================

def connect_database(database_name=DATABASE_NAME):

    try:

        connection = sqlite3.connect(database_name)

        connection.row_factory = sqlite3.Row

        logger.info(
            "Connected to database: %s",
            database_name
        )

        return connection

    except sqlite3.Error as error:

        logger.error(
            "Database connection failed: %s",
            error
        )

        raise


# ================================================================
# SECTION 09 — DATABASE CONTEXT MANAGER
# ================================================================

@contextmanager
def database_connection(database_name=DATABASE_NAME):

    connection = connect_database(database_name)

    try:

        yield connection

        connection.commit()

    except Exception:

        connection.rollback()

        raise

    finally:

        connection.close()


# ================================================================
# SECTION 10 — CREATE DATABASE
# ================================================================

def create_database(database_name=DATABASE_NAME):

    with database_connection(database_name):

        print("Database is ready.")

        print("Database:", database_name)


# ================================================================
# SECTION 11 — DATABASE INFORMATION
# ================================================================

def display_database_information(database_name=DATABASE_NAME):

    exists = os.path.exists(database_name)

    print("\nDATABASE INFORMATION")

    print("Name:", database_name)

    print("Exists:", exists)

    if exists:

        print(
            "Size:",
            os.path.getsize(database_name),
            "bytes"
        )


# ================================================================
# SECTION 12 — CREATE STUDENTS TABLE
# ================================================================

def create_students_table(connection):

    query = """

    CREATE TABLE IF NOT EXISTS students (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        first_name TEXT NOT NULL,

        last_name TEXT NOT NULL,

        email TEXT UNIQUE NOT NULL,

        age INTEGER CHECK(age >= 0),

        course TEXT NOT NULL,

        grade REAL DEFAULT 0,

        created_at TEXT NOT NULL

    );

    """

    connection.execute(query)

    connection.commit()

    logger.info("Students table created.")


# ================================================================
# SECTION 13 — CREATE COURSES TABLE
# ================================================================

def create_courses_table(connection):

    query = """

    CREATE TABLE IF NOT EXISTS courses (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        course_name TEXT UNIQUE NOT NULL,

        description TEXT,

        duration_months INTEGER NOT NULL

    );

    """

    connection.execute(query)

    connection.commit()

    logger.info("Courses table created.")


# ================================================================
# SECTION 14 — CREATE ENROLLMENTS TABLE
# ================================================================

def create_enrollments_table(connection):

    query = """

    CREATE TABLE IF NOT EXISTS enrollments (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        student_id INTEGER NOT NULL,

        course_id INTEGER NOT NULL,

        enrollment_date TEXT NOT NULL,

        status TEXT DEFAULT 'Active',

        FOREIGN KEY(student_id)
            REFERENCES students(id),

        FOREIGN KEY(course_id)
            REFERENCES courses(id),

        UNIQUE(student_id, course_id)

    );

    """

    connection.execute(query)

    connection.commit()

    logger.info("Enrollments table created.")


# ================================================================
# SECTION 15 — CREATE ALL TABLES
# ================================================================

def initialize_database(connection):

    connection.execute("PRAGMA foreign_keys = ON")

    create_students_table(connection)

    create_courses_table(connection)

    create_enrollments_table(connection)

    print("All database tables initialized.")


# ================================================================
# SECTION 16 — DISPLAY TABLE STRUCTURE
# ================================================================

def display_table_structure(
    connection,
    table_name
):

    allowed_tables = {

        "students",

        "courses",

        "enrollments"

    }

    if table_name not in allowed_tables:

        raise ValueError("Unknown table.")

    query = f"PRAGMA table_info({table_name})"

    columns = connection.execute(query).fetchall()

    print(f"\nSTRUCTURE: {table_name}")

    for column in columns:

        print(dict(column))


# ================================================================
# SECTION 17 — INSERT STUDENT
# ================================================================

def insert_student(
    connection,
    first_name,
    last_name,
    email,
    age,
    course,
    grade=0
):

    query = """

    INSERT INTO students (

        first_name,
        last_name,
        email,
        age,
        course,
        grade,
        created_at

    )

    VALUES (?, ?, ?, ?, ?, ?, ?)

    """

    values = (

        first_name,

        last_name,

        email,

        age,

        course,

        grade,

        datetime.now(timezone.utc).isoformat()

    )

    try:

        cursor = connection.execute(query, values)

        connection.commit()

        logger.info(
            "Student inserted with ID %s",
            cursor.lastrowid
        )

        return cursor.lastrowid

    except sqlite3.IntegrityError as error:

        connection.rollback()

        logger.error(
            "Student insertion failed: %s",
            error
        )

        return None


# ================================================================
# SECTION 18 — INSERT COURSE
# ================================================================

def insert_course(
    connection,
    course_name,
    description,
    duration_months
):

    query = """

    INSERT INTO courses (

        course_name,

        description,

        duration_months

    )

    VALUES (?, ?, ?)

    """

    try:

        cursor = connection.execute(

            query,

            (
                course_name,
                description,
                duration_months
            )

        )

        connection.commit()

        return cursor.lastrowid

    except sqlite3.IntegrityError as error:

        connection.rollback()

        logger.error("Course insertion failed: %s", error)

        return None


# ================================================================
# SECTION 19 — SELECT ALL STUDENTS
# ================================================================

def get_all_students(connection):

    query = """

    SELECT *

    FROM students

    ORDER BY id ASC

    """

    return connection.execute(query).fetchall()


# ================================================================
# SECTION 20 — SELECT STUDENT BY ID
# ================================================================

def get_student_by_id(connection, student_id):

    query = """

    SELECT *

    FROM students

    WHERE id = ?

    """

    return connection.execute(
        query,
        (student_id,)
    ).fetchone()


# ================================================================
# SECTION 21 — SELECT STUDENT BY EMAIL
# ================================================================

def get_student_by_email(connection, email):

    query = """

    SELECT *

    FROM students

    WHERE email = ?

    """

    return connection.execute(
        query,
        (email,)
    ).fetchone()


# ================================================================
# SECTION 22 — SEARCH STUDENTS
# ================================================================

def search_students(connection, keyword):

    query = """

    SELECT *

    FROM students

    WHERE first_name LIKE ?

       OR last_name LIKE ?

       OR email LIKE ?

    ORDER BY first_name

    """

    pattern = f"%{keyword}%"

    return connection.execute(

        query,

        (pattern, pattern, pattern)

    ).fetchall()


# ================================================================
# SECTION 23 — FILTER BY COURSE
# ================================================================

def get_students_by_course(connection, course):

    query = """

    SELECT *

    FROM students

    WHERE course = ?

    """

    return connection.execute(
        query,
        (course,)
    ).fetchall()


# ================================================================
# SECTION 24 — UPDATE STUDENT EMAIL
# ================================================================

def update_student_email(
    connection,
    student_id,
    new_email
):

    query = """

    UPDATE students

    SET email = ?

    WHERE id = ?

    """

    try:

        cursor = connection.execute(
            query,
            (new_email, student_id)
        )

        connection.commit()

        return cursor.rowcount > 0

    except sqlite3.IntegrityError as error:

        connection.rollback()

        logger.error(
            "Email update failed: %s",
            error
        )

        return False


# ================================================================
# SECTION 25 — UPDATE STUDENT GRADE
# ================================================================

def update_student_grade(
    connection,
    student_id,
    new_grade
):

    if not 0 <= new_grade <= 100:

        raise ValueError(
            "Grade must be between 0 and 100."
        )

    query = """

    UPDATE students

    SET grade = ?

    WHERE id = ?

    """

    cursor = connection.execute(
        query,
        (new_grade, student_id)
    )

    connection.commit()

    return cursor.rowcount > 0


# ================================================================
# SECTION 26 — UPDATE STUDENT COURSE
# ================================================================

def update_student_course(
    connection,
    student_id,
    new_course
):

    query = """

    UPDATE students

    SET course = ?

    WHERE id = ?

    """

    cursor = connection.execute(
        query,
        (new_course, student_id)
    )

    connection.commit()

    return cursor.rowcount > 0


# ================================================================
# SECTION 27 — DELETE STUDENT
# ================================================================

def delete_student(connection, student_id):

    query = """

    DELETE FROM students

    WHERE id = ?

    """

    cursor = connection.execute(
        query,
        (student_id,)
    )

    connection.commit()

    return cursor.rowcount > 0


# ================================================================
# SECTION 28 — COUNT STUDENTS
# ================================================================

def count_students(connection):

    query = """

    SELECT COUNT(*)

    FROM students

    """

    result = connection.execute(query).fetchone()

    return result[0]


# ================================================================
# SECTION 29 — AVERAGE GRADE
# ================================================================

def calculate_average_grade(connection):

    query = """

    SELECT AVG(grade)

    FROM students

    """

    result = connection.execute(query).fetchone()

    return result[0] or 0


# ================================================================
# SECTION 30 — HIGHEST GRADE
# ================================================================

def get_highest_grade(connection):

    query = """

    SELECT MAX(grade)

    FROM students

    """

    result = connection.execute(query).fetchone()

    return result[0]


# ================================================================
# SECTION 31 — LOWEST GRADE
# ================================================================

def get_lowest_grade(connection):

    query = """

    SELECT MIN(grade)

    FROM students

    """

    result = connection.execute(query).fetchone()

    return result[0]


# ================================================================
# SECTION 32 — TOTAL GRADE
# ================================================================

def calculate_total_grades(connection):

    query = """

    SELECT SUM(grade)

    FROM students

    """

    result = connection.execute(query).fetchone()

    return result[0] or 0


# ================================================================
# SECTION 33 — ORDER STUDENTS BY GRADE
# ================================================================

def order_students_by_grade(
    connection,
    descending=True
):

    direction = "DESC" if descending else "ASC"

    query = f"""

    SELECT *

    FROM students

    ORDER BY grade {direction}

    """

    return connection.execute(query).fetchall()


# ================================================================
# SECTION 34 — GROUP STUDENTS BY COURSE
# ================================================================

def group_students_by_course(connection):

    query = """

    SELECT

        course,

        COUNT(*) AS student_count,

        AVG(grade) AS average_grade

    FROM students

    GROUP BY course

    ORDER BY student_count DESC

    """

    return connection.execute(query).fetchall()


# ================================================================
# SECTION 35 — GRADE CLASSIFICATION
# ================================================================

def classify_grade(grade):

    if grade >= 90:

        return "Excellent"

    elif grade >= 80:

        return "Very Good"

    elif grade >= 70:

        return "Good"

    elif grade >= 60:

        return "Satisfactory"

    else:

        return "Needs Improvement"


# ================================================================
# SECTION 36 — DISPLAY STUDENT
# ================================================================

def display_student(student):

    if student is None:

        print("Student not found.")

        return

    print("\nSTUDENT INFORMATION")

    print("-" * 50)

    print("ID:", student["id"])

    print("First name:", student["first_name"])

    print("Last name:", student["last_name"])

    print("Email:", student["email"])

    print("Age:", student["age"])

    print("Course:", student["course"])

    print("Grade:", student["grade"])

    print(
        "Classification:",
        classify_grade(student["grade"])
    )


# ================================================================
# SECTION 37 — DISPLAY ALL STUDENTS
# ================================================================

def display_all_students(connection):

    students = get_all_students(connection)

    print("\nALL STUDENTS")

    print("=" * 80)

    if not students:

        print("No students registered.")

        return

    for student in students:

        display_student(student)


# ================================================================
# SECTION 38 — CREATE ENROLLMENT
# ================================================================

def enroll_student(
    connection,
    student_id,
    course_id
):

    query = """

    INSERT INTO enrollments (

        student_id,

        course_id,

        enrollment_date

    )

    VALUES (?, ?, ?)

    """

    try:

        cursor = connection.execute(

            query,

            (

                student_id,

                course_id,

                datetime.now(timezone.utc).isoformat()

            )

        )

        connection.commit()

        return cursor.lastrowid

    except sqlite3.IntegrityError as error:

        connection.rollback()

        logger.error(
            "Enrollment failed: %s",
            error
        )

        return None


# ================================================================
# SECTION 39 — DISPLAY STUDENT ENROLLMENTS
# ================================================================

def get_student_enrollments(connection, student_id):

    query = """

    SELECT

        students.first_name,

        students.last_name,

        courses.course_name,

        enrollments.enrollment_date,

        enrollments.status

    FROM enrollments

    INNER JOIN students

        ON enrollments.student_id = students.id

    INNER JOIN courses

        ON enrollments.course_id = courses.id

    WHERE students.id = ?

    """

    return connection.execute(
        query,
        (student_id,)
    ).fetchall()


# ================================================================
# SECTION 40 — JOIN STUDENTS AND COURSES
# ================================================================

def get_all_enrollment_information(connection):

    query = """

    SELECT

        students.id,

        students.first_name,

        students.last_name,

        courses.course_name,

        enrollments.status

    FROM enrollments

    INNER JOIN students

        ON enrollments.student_id = students.id

    INNER JOIN courses

        ON enrollments.course_id = courses.id

    ORDER BY students.id

    """

    return connection.execute(query).fetchall()


# ================================================================
# SECTION 41 — LEFT JOIN
# ================================================================

def get_students_with_optional_enrollments(connection):

    query = """

    SELECT

        students.id,

        students.first_name,

        students.last_name,

        courses.course_name

    FROM students

    LEFT JOIN enrollments

        ON students.id = enrollments.student_id

    LEFT JOIN courses

        ON enrollments.course_id = courses.id

    """

    return connection.execute(query).fetchall()


# ================================================================
# SECTION 42 — TRANSACTION DEMONSTRATION
# ================================================================

def demonstrate_transaction(connection):

    try:

        connection.execute("BEGIN")

        connection.execute(

            """

            INSERT INTO students (

                first_name,

                last_name,

                email,

                age,

                course,

                grade,

                created_at

            )

            VALUES (?, ?, ?, ?, ?, ?, ?)

            """,

            (

                "Transaction",

                "Student",

                "transaction@example.com",

                20,

                "Python",

                80,

                datetime.now(timezone.utc).isoformat()

            )

        )

        connection.commit()

        print("Transaction committed.")

        return True

    except sqlite3.Error as error:

        connection.rollback()

        print("Transaction rolled back:", error)

        return False


# ================================================================
# SECTION 43 — ROLLBACK DEMONSTRATION
# ================================================================

def demonstrate_rollback(connection):

    try:

        connection.execute("BEGIN")

        connection.execute(

            """

            INSERT INTO students (

                first_name,

                last_name,

                email,

                age,

                course,

                grade,

                created_at

            )

            VALUES (?, ?, ?, ?, ?, ?, ?)

            """,

            (

                "Temporary",

                "Record",

                "temporary@example.com",

                21,

                "Python",

                75,

                datetime.now(timezone.utc).isoformat()

            )

        )

        connection.rollback()

        print("Transaction rolled back.")

        return True

    except sqlite3.Error as error:

        connection.rollback()

        logger.error(
            "Rollback demonstration failed: %s",
            error
        )

        return False


# ================================================================
# SECTION 44 — SAFE SQL EXECUTION
# ================================================================

def safe_search_by_email(connection, email):

    query = """

    SELECT *

    FROM students

    WHERE email = ?

    """

    return connection.execute(
        query,
        (email,)
    ).fetchone()


# ================================================================
# SECTION 45 — SQL INJECTION EXPLANATION
# ================================================================

def explain_sql_injection():

    print("""
SQL INJECTION

SQL injection is a security vulnerability.

It happens when untrusted input is inserted
into SQL statements in an unsafe way.

DANGEROUS APPROACH:

Building SQL statements by directly joining
user input into query strings.

SAFE APPROACH:

Use parameterized SQL queries.

Example:

cursor.execute(
    "SELECT * FROM students WHERE email = ?",
    (email,)
)

The database handles the parameter separately.

Never trust raw user input.
    """)


# ================================================================
# SECTION 46 — DATABASE VALIDATION
# ================================================================

def validate_student_data(
    first_name,
    last_name,
    email,
    age,
    course,
    grade
):

    errors = []

    if not isinstance(first_name, str) or not first_name.strip():

        errors.append("First name is required.")

    if not isinstance(last_name, str) or not last_name.strip():

        errors.append("Last name is required.")

    if "@" not in email:

        errors.append("Email format is invalid.")

    if not isinstance(age, int) or age < 0:

        errors.append("Age must be a non-negative integer.")

    if not course.strip():

        errors.append("Course is required.")

    if not isinstance(grade, (int, float)):

        errors.append("Grade must be numeric.")

    elif not 0 <= grade <= 100:

        errors.append("Grade must be between 0 and 100.")

    return errors


# ================================================================
# SECTION 47 — DATABASE STATISTICS
# ================================================================

def database_statistics(connection):

    return {

        "total_students": count_students(connection),

        "average_grade": calculate_average_grade(connection),

        "highest_grade": get_highest_grade(connection),

        "lowest_grade": get_lowest_grade(connection),

        "total_grades": calculate_total_grades(connection)

    }


# ================================================================
# SECTION 48 — EXPORT STUDENTS TO JSON
# ================================================================

def export_students_to_json(
    connection,
    filename="students_export.json"
):

    students = get_all_students(connection)

    data = [

        dict(student)

        for student in students

    ]

    try:

        with open(
            filename,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                data,
                file,
                indent=4,
                ensure_ascii=False
            )

        logger.info(
            "Students exported to %s",
            filename
        )

        return True

    except (OSError, TypeError) as error:

        logger.error(
            "Export failed: %s",
            error
        )

        return False


# ================================================================
# SECTION 49 — IMPORT STUDENTS FROM JSON
# ================================================================

def import_students_from_json(
    connection,
    filename
):

    try:

        with open(
            filename,
            "r",
            encoding="utf-8"
        ) as file:

            records = json.load(file)

    except (OSError, json.JSONDecodeError) as error:

        logger.error(
            "Import file error: %s",
            error
        )

        return 0

    imported = 0

    for record in records:

        errors = validate_student_data(

            record.get("first_name", ""),

            record.get("last_name", ""),

            record.get("email", ""),

            record.get("age", -1),

            record.get("course", ""),

            record.get("grade", 0)

        )

        if errors:

            logger.warning(
                "Invalid student record: %s",
                errors
            )

            continue

        student_id = insert_student(

            connection,

            record["first_name"],

            record["last_name"],

            record["email"],

            record["age"],

            record["course"],

            record.get("grade", 0)

        )

        if student_id:

            imported += 1

    return imported


# ================================================================
# SECTION 50 — DATABASE BACKUP
# ================================================================

def backup_database(
    database_name=DATABASE_NAME
):

    if not os.path.exists(database_name):

        logger.error("Database does not exist.")

        return False

    os.makedirs(
        BACKUP_DIRECTORY,
        exist_ok=True
    )

    timestamp = datetime.now().strftime(
        "%Y%m%d_%H%M%S"
    )

    backup_name = os.path.join(

        BACKUP_DIRECTORY,

        f"database_backup_{timestamp}.db"

    )

    try:

        source = sqlite3.connect(database_name)

        destination = sqlite3.connect(backup_name)

        with destination:

            source.backup(destination)

        destination.close()

        source.close()

        print("Backup created:", backup_name)

        return True

    except sqlite3.Error as error:

        logger.error(
            "Backup failed: %s",
            error
        )

        return False


# ================================================================
# SECTION 51 — DATABASE INTEGRITY CHECK
# ================================================================

def check_database_integrity(connection):

    result = connection.execute(
        "PRAGMA integrity_check"
    ).fetchone()

    print("Database integrity:", result[0])

    return result[0] == "ok"


# ================================================================
# SECTION 52 — DATABASE FOREIGN KEY CHECK
# ================================================================

def check_foreign_keys(connection):

    connection.execute(
        "PRAGMA foreign_keys = ON"
    )

    result = connection.execute(
        "PRAGMA foreign_key_check"
    ).fetchall()

    if result:

        print("Foreign key problems detected.")

        for error in result:

            print(tuple(error))

        return False

    print("Foreign key check passed.")

    return True


# ================================================================
# SECTION 53 — DELETE ALL TEST DATA
# ================================================================

def clear_students(connection):

    confirmation = input(
        "Type DELETE to remove all student records: "
    )

    if confirmation != "DELETE":

        print("Operation cancelled.")

        return False

    connection.execute(
        "DELETE FROM students"
    )

    connection.commit()

    print("Student records removed.")

    return True


# ================================================================
# SECTION 54 — DATABASE SEARCH REPORT
# ================================================================

def generate_student_report(connection):

    students = get_all_students(connection)

    report = {

        "generated_at": datetime.now(
            timezone.utc
        ).isoformat(),

        "total_students": len(students),

        "students": []

    }

    for student in students:

        report["students"].append({

            "id": student["id"],

            "name": (
                student["first_name"]
                + " "
                + student["last_name"]
            ),

            "course": student["course"],

            "grade": student["grade"],

            "classification": classify_grade(
                student["grade"]
            )

        })

    return report


# ================================================================
# SECTION 55 — OBJECT-ORIENTED DATABASE MANAGER
# ================================================================

class DatabaseManager:

    def __init__(self, database_name=DATABASE_NAME):

        self.database_name = database_name

        self.connection = None

    def connect(self):

        self.connection = connect_database(
            self.database_name
        )

        self.connection.execute(
            "PRAGMA foreign_keys = ON"
        )

        return self.connection

    def close(self):

        if self.connection:

            self.connection.close()

            self.connection = None

    def initialize(self):

        if self.connection is None:

            self.connect()

        initialize_database(
            self.connection
        )

    def get_connection(self):

        if self.connection is None:

            self.connect()

        return self.connection

    def backup(self):

        return backup_database(
            self.database_name
        )


# ================================================================
# SECTION 56 — STUDENT MANAGEMENT SYSTEM
# ================================================================

class StudentManagementSystem:

    def __init__(self, database_name=DATABASE_NAME):

        self.manager = DatabaseManager(
            database_name
        )

        self.connection = self.manager.connect()

        initialize_database(
            self.connection
        )

    def add_student(self):

        print("\nADD NEW STUDENT")

        first_name = input("First name: ").strip()

        last_name = input("Last name: ").strip()

        email = input("Email: ").strip()

        try:

            age = int(input("Age: "))

            grade = float(input("Grade: "))

        except ValueError:

            print("Age and grade must be numeric.")

            return

        course = input("Course: ").strip()

        errors = validate_student_data(

            first_name,

            last_name,

            email,

            age,

            course,

            grade

        )

        if errors:

            for error in errors:

                print(error)

            return

        student_id = insert_student(

            self.connection,

            first_name,

            last_name,

            email,

            age,

            course,

            grade

        )

        if student_id:

            print(
                "Student created with ID:",
                student_id
            )

        else:

            print("Could not create student.")

    def view_students(self):

        display_all_students(
            self.connection
        )

    def search_student(self):

        keyword = input(
            "Enter student name or email: "
        ).strip()

        results = search_students(
            self.connection,
            keyword
        )

        if not results:

            print("No matching students.")

            return

        for student in results:

            display_student(student)

    def update_grade(self):

        try:

            student_id = int(
                input("Student ID: ")
            )

            grade = float(
                input("New grade: ")
            )

            success = update_student_grade(

                self.connection,

                student_id,

                grade

            )

            if success:

                print("Grade updated.")

            else:

                print("Student not found.")

        except ValueError as error:

            print("Invalid input:", error)

    def delete_student(self):

        try:

            student_id = int(
                input("Student ID: ")
            )

        except ValueError:

            print("Invalid student ID.")

            return

        confirmation = input(
            "Type DELETE to confirm: "
        )

        if confirmation != "DELETE":

            print("Deletion cancelled.")

            return

        success = delete_student(
            self.connection,
            student_id
        )

        print(
            "Student deleted."
            if success
            else "Student not found."
        )

    def show_statistics(self):

        statistics = database_statistics(
            self.connection
        )

        print("\nDATABASE STATISTICS")

        for key, value in statistics.items():

            print(f"{key}: {value}")

    def export_data(self):

        filename = input(
            "Export filename [students_export.json]: "
        ).strip()

        if not filename:

            filename = "students_export.json"

        success = export_students_to_json(

            self.connection,

            filename

        )

        print(
            "Export successful."
            if success
            else "Export failed."
        )

    def create_backup(self):

        self.manager.backup()

    def close(self):

        self.manager.close()


# ================================================================
# SECTION 57 — APPLICATION MENU
# ================================================================

def display_menu():

    print("\n" + "=" * 60)

    print("STUDENT DATABASE MANAGEMENT SYSTEM")

    print("=" * 60)

    print("1. Add student")

    print("2. View all students")

    print("3. Search student")

    print("4. Update student grade")

    print("5. Delete student")

    print("6. Database statistics")

    print("7. Export students to JSON")

    print("8. Create database backup")

    print("9. Check database integrity")

    print("10. Generate student report")

    print("0. Exit")

    print("=" * 60)


# ================================================================
# SECTION 58 — APPLICATION CONTROLLER
# ================================================================

def run_student_management_system():

    application = StudentManagementSystem()

    try:

        while True:

            display_menu()

            choice = input(
                "Choose an option: "
            ).strip()

            if choice == "1":

                application.add_student()

            elif choice == "2":

                application.view_students()

            elif choice == "3":

                application.search_student()

            elif choice == "4":

                application.update_grade()

            elif choice == "5":

                application.delete_student()

            elif choice == "6":

                application.show_statistics()

            elif choice == "7":

                application.export_data()

            elif choice == "8":

                application.create_backup()

            elif choice == "9":

                check_database_integrity(
                    application.connection
                )

            elif choice == "10":

                report = generate_student_report(
                    application.connection
                )

                print(
                    json.dumps(
                        report,
                        indent=4
                    )
                )

            elif choice == "0":

                print("Closing application.")

                break

            else:

                print("Invalid option.")

    finally:

        application.close()


# ================================================================
# SECTION 59 — LOCAL TESTING
# ================================================================

def run_database_tests():

    print("\nRUNNING DAY 16 TESTS")

    test_database = "day16_test.db"

    if os.path.exists(test_database):

        os.remove(test_database)

    connection = connect_database(test_database)

    try:

        initialize_database(connection)

        # Test 1: Insert student

        student_id = insert_student(

            connection,

            "Test",

            "Student",

            "test@example.com",

            21,

            "Python",

            85

        )

        assert student_id is not None

        print("Test 1 passed: Student insertion.")

        # Test 2: Retrieve student

        student = get_student_by_id(
            connection,
            student_id
        )

        assert student is not None

        assert student["first_name"] == "Test"

        print("Test 2 passed: Student retrieval.")

        # Test 3: Count students

        assert count_students(connection) == 1

        print("Test 3 passed: Student count.")

        # Test 4: Update grade

        success = update_student_grade(

            connection,

            student_id,

            95

        )

        assert success

        student = get_student_by_id(
            connection,
            student_id
        )

        assert student["grade"] == 95

        print("Test 4 passed: Grade update.")

        # Test 5: Search

        results = search_students(
            connection,
            "Test"
        )

        assert len(results) == 1

        print("Test 5 passed: Student search.")

        # Test 6: Validation

        errors = validate_student_data(

            "Ahmed",

            "Ali",

            "ahmed@example.com",

            20,

            "Python",

            90

        )

        assert errors == []

        print("Test 6 passed: Data validation.")

        # Test 7: Delete

        success = delete_student(
            connection,
            student_id
        )

        assert success

        assert count_students(connection) == 0

        print("Test 7 passed: Student deletion.")

        print("\nALL DATABASE TESTS PASSED.")

    finally:

        connection.close()

        if os.path.exists(test_database):

            os.remove(test_database)


# ================================================================
# SECTION 60 — MAIN PROGRAM
# ================================================================

def main():

    display_introduction()

    print("\nSELECT APPLICATION MODE")

    print("1. Student Management System")

    print("2. Run Database Tests")

    print("3. Display Database Information")

    print("4. Explain Database Concepts")

    choice = input(
        "\nChoose: "
    ).strip()

    if choice == "1":

        run_student_management_system()

    elif choice == "2":

        run_database_tests()

    elif choice == "3":

        display_database_information()

    elif choice == "4":

        explain_database()

        explain_database_types()

        explain_sqlite()

        explain_sql_injection()

    else:

        print("Invalid selection.")


# ================================================================
# SECTION 61 — PROGRAM ENTRY POINT
# ================================================================

if __name__ == "__main__":

    main()


# ================================================================
# END OF DAY 16
# ================================================================
