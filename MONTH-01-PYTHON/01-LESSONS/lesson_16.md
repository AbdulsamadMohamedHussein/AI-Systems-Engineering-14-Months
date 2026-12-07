# DAY 16 — PYTHON DATABASE PROGRAMMING WITH SQLITE

# AI SYSTEMS ENGINEERING — 14-MONTH PROGRAMME

---

<div align="center">

# 🗄️ DATABASE ENGINEERING

### PYTHON · SQL · SQLITE · DATA MANAGEMENT

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-4479A1?style=for-the-badge&logo=postgresql&logoColor=white)
![Database](https://img.shields.io/badge/Database-Engineering-8B5CF6?style=for-the-badge)

**LEARN · DESIGN · STORE · QUERY · ANALYSE · BUILD**

*Developing the ability to design, create and manage
reliable data storage systems using Python and SQL.*

</div>

---

# TABLE OF CONTENTS

| No. | Topic |
|---|---|
| 01 | Learning Objectives |
| 02 | Introduction to Databases |
| 03 | Why Databases Are Important |
| 04 | Database Fundamentals |
| 05 | Types of Databases |
| 06 | Relational Databases |
| 07 | Database Architecture |
| 08 | Introduction to SQL |
| 09 | SQL Categories |
| 10 | SQLite Fundamentals |
| 11 | Python sqlite3 Module |
| 12 | Creating a Database |
| 13 | Database Connections |
| 14 | Tables and Records |
| 15 | SQL Data Types |
| 16 | Primary Keys |
| 17 | Foreign Keys |
| 18 | Database Constraints |
| 19 | INSERT Operations |
| 20 | SELECT Operations |
| 21 | WHERE Conditions |
| 22 | Comparison Operators |
| 23 | Logical Operators |
| 24 | LIKE and Pattern Matching |
| 25 | ORDER BY |
| 26 | LIMIT and OFFSET |
| 27 | UPDATE Operations |
| 28 | DELETE Operations |
| 29 | Aggregate Functions |
| 30 | GROUP BY |
| 31 | HAVING |
| 32 | Database Relationships |
| 33 | SQL JOIN Operations |
| 34 | Subqueries |
| 35 | NULL Values |
| 36 | Transactions |
| 37 | COMMIT and ROLLBACK |
| 38 | ACID Properties |
| 39 | SQL Injection |
| 40 | Parameterized Queries |
| 41 | Database Indexing |
| 42 | Database Normalization |
| 43 | Python Database Integration |
| 44 | Object-Oriented Database Design |
| 45 | Database Error Handling |
| 46 | Database Backup and Recovery |
| 47 | JSON and Database Integration |
| 48 | API and Database Integration |
| 49 | Database Performance |
| 50 | Practical Engineering Project |
| 51 | Exercises |
| 52 | Engineering Assessment |
| 53 | Revision Notes |
| 54 | Completion Checklist |
| 55 | Connection to AI Engineering |

---

# 01. LEARNING OBJECTIVES

## 1.1 What Are We Learning Today?

Today we are moving from temporary data handling
and external API communication into structured
data storage.

In previous lessons, we worked with:

- Python programming.
- Functions and reusable code.
- Exception handling.
- File handling.
- JSON.
- CSV.
- HTTP requests.
- APIs.

We now need a way to store information
permanently and retrieve it whenever necessary.

This is where databases become important.

## 1.2 Learning Outcomes

By the end of Day 16, we should understand:

1. What databases are.
2. Why software applications need databases.
3. Different database types.
4. Relational database architecture.
5. SQL fundamentals.
6. SQLite.
7. Python database integration.
8. Creating database files.
9. Creating database tables.
10. Inserting records.
11. Retrieving records.
12. Updating records.
13. Deleting records.
14. Filtering database information.
15. Sorting records.
16. Aggregating data.
17. Database relationships.
18. SQL JOIN operations.
19. Database constraints.
20. Transactions.
21. SQL security.
22. Database backups.
23. Database performance.
24. Building complete database applications.

## 1.3 Engineering Objectives

The objective is not simply to memorize SQL commands.

We want to develop the ability to build software
that can reliably store, retrieve, update and manage
information.

A professional Python application should be able to:

- Connect to a database.
- Validate incoming information.
- Store structured records.
- Retrieve specific information.
- Handle database failures.
- Protect against unsafe queries.
- Maintain data consistency.
- Export and back up information.

---

# 02. INTRODUCTION TO DATABASES

## 2.1 What Is a Database?

A database is an organized collection of information
that can be stored, managed, searched and retrieved.

A database provides a structured way of managing
information used by software applications.

Consider a university.

It may need to store:

- Student information.
- Lecturer information.
- Course information.
- Examination results.
- Attendance records.
- Department information.
- Registration records.

Without a database, managing thousands of records
would become difficult.

A database provides an organized solution.

## 2.2 Real-World Examples

| Industry | Database Usage |
|---|---|
| Banking | Customer accounts and transactions |
| Healthcare | Patient and appointment records |
| Education | Students and academic results |
| E-commerce | Products and customer orders |
| Transportation | Vehicles and routes |
| Government | Public administrative records |
| Telecommunications | Subscriber information |
| Artificial Intelligence | Application and model data |
| Social Media | Users, posts and comments |
| Finance | Financial records |

## 2.3 Database vs Ordinary File

We have already studied file handling.

Python can save information in:

- TXT files.
- CSV files.
- JSON files.

However, databases provide additional capabilities.

| Feature | Ordinary File | Database |
|---|---|---|
| Store information | Yes | Yes |
| Search records | Usually manual or programmed | SQL queries |
| Update individual records | Requires custom logic | SQL UPDATE |
| Relationships | Must be implemented manually | Relational support |
| Constraints | Mostly custom logic | Built-in constraints |
| Transactions | Not generally built in | Supported |
| Multiple users | Requires additional coordination | Database-dependent support |
| Indexing | Requires custom implementation | Supported |
| Data integrity | Application-dependent | Database constraints |

Important:

Databases are not always better than files.

Small configuration files may be more appropriate
as JSON or TXT.

Databases become especially useful when information
needs structured querying, relationships,
consistency and repeated updates.

---

# 03. WHY DATABASES ARE IMPORTANT

Imagine developing a student management application.

Without a database:

1. Student information may be stored in multiple files.
2. Searching becomes increasingly complicated.
3. Updating records requires custom file operations.
4. Duplicate information becomes difficult to manage.
5. Relationships between students and courses
   require additional programming.

With a relational database:

1. Students are stored in a student table.
2. Courses are stored in a course table.
3. Enrollments connect students and courses.
4. SQL retrieves related information.
5. Constraints protect data consistency.

## 3.1 Important Database Advantages

### Organization

Information is stored in structured tables
or other organized data structures.

### Persistence

Information remains available after an application
has been closed.

### Querying

SQL allows applications to retrieve specific records.

### Consistency

Constraints and transactions help protect
the correctness of stored information.

### Relationships

Relational databases connect related records.

### Security

Database permissions and application-level
security controls help protect information.

### Scalability

Database technologies support different
application sizes and workloads.

---

# 04. DATABASE FUNDAMENTALS

Before writing SQL, we need to understand
the basic database vocabulary.

## 4.1 Database

The complete organized storage system.

## 4.2 Table

A table stores information about a particular entity.

Example:

STUDENTS

| ID | Name | Age | Course |
|---|---|---|---|
| 1 | Ahmed | 21 | Python |
| 2 | Fatima | 22 | AI |
| 3 | Samad | 20 | Data Science |

## 4.3 Row

A row represents one record.

For example:

| ID | Name | Age | Course |
|---|---|---|---|
| 1 | Ahmed | 21 | Python |

This row represents one student.

## 4.4 Column

A column represents one attribute.

Examples:

- ID.
- Name.
- Age.
- Course.
- Email.

## 4.5 Record

A record is a collection of related field values
representing one stored entity.

## 4.6 Schema

A schema describes the structure of a database.

It defines elements such as:

- Tables.
- Columns.
- Data types.
- Relationships.
- Constraints.
- Indexes.

## 4.7 Database Vocabulary

| Term | Meaning |
|---|---|
| Database | Organized data storage |
| Table | Structured collection of records |
| Row | Individual record |
| Column | Attribute |
| Schema | Database structure |
| Query | Database instruction |
| Record | Stored entity information |
| Constraint | Rule applied to data |
| Index | Structure that helps retrieval |
| Transaction | Group of database operations |

---

# 05. TYPES OF DATABASES

Different applications need different
database technologies.

## 5.1 Relational Databases

Relational databases organize information
into tables.

Tables can be connected through relationships.

Examples:

- SQLite.
- PostgreSQL.
- MySQL.
- Microsoft SQL Server.
- Oracle Database.

They commonly use SQL.

## 5.2 Document Databases

Document databases store information
as documents.

Documents are often JSON-like structures.

Example:

```json
{
    "student_id": 1,
    "name": "Abdulsamad",
    "course": "Artificial Intelligence",
    "skills": [
        "Python",
        "Machine Learning",
        "SQL"
    ]
}
