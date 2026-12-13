<div align="center">

<img src="https://img.shields.io/badge/AI_SYSTEMS_ENGINEERING-DAY_27-2563EB?style=for-the-badge&logo=python&logoColor=white" />

# 🗄️ DAY 27 — DATABASES AND SQL WITH PYTHON

### SQL · SQLITE · TRANSACTIONS · JOINS · INDEXES · REPOSITORIES

<img src="https://img.shields.io/badge/PYTHON-SQLITE-3776AB?style=for-the-badge&logo=sqlite&logoColor=white" />
<img src="https://img.shields.io/badge/SOFTWARE_ENGINEERING-DATA-8B5CF6?style=for-the-badge" />
<img src="https://img.shields.io/badge/MONTH_01-DAY_27-16A34A?style=for-the-badge" />

<br>

**STORE · QUERY · RELATE · PROTECT · PERSIST**

*Moving from files that hold text
to databases that hold truth.*

</div>

---

# 📚 TABLE OF CONTENTS

1. Learning Objectives
2. Why Databases Matter
3. The Relational Model
4. Tables, Rows and Columns
5. Keys and Relationships
6. SQL Categories
7. Creating Tables
8. Data Types
9. Inserting Data
10. Querying Data
11. Filtering with `WHERE`
12. Sorting and Limiting
13. Updating Data
14. Deleting Data
15. Transactions and ACID
16. Commits and Rollbacks
17. The Python DB-API
18. `sqlite3` Basics
19. Parameterised Queries
20. SQL Injection
21. Row Factories
22. Aggregates and `GROUP BY`
23. Joins
24. Indexes
25. Constraints and Integrity
26. Foreign Keys
27. Schema Migrations
28. The Repository Pattern
29. Connection Management
30. ORMs
31. PostgreSQL and `psycopg`
32. Testing Databases
33. In-Memory Databases
34. Performance
35. Backups and Durability
36. Security
37. Practical Project — Student Database
38. Exercises
39. Assessment
40. Revision Notes
41. Connection to AI Engineering
42. Completion Checklist

---

# 01. 🎯 LEARNING OBJECTIVES

Welcome to Day 27.

On Day 22 we stored data in JSON and CSV.

Those formats work until data grows:

- Relationships.
- Concurrent writes.
- Queries.
- Integrity.

Today we use a real database.

## Learning Outcomes

By the end of this lesson, we should be able to:

- Explain the relational model.
- Write `CREATE`, `INSERT`, `SELECT`, `UPDATE`, `DELETE`.
- Filter, sort and limit results.
- Use primary and foreign keys.
- Write joins.
- Aggregate with `GROUP BY`.
- Use transactions safely.
- Connect Python to SQLite.
- Use parameterised queries.
- Prevent SQL injection.
- Create indexes.
- Migrate schemas.
- Build a database repository.
- Test database code.
- Know when to use PostgreSQL.

## Engineering Objectives

The objective is not to memorise SQL syntax.

The objective is to keep data:

- Correct.
- Consistent.
- Queryable.
- Safe from injection.
- Recoverable after failure.

Databases enforce truth.

---

# 02. 🧠 WHY DATABASES MATTER

## Files Break Down

| Problem | JSON/CSV |
|---|---|
| Relationships | Manual and fragile |
| Partial writes | Corrupt files |
| Concurrent access | Lost updates |
| Querying | Load everything |
| Integrity | No enforcement |
| Scale | Memory bound |

## Databases Solve This

- Structured storage.
- Atomic transactions.
- Indexed queries.
- Constraint enforcement.
- Concurrent access control.

Use files for documents. Use databases for data.

---

# 03. 🧱 THE RELATIONAL MODEL

Data is stored in **relations** (tables).

```text
students
+----+--------+------------+
| id | name   | course_id  |
+----+--------+------------+
| 1  | Ahmed  | 1          |
| 2  | Fatima | 2          |
+----+--------+------------+
```

## Core Ideas

- A table has columns with types.
- Each row is a record.
- Keys connect tables.
- SQL describes what we want, not how to get it.

Relational databases are declarative.

---

# 04. 📋 TABLES, ROWS AND COLUMNS

| Term | Meaning |
|---|---|
| Table | A collection of similar records |
| Row | One record |
| Column | One attribute |
| Schema | The table structure |
| Constraint | A rule the data must satisfy |

## Naming

- Use lowercase `snake_case`.
- Use plural table names.
- Name keys clearly: `student_id`.

Consistent naming prevents confusion.

---

# 05. 🔑 KEYS AND RELATIONSHIPS

## Primary Key

Uniquely identifies a row.

```sql
id INTEGER PRIMARY KEY
```

## Foreign Key

References another table's primary key.

```sql
course_id INTEGER REFERENCES courses(id)
```

## Relationship Types

| Type | Example |
|---|---|
| One-to-many | One course, many students |
| One-to-one | One student, one profile |
| Many-to-many | Students and courses (join table) |

Keys are how tables stay connected.

---

# 06. 🗂️ SQL CATEGORIES

| Category | Purpose | Commands |
|---|---|---|
| DDL | Define structure | `CREATE`, `ALTER`, `DROP` |
| DML | Change data | `INSERT`, `UPDATE`, `DELETE` |
| DQL | Query data | `SELECT` |
| DCL | Permissions | `GRANT`, `REVOKE` |
| TCL | Transactions | `COMMIT`, `ROLLBACK` |

We focus on DDL, DML, DQL and transactions.

---

# 07. 🏗️ CREATING TABLES

```sql
CREATE TABLE students (
    id        INTEGER PRIMARY KEY AUTOINCREMENT,
    name      TEXT    NOT NULL,
    course_id INTEGER,
    grade     REAL    CHECK (grade >= 0 AND grade <= 100),
    FOREIGN KEY (course_id) REFERENCES courses(id)
);
```

## Notes

- `NOT NULL` enforces presence.
- `CHECK` enforces ranges.
- `AUTOINCREMENT` generates IDs.
- `IF NOT EXISTS` makes creation idempotent.

Schema is code. Version it.

---

# 08. 🔢 DATA TYPES

SQLite is flexible with types; other engines are stricter.

| SQL Type | Holds |
|---|---|
| `INTEGER` | Whole numbers |
| `REAL` | Floating point |
| `TEXT` | Strings |
| `BLOB` | Binary data |
| `NUMERIC` | Exact decimals |

## PostgreSQL Types

`SERIAL`, `VARCHAR`, `TIMESTAMP`, `BOOLEAN`, `JSONB`.

## Rule

Choose the narrowest type that fits the data.

---

# 09. ➕ INSERTING DATA

```sql
INSERT INTO students (name, course_id, grade)
VALUES (?, ?, ?);
```

## Python

```python
cursor.execute(
    "INSERT INTO students (name, course_id, grade) VALUES (?, ?, ?)",
    ("Ahmed", 1, 88.5),
)
```

## Multiple Rows

```python
cursor.executemany(
    "INSERT INTO students (name, course_id, grade) VALUES (?, ?, ?)",
    [("Fatima", 2, 91.0), ("Samad", 1, 79.5)],
)
```

`executemany` is faster than looping.

---

# 10. 🔍 QUERYING DATA

```sql
SELECT id, name, grade FROM students;
```

## Python

```python
rows = conn.execute(
    "SELECT id, name, grade FROM students"
).fetchall()
```

## Retrieval Methods

| Method | Returns |
|---|---|
| `fetchone()` | One row or `None` |
| `fetchall()` | List of rows |
| `fetchmany(n)` | Up to `n` rows |

Fetch only what you need.

---

# 11. 🎯 FILTERING WITH `WHERE`

```sql
SELECT name, grade
FROM students
WHERE grade >= 80 AND course_id = 1
ORDER BY grade DESC;
```

## Operators

| Operator | Meaning |
|---|---|
| `=` | Equal |
| `<>` | Not equal |
| `>` `<` `>=` `<=` | Comparison |
| `LIKE` | Pattern match |
| `IN` | In a list |
| `BETWEEN` | Range |
| `IS NULL` | Null check |

## Null Warning

`= NULL` never matches. Use `IS NULL`.

---

# 12. ↕️ SORTING AND LIMITING

```sql
SELECT name, grade
FROM students
ORDER BY grade DESC
LIMIT 5 OFFSET 0;
```

## Notes

- `ORDER BY` is required for predictable results.
- `LIMIT` bounds the result size.
- `OFFSET` implements pagination.

Without `ORDER BY`, row order is undefined.

---

# 13. ✏️ UPDATING DATA

```sql
UPDATE students
SET grade = ?
WHERE id = ?;
```

```python
cursor.execute(
    "UPDATE students SET grade = ? WHERE id = ?",
    (95.0, 1),
)
```

## Always Use `WHERE`

An `UPDATE` without `WHERE` changes every row.

Check `cursor.rowcount` after updating.

---

# 14. 🗑️ DELETING DATA

```sql
DELETE FROM students WHERE id = ?;
```

```python
cursor.execute("DELETE FROM students WHERE id = ?", (1,))
```

## Guidance

- Prefer soft deletes for user data.
- Add `deleted_at` instead of removing rows.
- Back up before bulk deletes.
- Always count affected rows.

Deletion is permanent.

---

# 15. 🔄 TRANSACTIONS AND ACID

A transaction groups operations into one unit.

## ACID

| Property | Meaning |
|---|---|
| Atomicity | All or nothing |
| Consistency | Rules always hold |
| Isolation | Concurrent work does not interfere |
| Durability | Committed data survives |

## Example

```text
BEGIN
  debit account A
  credit account B
COMMIT
```

If any step fails, nothing is applied.

---

# 16. ↩️ COMMITS AND ROLLBACKS

```python
conn = sqlite3.connect("app.db")

try:
    with conn:
        conn.execute("INSERT INTO students (name) VALUES (?)", ("Ahmed",))
except sqlite3.IntegrityError:
    print("Transaction rolled back")
```

## Behaviour

- `with conn:` commits on success.
- It rolls back on exception.
- Uncommitted changes are invisible to others.

Never leave transactions open.

---

# 17. 🐍 THE PYTHON DB-API

Python defines a standard database interface (PEP 249).

## Common Pattern

```python
connection = connect(...)
cursor = connection.cursor()
cursor.execute(sql, parameters)
rows = cursor.fetchall()
connection.commit()
connection.close()
```

## Benefits

- Same shape for SQLite, PostgreSQL, MySQL.
- Swapping engines changes the driver, not the logic.

Learn the pattern once.

---

# 18. 🪶 `SQLITE3` BASICS

SQLite ships with Python.

```python
import sqlite3

conn = sqlite3.connect("app.db")
conn.row_factory = sqlite3.Row
conn.execute("PRAGMA foreign_keys = ON")
```

## File vs Memory

```python
sqlite3.connect("app.db")     # file
sqlite3.connect(":memory:")   # temporary
```

## Good For

- Desktop apps.
- Prototypes.
- Tests.
- Small services.

SQLite is a real database, not a toy.

---

# 19. 🛡️ PARAMETERISED QUERIES

```python
cursor.execute(
    "SELECT * FROM students WHERE name = ?",
    (user_input,),
)
```

## Named Parameters

```python
cursor.execute(
    "SELECT * FROM students WHERE name = :name",
    {"name": user_input},
)
```

## Rule

Parameters are data.
Never build SQL with string concatenation.

This is the single most important database rule.

---

# 20. 💉 SQL INJECTION

## Vulnerable

```python
query = f"SELECT * FROM students WHERE name = '{user_input}'"
```

## Attack

```text
user_input = "' OR 1=1 --"
```

Result:

```sql
SELECT * FROM students WHERE name = '' OR 1=1 --'
```

Every row is returned.

## Worse Cases

- Dropping tables.
- Reading other users' data.
- Bypassing authentication.

Parameterised queries prevent this completely.

---

# 21. 🏷️ ROW FACTORIES

By default rows are tuples.

```python
conn.row_factory = sqlite3.Row
```

## Then

```python
row = conn.execute("SELECT id, name FROM students").fetchone()

print(row["name"])
print(dict(row))
```

## Benefits

- Access by column name.
- Convertible to dictionaries.
- Less positional confusion.

Use `sqlite3.Row` for readable code.

---

# 22. 📊 AGGREGATES AND `GROUP BY`

```sql
SELECT course_id, COUNT(*) AS total, AVG(grade) AS average
FROM students
GROUP BY course_id
HAVING COUNT(*) > 1
ORDER BY average DESC;
```

| Function | Meaning |
|---|---|
| `COUNT` | Number of rows |
| `SUM` | Total |
| `AVG` | Mean |
| `MIN` / `MAX` | Extremes |

## Rule

`WHERE` filters rows before grouping.
`HAVING` filters groups after grouping.

---

# 23. 🔗 JOINS

```sql
SELECT s.name, c.title
FROM students AS s
JOIN courses AS c ON c.id = s.course_id
ORDER BY s.name;
```

## Join Types

| Type | Returns |
|---|---|
| `INNER JOIN` | Matching rows only |
| `LEFT JOIN` | All left rows, matches if any |
| `RIGHT JOIN` | All right rows |
| `FULL JOIN` | All rows from both |

## Note

Always join on indexed keys.

---

# 24. ⚡ INDEXES

An index speeds up lookups.

```sql
CREATE INDEX idx_students_course ON students(course_id);
```

## Trade-Off

| Benefit | Cost |
|---|---|
| Faster reads | Slower writes |
| Faster joins | Extra storage |

## Guidance

- Index foreign keys.
- Index frequent `WHERE` columns.
- Avoid indexing everything.
- Inspect query plans.

```sql
EXPLAIN QUERY PLAN SELECT * FROM students WHERE course_id = 1;
```

---

# 25. 🧱 CONSTRAINTS AND INTEGRITY

| Constraint | Enforces |
|---|---|
| `NOT NULL` | Value required |
| `UNIQUE` | No duplicates |
| `PRIMARY KEY` | Unique identity |
| `CHECK` | Value range |
| `FOREIGN KEY` | Valid reference |
| `DEFAULT` | Fallback value |

## Why

Constraints keep invalid data out,
even if application code has a bug.

The database is the last line of defence.

---

# 26. 🔗 FOREIGN KEYS

```sql
PRAGMA foreign_keys = ON;

CREATE TABLE students (
    id        INTEGER PRIMARY KEY,
    course_id INTEGER NOT NULL,
    FOREIGN KEY (course_id) REFERENCES courses(id)
);
```

## Behaviour

- Inserting an invalid `course_id` fails.
- Deleting a referenced course fails or cascades.
- Orphans are prevented.

```sql
ON DELETE CASCADE
ON DELETE SET NULL
```

Referential integrity is not optional.

---

# 27. 🚚 SCHEMA MIGRATIONS

Schemas change over time.

```sql
ALTER TABLE students ADD COLUMN email TEXT;
```

## Migration Principles

- Every change is versioned.
- Migrations run in order.
- Never edit applied migrations.
- Back up before migrating.
- Test on a copy first.

## Tools

Alembic (SQLAlchemy), Django migrations, Flyway.

Treat schema changes like code releases.

---

# 28. 🏛️ THE REPOSITORY PATTERN

Hide SQL behind an interface.

```python
class StudentRepository:
    def __init__(self, connection):
        self.connection = connection

    def add(self, name, course_id, grade):
        with self.connection:
            self.connection.execute(
                "INSERT INTO students (name, course_id, grade) VALUES (?, ?, ?)",
                (name, course_id, grade),
            )

    def list_all(self):
        return self.connection.execute(
            "SELECT * FROM students ORDER BY name"
        ).fetchall()
```

## Benefits

- SQL in one place.
- Services stay database-agnostic.
- Easy to test.
- Easy to replace storage.

Repositories separate storage from logic.

---

# 29. 🔌 CONNECTION MANAGEMENT

## Rules

- One connection per unit of work.
- Close connections when done.
- Do not share connections across threads casually.
- Use pools in servers.
- Configure timeouts.

```python
with sqlite3.connect("app.db") as conn:
    ...
```

## In Servers

Use a connection pool or a framework's session management.

Connection leaks cause outages.

---

# 30. 🧰 ORMS

ORM means Object-Relational Mapper.

```python
student = Student(name="Ahmed", grade=88)
session.add(student)
session.commit()
```

## Popular ORMs

| ORM | Common Use |
|---|---|
| SQLAlchemy | General Python |
| Django ORM | Django apps |
| Peewee | Small projects |

## Trade-Off

| ORM | Raw SQL |
|---|---|
| Faster development | Full control |
| Less boilerplate | Explicit performance |
| Hidden queries | Transparent queries |

Learn SQL first. Then use an ORM well.

---

# 31. 🐘 POSTGRESQL AND `PSYCOPG`

SQLite is single-file. PostgreSQL is a server.

```python
import psycopg

with psycopg.connect("postgresql://user:pass@localhost/app") as conn:
    with conn.cursor() as cursor:
        cursor.execute("SELECT name FROM students")
        print(cursor.fetchall())
```

## When to Move to PostgreSQL

- Multiple concurrent writers.
- Network access.
- Advanced types (`JSONB`, arrays).
- Strong constraints.
- Production scale.

## Placeholders

SQLite uses `?`; PostgreSQL uses `%s`.

Never mix them.

---

# 32. 🧪 TESTING DATABASES

```python
import sqlite3
import unittest


class TestRepository(unittest.TestCase):
    def setUp(self):
        self.conn = sqlite3.connect(":memory:")
        self.conn.row_factory = sqlite3.Row
        self.conn.executescript(SCHEMA)
        self.repo = StudentRepository(self.conn)

    def tearDown(self):
        self.conn.close()
```

## Why In-Memory

- Fast.
- Isolated.
- No cleanup.
- No shared state.

Test real SQL, not mocks.

---

# 33. 💾 IN-MEMORY DATABASES

```python
conn = sqlite3.connect(":memory:")
```

## Notes

- Exists only while the connection is open.
- Perfect for tests.
- Same engine as file databases.

## Caution

Do not use in-memory databases in production.

Data disappears when the process ends.

---

# 34. ⚡ PERFORMANCE

## Improvements

- Add indexes for hot queries.
- Select only needed columns.
- Batch inserts with `executemany`.
- Avoid N+1 queries.
- Use `EXPLAIN QUERY PLAN`.
- Paginate large results.
- Keep transactions short.

## Anti-Patterns

- `SELECT *` everywhere.
- Querying inside loops.
- Long-running transactions.
- Missing indexes on joins.

Measure before optimising.

---

# 35. 🗃️ BACKUPS AND DURABILITY

## SQLite

```python
source = sqlite3.connect("app.db")
backup = sqlite3.connect("backup.db")

source.backup(backup)
```

## PostgreSQL

- `pg_dump` for logical backups.
- Continuous archiving for point-in-time recovery.

## Rules

- Back up regularly.
- Verify restores.
- Store backups separately.
- Test recovery.

A backup you cannot restore is not a backup.

---

# 36. 🔐 SECURITY

- Use parameterised queries.
- Grant least privilege.
- Never log credentials.
- Encrypt connections.
- Restrict database file permissions.
- Validate input before storage.
- Audit sensitive access.

## Danger

String-built SQL is the most common
critical vulnerability in database code.

---

# 37. 🏗️ PRACTICAL PROJECT — STUDENT DATABASE

## Goal

Build a small relational system with Python.

## Requirements

1. `courses` and `students` tables.
2. Primary and foreign keys.
3. `CHECK` constraints for grades.
4. A repository with add, get, list, update, delete.
5. A join query returning student and course.
6. An aggregate query counting students per course.
7. An index on the foreign key.
8. A migration adding an email column.
9. Tests using an in-memory database.
10. No string-built SQL.

## Acceptance Criteria

- Invalid references are rejected.
- Duplicate IDs fail.
- Rollbacks leave data unchanged.
- Tests are isolated.
- Queries are parameterised.

---

# 38. 🏋️ EXERCISES

## Exercise 1

Create a table with a primary key.

## Exercise 2

Insert three rows with `executemany`.

## Exercise 3

Select rows with `WHERE` and `ORDER BY`.

## Exercise 4

Update one row and check `rowcount`.

## Exercise 5

Delete a row by ID.

## Exercise 6

Write a join between two tables.

## Exercise 7

Count rows per group.

## Exercise 8

Create an index and inspect the query plan.

## Exercise 9

Demonstrate and prevent SQL injection.

## Exercise 10

Test a repository with an in-memory database.

---

# 39. 📊 ASSESSMENT

Answer the following.

1. What is a primary key?
2. What is a foreign key?
3. What does `NOT NULL` enforce?
4. What is the difference between `WHERE` and `HAVING`?
5. Why does `ORDER BY` matter with `LIMIT`?
6. What does a transaction guarantee?
7. What happens without `COMMIT`?
8. Why are parameterised queries essential?
9. What is an index and what does it cost?
10. Why use a repository?
11. Why test with in-memory databases?
12. When should you move to PostgreSQL?

## Self-Assessment

| Skill | Rating (1–10) |
|---|---|
| SQL basics | |
| Joins | |
| Aggregates | |
| Transactions | |
| `sqlite3` | |
| Parameterised queries | |
| Indexes | |
| Migrations | |
| Testing | |

---

# 40. 📝 REVISION NOTES

## Key Ideas

- Tables, rows, columns, keys.
- Constraints enforce truth.
- Transactions are all-or-nothing.
- Always parameterise queries.
- Indexes speed reads and slow writes.
- Repositories hide SQL.
- Test against a real engine.
- Migrations are versioned code.

## Quick Reference

```text
CREATE TABLE ...          → schema
INSERT INTO ... VALUES (?) → insert
SELECT ... WHERE ...      → query
UPDATE ... SET ... WHERE  → update
DELETE FROM ... WHERE     → delete
BEGIN / COMMIT / ROLLBACK → transaction
CREATE INDEX ...          → performance
PRAGMA foreign_keys = ON  → integrity
```

---

# 41. 🤖 CONNECTION TO AI ENGINEERING

AI systems are data systems.

| Component | Database Role |
|---|---|
| Training data | Storage and versioning |
| Experiment metadata | Run tracking |
| Embeddings | Vector databases |
| Conversations | Message history |
| Agent memory | Persistent state |
| Evaluations | Scores and results |
| Monitoring | Metrics and logs |

## Key Insight

RAG is fundamentally a retrieval problem
built on top of data storage.

SQL and data modelling are prerequisite skills
for LLM engineering.

---

# 42. ✅ COMPLETION CHECKLIST

- [ ] I can explain the relational model.
- [ ] I can create tables with constraints.
- [ ] I can insert, select, update and delete.
- [ ] I can filter, sort and limit results.
- [ ] I can write joins.
- [ ] I can aggregate with `GROUP BY`.
- [ ] I understand transactions and rollbacks.
- [ ] I can connect Python to SQLite.
- [ ] I always use parameterised queries.
- [ ] I can explain SQL injection.
- [ ] I can create and justify indexes.
- [ ] I can migrate a schema.
- [ ] I can build a database repository.
- [ ] I can test with in-memory databases.
- [ ] I know when to use PostgreSQL.

---

<div align="center">

# STORE. QUERY. RELATE. PROTECT.

### Day 27 — Databases and SQL with Python

*Files remember text.
Databases remember truth.*

</div>
