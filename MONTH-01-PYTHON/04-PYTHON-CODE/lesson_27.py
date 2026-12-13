"""
============================================================
DAY 27 — DATABASES AND SQL WITH PYTHON
14-MONTH AI SYSTEMS ENGINEERING PROGRAMME

Topics:
1. The Python DB-API
2. Creating Schema
3. Inserting Data
4. Querying Data
5. Row Factories
6. Filtering, Sorting and Limiting
7. Updating and Deleting
8. Transactions and Rollbacks
9. Joins
10. Aggregates and GROUP BY
11. Indexes and Query Plans
12. Schema Migrations
13. SQL Injection
14. The Repository Pattern
15. Testing with In-Memory Databases

Author: Abdulsamad Mohamed Hussein
============================================================
"""

import sqlite3
import unittest
from contextlib import closing


SCHEMA = """
CREATE TABLE courses (
    id    INTEGER PRIMARY KEY,
    title TEXT NOT NULL UNIQUE
);

CREATE TABLE students (
    id        INTEGER PRIMARY KEY AUTOINCREMENT,
    name      TEXT NOT NULL,
    course_id INTEGER NOT NULL,
    grade     REAL NOT NULL CHECK (grade >= 0 AND grade <= 100),
    FOREIGN KEY (course_id) REFERENCES courses(id)
);
"""


def connect(database: str = ":memory:") -> sqlite3.Connection:
    connection = sqlite3.connect(database)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


# ==========================================================
# SECTION 1: THE PYTHON DB-API
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 1: THE PYTHON DB-API")
print("=" * 65)

print("""
connection = connect(...)
cursor     = connection.cursor()
cursor.execute(sql, parameters)
rows       = cursor.fetchall()
connection.commit()
connection.close()

The same shape works for SQLite, PostgreSQL and MySQL.
""")


# ==========================================================
# SECTION 2: CREATING THE SCHEMA
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 2: CREATING THE SCHEMA")
print("=" * 65)

connection = connect()
connection.executescript(SCHEMA)

tables = connection.execute(
    "SELECT name FROM sqlite_master WHERE type = 'table' ORDER BY name"
).fetchall()

print("Tables created:", [row["name"] for row in tables])


# ==========================================================
# SECTION 3: INSERTING DATA
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 3: INSERTING DATA")
print("=" * 65)

with connection:
    connection.executemany(
        "INSERT INTO courses (id, title) VALUES (?, ?)",
        [(1, "Artificial Intelligence"), (2, "Data Engineering"), (3, "Python")],
    )

    connection.execute(
        "INSERT INTO students (name, course_id, grade) VALUES (?, ?, ?)",
        ("Ahmed", 1, 88.5),
    )

    connection.executemany(
        "INSERT INTO students (name, course_id, grade) VALUES (?, ?, ?)",
        [
            ("Fatima", 2, 91.0),
            ("Samad", 3, 79.5),
            ("Hassan", 1, 84.0),
            ("Amina", 2, 95.5),
        ],
    )

total = connection.execute("SELECT COUNT(*) AS total FROM students").fetchone()["total"]
print("Students inserted:", total)


# ==========================================================
# SECTION 4: QUERYING DATA
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 4: QUERYING DATA")
print("=" * 65)

first = connection.execute(
    "SELECT id, name, grade FROM students WHERE id = ?",
    (1,),
).fetchone()

print("fetchone:", dict(first))

all_rows = connection.execute(
    "SELECT name, grade FROM students ORDER BY id"
).fetchall()

print("fetchall:")
for row in all_rows:
    print(f"  {row['name']:<8} {row['grade']}")


# ==========================================================
# SECTION 5: FILTERING, SORTING AND LIMITING
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 5: FILTERING, SORTING AND LIMITING")
print("=" * 65)

top_students = connection.execute(
    """
    SELECT name, grade
    FROM students
    WHERE grade >= ?
    ORDER BY grade DESC
    LIMIT 3
    """,
    (80,),
).fetchall()

print("Top 3 students with grade >= 80:")
for row in top_students:
    print(f"  {row['name']:<8} {row['grade']}")


# ==========================================================
# SECTION 6: UPDATING AND DELETING
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 6: UPDATING AND DELETING")
print("=" * 65)

with connection:
    cursor = connection.execute(
        "UPDATE students SET grade = ? WHERE name = ?",
        (99.0, "Samad"),
    )
    print("Rows updated:", cursor.rowcount)

with connection:
    cursor = connection.execute(
        "DELETE FROM students WHERE name = ?",
        ("Hassan",),
    )
    print("Rows deleted:", cursor.rowcount)

remaining = connection.execute(
    "SELECT COUNT(*) AS total FROM students"
).fetchone()["total"]
print("Students remaining:", remaining)


# ==========================================================
# SECTION 7: TRANSACTIONS AND ROLLBACKS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 7: TRANSACTIONS AND ROLLBACKS")
print("=" * 65)

before = connection.execute("SELECT COUNT(*) AS total FROM courses").fetchone()["total"]

try:
    with connection:
        # Duplicate primary key: the whole transaction must roll back.
        connection.execute(
            "INSERT INTO courses (id, title) VALUES (?, ?)",
            (1, "Duplicate Course"),
        )
except sqlite3.IntegrityError as error:
    print("Integrity error:", error)

after = connection.execute("SELECT COUNT(*) AS total FROM courses").fetchone()["total"]

print("Courses before:", before, "| after:", after)
print("Rollback preserved the data:", before == after)


# ==========================================================
# SECTION 8: JOINS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 8: JOINS")
print("=" * 65)

joined = connection.execute(
    """
    SELECT s.name AS student, c.title AS course, s.grade
    FROM students AS s
    JOIN courses AS c ON c.id = s.course_id
    ORDER BY s.name
    """
).fetchall()

print("Students with their courses:")
for row in joined:
    print(f"  {row['student']:<8} {row['course']:<24} {row['grade']}")


# ==========================================================
# SECTION 9: AGGREGATES AND GROUP BY
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 9: AGGREGATES AND GROUP BY")
print("=" * 65)

grouped = connection.execute(
    """
    SELECT c.title AS course,
           COUNT(s.id) AS total,
           ROUND(AVG(s.grade), 2) AS average
    FROM courses AS c
    LEFT JOIN students AS s ON s.course_id = c.id
    GROUP BY c.id
    ORDER BY average DESC
    """
).fetchall()

print("Students per course:")
for row in grouped:
    print(f"  {row['course']:<24} total={row['total']} average={row['average']}")


# ==========================================================
# SECTION 10: INDEXES AND QUERY PLANS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 10: INDEXES AND QUERY PLANS")
print("=" * 65)

connection.execute("CREATE INDEX idx_students_course ON students(course_id)")

plan = connection.execute(
    "EXPLAIN QUERY PLAN "
    "SELECT * FROM students WHERE course_id = 1"
).fetchall()

print("Query plan:")
for row in plan:
    print("  ", row["detail"])

forced = connection.execute(
    "EXPLAIN QUERY PLAN "
    "SELECT * FROM students INDEXED BY idx_students_course WHERE course_id = 1"
).fetchall()

print("Forced index plan:")
for row in forced:
    print("  ", row["detail"])


# ==========================================================
# SECTION 11: SCHEMA MIGRATIONS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 11: SCHEMA MIGRATIONS")
print("=" * 65)

with connection:
    connection.execute("ALTER TABLE students ADD COLUMN email TEXT")
    connection.execute(
        "UPDATE students SET email = ? WHERE name = ?",
        ("ahmed@example.com", "Ahmed"),
    )

migrated = connection.execute(
    "SELECT name, email FROM students WHERE email IS NOT NULL"
).fetchall()

print("Migrated column values:", [dict(row) for row in migrated])


# ==========================================================
# SECTION 12: SQL INJECTION
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 12: SQL INJECTION")
print("=" * 65)

malicious = "' OR 1=1 --"

unsafe_query = f"SELECT name FROM students WHERE name = '{malicious}'"
unsafe_rows = connection.execute(unsafe_query).fetchall()

print("Unsafe query returned:", len(unsafe_rows), "rows (all rows leaked)")

safe_rows = connection.execute(
    "SELECT name FROM students WHERE name = ?",
    (malicious,),
).fetchall()

print("Parameterised query returned:", len(safe_rows), "rows (attack blocked)")


# ==========================================================
# SECTION 13: THE REPOSITORY PATTERN
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 13: THE REPOSITORY PATTERN")
print("=" * 65)


class StudentRepository:
    def __init__(self, database: str = ":memory:") -> None:
        self.connection = connect(database)
        self.connection.executescript(SCHEMA)

    def close(self) -> None:
        self.connection.close()

    def add_course(self, course_id: int, title: str) -> None:
        with self.connection:
            self.connection.execute(
                "INSERT INTO courses (id, title) VALUES (?, ?)",
                (course_id, title),
            )

    def add(self, name: str, course_id: int, grade: float) -> int:
        if not name.strip():
            raise ValueError("Name must not be empty")

        with self.connection:
            cursor = self.connection.execute(
                "INSERT INTO students (name, course_id, grade) VALUES (?, ?, ?)",
                (name, course_id, grade),
            )

        return int(cursor.lastrowid)

    def get(self, student_id: int):
        return self.connection.execute(
            "SELECT * FROM students WHERE id = ?",
            (student_id,),
        ).fetchone()

    def list_all(self) -> list:
        return self.connection.execute(
            "SELECT * FROM students ORDER BY name"
        ).fetchall()

    def update_grade(self, student_id: int, grade: float) -> int:
        with self.connection:
            cursor = self.connection.execute(
                "UPDATE students SET grade = ? WHERE id = ?",
                (grade, student_id),
            )

        return cursor.rowcount

    def delete(self, student_id: int) -> int:
        with self.connection:
            cursor = self.connection.execute(
                "DELETE FROM students WHERE id = ?",
                (student_id,),
            )

        return cursor.rowcount

    def with_courses(self) -> list:
        return self.connection.execute(
            """
            SELECT s.name, c.title AS course, s.grade
            FROM students AS s
            JOIN courses AS c ON c.id = s.course_id
            ORDER BY s.name
            """
        ).fetchall()

    def counts_by_course(self) -> list:
        return self.connection.execute(
            """
            SELECT c.title AS course, COUNT(s.id) AS total
            FROM courses AS c
            LEFT JOIN students AS s ON s.course_id = c.id
            GROUP BY c.id
            ORDER BY total DESC
            """
        ).fetchall()


repository = StudentRepository()
repository.add_course(1, "Artificial Intelligence")
repository.add_course(2, "Data Engineering")

ahmed_id = repository.add("Ahmed", 1, 88.5)
repository.add("Fatima", 2, 91.0)

print("Repository get:", dict(repository.get(ahmed_id)))
print("Updated rows:", repository.update_grade(ahmed_id, 94.0))
print("Students:", [(row["name"], row["grade"]) for row in repository.list_all()])
print("Join:", [dict(row) for row in repository.with_courses()])
print("Counts:", [dict(row) for row in repository.counts_by_course()])
print("Deleted rows:", repository.delete(ahmed_id))


# ==========================================================
# SECTION 14: UNIT TESTS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 14: UNIT TESTS")
print("=" * 65)


class TestStudentRepository(unittest.TestCase):
    def setUp(self) -> None:
        self.repository = StudentRepository()
        self.repository.add_course(1, "Artificial Intelligence")
        self.repository.add_course(2, "Data Engineering")

    def tearDown(self) -> None:
        self.repository.close()

    def test_add_and_get(self) -> None:
        student_id = self.repository.add("Ahmed", 1, 88.5)
        student = self.repository.get(student_id)

        self.assertEqual(student["name"], "Ahmed")
        self.assertEqual(student["course_id"], 1)

    def test_list_all_is_sorted(self) -> None:
        self.repository.add("Samad", 1, 70.0)
        self.repository.add("Amina", 2, 95.0)

        names = [row["name"] for row in self.repository.list_all()]

        self.assertEqual(names, ["Amina", "Samad"])

    def test_update_grade(self) -> None:
        student_id = self.repository.add("Fatima", 2, 80.0)

        updated = self.repository.update_grade(student_id, 97.5)

        self.assertEqual(updated, 1)
        self.assertEqual(self.repository.get(student_id)["grade"], 97.5)

    def test_delete(self) -> None:
        student_id = self.repository.add("Hassan", 1, 75.0)

        deleted = self.repository.delete(student_id)

        self.assertEqual(deleted, 1)
        self.assertIsNone(self.repository.get(student_id))

    def test_empty_name_rejected(self) -> None:
        with self.assertRaises(ValueError):
            self.repository.add("   ", 1, 80.0)

    def test_invalid_course_rejected(self) -> None:
        with self.assertRaises(sqlite3.IntegrityError):
            self.repository.add("Invalid", 99, 80.0)

    def test_grade_out_of_range_rejected(self) -> None:
        with self.assertRaises(sqlite3.IntegrityError):
            self.repository.add("Invalid", 1, 150.0)

    def test_join_returns_course_title(self) -> None:
        self.repository.add("Ahmed", 1, 88.5)

        rows = self.repository.with_courses()

        self.assertEqual(rows[0]["course"], "Artificial Intelligence")

    def test_counts_by_course(self) -> None:
        self.repository.add("Ahmed", 1, 88.5)
        self.repository.add("Samad", 1, 79.0)
        self.repository.add("Fatima", 2, 91.0)

        counts = {row["course"]: row["total"] for row in self.repository.counts_by_course()}

        self.assertEqual(counts["Artificial Intelligence"], 2)
        self.assertEqual(counts["Data Engineering"], 1)

    def test_parameterised_query_blocks_injection(self) -> None:
        self.repository.add("Ahmed", 1, 88.5)

        attack = "' OR 1=1 --"

        safe_rows = self.repository.connection.execute(
            "SELECT * FROM students WHERE name = ?",
            (attack,),
        ).fetchall()

        self.assertEqual(len(safe_rows), 0)


result = unittest.TextTestRunner(verbosity=1).run(
    unittest.defaultTestLoader.loadTestsFromTestCase(TestStudentRepository)
)

print(f"TestStudentRepository: {result.testsRun} tests, "
      f"failures={len(result.failures)}, errors={len(result.errors)}")


# ==========================================================
# SECTION 15: KNOWLEDGE CHECK
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 15: KNOWLEDGE CHECK")
print("=" * 65)


questions = [
    (
        "What is a primary key?",
        "A column that uniquely identifies each row."
    ),
    (
        "What is a foreign key?",
        "A column that references a primary key in another table."
    ),
    (
        "What does NOT NULL enforce?",
        "The column must contain a value."
    ),
    (
        "What is the difference between WHERE and HAVING?",
        "WHERE filters rows; HAVING filters groups."
    ),
    (
        "Why does ORDER BY matter with LIMIT?",
        "Without ordering, which rows are limited is undefined."
    ),
    (
        "What does a transaction guarantee?",
        "Atomicity: all operations succeed or none are applied."
    ),
    (
        "What happens without COMMIT?",
        "Changes are not durable and may be rolled back."
    ),
    (
        "Why are parameterised queries essential?",
        "They prevent SQL injection by separating code from data."
    ),
    (
        "What does an index cost?",
        "Slower writes and extra storage."
    ),
    (
        "Why use a repository?",
        "To isolate storage logic from business logic."
    ),
    (
        "Why test with in-memory databases?",
        "They are fast, isolated and require no cleanup."
    ),
    (
        "When move to PostgreSQL?",
        "With concurrent writers, network access or production scale."
    ),
]

for number, (question, answer) in enumerate(questions, 1):
    print(f"\n{number}. {question}")
    print("Answer:", answer)


# ==========================================================
# SECTION 16: FINAL SUMMARY
# ==========================================================

print("\n" + "=" * 65)

print("DAY 27 — DATABASES AND SQL COMPLETED")

print("=" * 65)

print("""
Today we studied:

1. The Relational Model
2. Tables, Rows and Columns
3. Primary and Foreign Keys
4. DDL, DML and DQL
5. Creating Tables with Constraints
6. Inserting with executemany
7. Querying with fetchone and fetchall
8. Row Factories
9. WHERE, ORDER BY and LIMIT
10. UPDATE and DELETE
11. Transactions and Rollbacks
12. Joins
13. Aggregates and GROUP BY
14. Indexes and Query Plans
15. Schema Migrations
16. SQL Injection Prevention
17. The Repository Pattern
18. Testing with In-Memory Databases

NEXT:
DAY 28 — PYTHON AUTOMATION AND SCRIPTING.
""")

print("=" * 65)

with closing(connection):
    connection.close()

repository.close()
print("Database connections closed.")
