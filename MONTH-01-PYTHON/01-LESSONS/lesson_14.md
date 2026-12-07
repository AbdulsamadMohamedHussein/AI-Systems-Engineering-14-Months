# DAY 14 — JSON, CSV AND STRUCTURED DATA PROCESSING

## AI SYSTEMS ENGINEERING — MONTH 01: PYTHON PROGRAMMING

---

<div align="center">

# 🐍 PYTHON ENGINEERING

### DAY 14: JSON, CSV & STRUCTURED DATA

![Python](https://img.shields.io/badge/Python-Programming-3776AB?style=for-the-badge&logo=python&logoColor=white)
![JSON](https://img.shields.io/badge/JSON-Data_Exchange-000000?style=for-the-badge&logo=json&logoColor=white)
![CSV](https://img.shields.io/badge/CSV-Data_Processing-16A34A?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Learning-8B5CF6?style=for-the-badge)

**LEARN · UNDERSTAND · IMPLEMENT · TEST · DOCUMENT · IMPROVE**

*Developing practical data-processing skills for AI and software engineering.*

</div>

---

# TABLE OF CONTENTS

1. Learning Objectives
2. Introduction to Structured Data
3. Understanding Python Data Structures
4. Introduction to JSON
5. JSON Syntax and Structure
6. JSON Data Types
7. Serialization and Deserialization
8. Python JSON Module
9. Reading JSON Files
10. Writing JSON Files
11. Updating JSON Data
12. Searching JSON Records
13. Validating JSON Data
14. Introduction to CSV
15. CSV Structure
16. Python CSV Module
17. Reading CSV Files
18. Writing CSV Files
19. DictReader and DictWriter
20. JSON vs CSV
21. Data Type Conversion
22. Data Cleaning
23. Data Validation
24. Duplicate Detection
25. Data Analysis
26. Exception Handling
27. Practical Projects
28. Exercises
29. Assessment Questions
30. Revision Notes

---

# 01. LEARNING OBJECTIVES

## 1.1 What We Are Learning

Today we are moving beyond basic file operations.

In the previous lesson, we learned how Python works with files.

Today, we are learning how to store and process
structured information using two important formats:

- JSON
- CSV

These formats are widely used in software engineering,
data science, artificial intelligence and web development.

## 1.2 Learning Outcomes

By the end of this lesson, we should be able to:

1. Explain structured data.
2. Understand JSON syntax.
3. Identify JSON data types.
4. Convert Python dictionaries into JSON.
5. Convert JSON into Python objects.
6. Read JSON files.
7. Write JSON files.
8. Update existing JSON records.
9. Search records inside JSON datasets.
10. Validate JSON information.
11. Explain CSV files.
12. Read CSV datasets.
13. Write CSV datasets.
14. Use csv.reader().
15. Use csv.writer().
16. Use csv.DictReader().
17. Use csv.DictWriter().
18. Convert CSV records into Python objects.
19. Convert JSON records into CSV.
20. Clean inconsistent datasets.
21. Detect duplicate records.
22. Calculate basic dataset statistics.
23. Handle file-related exceptions.
24. Build practical data-processing applications.

## 1.3 Why This Lesson Matters

AI systems work with information.

That information may come from:

- APIs
- Databases
- CSV datasets
- JSON responses
- Configuration files
- External services
- Machine learning datasets

An AI engineer must understand how to receive,
organize, validate, transform and store this information.

JSON and CSV provide two important foundations.

---

# 02. INTRODUCTION TO STRUCTURED DATA

## 2.1 What Is Data?

Data represents information that can be collected,
stored, processed and analyzed.

Examples:

- Student names
- Examination scores
- Product prices
- Customer information
- Weather measurements
- Machine learning predictions
- Financial transactions

Example:

```python
student_name = "Abdulsamad"
student_age = 20
student_grade = 92
