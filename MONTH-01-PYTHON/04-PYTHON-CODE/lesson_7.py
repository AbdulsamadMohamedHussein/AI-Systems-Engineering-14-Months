"""
===========================================================
AI SYSTEMS ENGINEERING PROGRAMME
MONTH 01 - PYTHON PROGRAMMING
DAY 07 - DICTIONARIES AND SETS
===========================================================

Author: Abdulsamad Mohamed Hussein

Topics:
1. Dictionary fundamentals
2. Creating dictionaries
3. Accessing dictionary values
4. Adding and updating data
5. Removing dictionary elements
6. Dictionary methods
7. Looping through dictionaries
8. Nested dictionaries
9. Set fundamentals
10. Set operations
11. Removing duplicates
12. Practical student database
13. Mini AI engineering examples
14. Exercises

Run:
python lesson_7.py
===========================================================
"""

# =========================================================
# SECTION 1: INTRODUCTION
# =========================================================

print("=" * 60)
print("PYTHON DAY 07: DICTIONARIES AND SETS")
print("=" * 60)

# A dictionary stores information in key-value pairs.

student = {
    "name": "Abdulsamad",
    "age": 20,
    "course": "Artificial Intelligence",
    "country": "Kenya"
}

print("\nSECTION 1: BASIC DICTIONARY")
print(student)

# =========================================================
# SECTION 2: ACCESSING DICTIONARY VALUES
# =========================================================

print("\nSECTION 2: ACCESSING VALUES")

print("Name:", student["name"])
print("Course:", student["course"])

# get() safely retrieves a value.

print("Age:", student.get("age"))
print("Grade:", student.get("grade", "Not assigned"))

# =========================================================
# SECTION 3: ADDING NEW VALUES
# =========================================================

print("\nSECTION 3: ADDING VALUES")

student["university"] = "Guilin University"
student["year"] = 2026

print(student)

# =========================================================
# SECTION 4: UPDATING VALUES
# =========================================================

print("\nSECTION 4: UPDATING VALUES")

student["age"] = 21
student["course"] = "AI Systems Engineering"

print(student)

# update() can change several values.

student.update({
    "age": 22,
    "specialization": "Machine Learning"
})

print("Updated student:", student)

# =========================================================
# SECTION 5: REMOVING VALUES
# =========================================================

print("\nSECTION 5: REMOVING VALUES")

temporary_student = student.copy()

removed_country = temporary_student.pop("country")
print("Removed country:", removed_country)

temporary_student.popitem()
print("After popitem:", temporary_student)

del temporary_student["age"]
print("After deleting age:", temporary_student)

# clear() removes every item.
empty_dictionary = {"temporary": True}
empty_dictionary.clear()

print("Cleared dictionary:", empty_dictionary)

# =========================================================
# SECTION 6: DICTIONARY METHODS
# =========================================================

print("\nSECTION 6: DICTIONARY METHODS")

print("Keys:", student.keys())
print("Values:", student.values())
print("Items:", student.items())

print("Number of entries:", len(student))
print("Does name exist?", "name" in student)
print("Does salary exist?", "salary" in student)

# =========================================================
# SECTION 7: LOOPING THROUGH DICTIONARIES
# =========================================================

print("\nSECTION 7: LOOPING")

for key in student:
    print(key)

for value in student.values():
    print(value)

for key, value in student.items():
    print(f"{key}: {value}")

# =========================================================
# SECTION 8: NESTED DICTIONARIES
# =========================================================

print("\nSECTION 8: NESTED DICTIONARIES")

students = {
    "student_001": {
        "name": "Abdulsamad",
        "age": 20,
        "score": 88
    },
    "student_002": {
        "name": "Ali",
        "age": 21,
        "score": 92
    },
    "student_003": {
        "name": "Sara",
        "age": 19,
        "score": 95
    }
}

print(students)

print("First student:", students["student_001"]["name"])
print("Second student score:", students["student_002"]["score"])

# Loop through nested records.

for student_id, details in students.items():
    print("\nStudent ID:", student_id)

    for key, value in details.items():
        print(f"{key}: {value}")

# =========================================================
# SECTION 9: CALCULATING STUDENT AVERAGES
# =========================================================

print("\nSECTION 9: STUDENT PERFORMANCE")

scores = {
    "Python": 90,
    "Mathematics": 85,
    "Machine Learning": 92,
    "Computer Vision": 88
}

total = sum(scores.values())
average = total / len(scores)

print("Scores:", scores)
print("Total:", total)
print("Average:", round(average, 2))

if average >= 90:
    print("Performance: Excellent")
elif average >= 80:
    print("Performance: Very Good")
elif average >= 70:
    print("Performance: Good")
else:
    print("Performance: Needs improvement")

# =========================================================
# SECTION 10: DICTIONARY COMPREHENSION
# =========================================================

print("\nSECTION 10: DICTIONARY COMPREHENSION")

numbers = [1, 2, 3, 4, 5, 6]

squares = {
    number: number ** 2
    for number in numbers
}

print("Squares:", squares)

even_squares = {
    number: number ** 2
    for number in numbers
    if number % 2 == 0
}

print("Even squares:", even_squares)

# =========================================================
# SECTION 11: INTRODUCTION TO SETS
# =========================================================

print("\nSECTION 11: PYTHON SETS")

# A set stores unique values.

programming_languages = {
    "Python",
    "Java",
    "C++",
    "JavaScript",
    "Python"
}

print("Unique languages:", programming_languages)
print("Number of languages:", len(programming_languages))

# Duplicate Python is stored only once.

# =========================================================
# SECTION 12: ADDING AND REMOVING SET ITEMS
# =========================================================

print("\nSECTION 12: MODIFYING SETS")

languages = {"Python", "Java"}

languages.add("C++")
print("After add:", languages)

languages.update(["SQL", "JavaScript"])
print("After update:", languages)

languages.remove("Java")
print("After remove:", languages)

languages.discard("Ruby")
print("After discard:", languages)

# =========================================================
# SECTION 13: SET UNION
# =========================================================

print("\nSECTION 13: SET UNION")

python_students = {"Ali", "Sara", "John", "Abdulsamad"}
ml_students = {"Sara", "Mary", "Abdulsamad", "David"}

all_students = python_students.union(ml_students)

print("Python students:", python_students)
print("ML students:", ml_students)
print("All students:", all_students)

# =========================================================
# SECTION 14: SET INTERSECTION
# =========================================================

print("\nSECTION 14: SET INTERSECTION")

common_students = python_students.intersection(ml_students)

print("Students taking both courses:", common_students)

# =========================================================
# SECTION 15: SET DIFFERENCE
# =========================================================

print("\nSECTION 15: SET DIFFERENCE")

python_only = python_students.difference(ml_students)
ml_only = ml_students.difference(python_students)

print("Only Python:", python_only)
print("Only ML:", ml_only)

# =========================================================
# SECTION 16: SYMMETRIC DIFFERENCE
# =========================================================

print("\nSECTION 16: SYMMETRIC DIFFERENCE")

different_students = python_students.symmetric_difference(
    ml_students
)

print("Students in only one course:", different_students)

# =========================================================
# SECTION 17: SET RELATIONSHIPS
# =========================================================

print("\nSECTION 17: SET RELATIONSHIPS")

group_a = {1, 2, 3}
group_b = {1, 2, 3, 4, 5}

print("Subset:", group_a.issubset(group_b))
print("Superset:", group_b.issuperset(group_a))
print("Disjoint:", group_a.isdisjoint({8, 9}))

# =========================================================
# SECTION 18: REMOVING DUPLICATES FROM A LIST
# =========================================================

print("\nSECTION 18: DUPLICATE REMOVAL")

raw_data = [
    "Python",
    "Java",
    "Python",
    "C++",
    "Java",
    "Python",
    "SQL"
]

unique_data = set(raw_data)

print("Original data:", raw_data)
print("Unique data:", unique_data)

# Preserve the original order when removing duplicates.

ordered_unique = list(dict.fromkeys(raw_data))
print("Ordered unique data:", ordered_unique)

# =========================================================
# SECTION 19: MINI PROJECT - STUDENT DATABASE
# =========================================================

print("\nSECTION 19: MINI STUDENT DATABASE")

database = {}

def add_student(student_id, name, course, score):
    """Add a student record to the database."""

    if student_id in database:
        print("Student ID already exists.")
        return

    if not 0 <= score <= 100:
        print("Score must be between 0 and 100.")
        return

    database[student_id] = {
        "name": name,
        "course": course,
        "score": score
    }

    print(f"{name} added successfully.")

def find_student(student_id):
    """Find a student using their ID."""

    return database.get(student_id, "Student not found.")

def update_student_score(student_id, new_score):
    """Update a student's examination score."""

    if student_id not in database:
        print("Student not found.")
        return

    if not 0 <= new_score <= 100:
        print("Invalid score.")
        return

    database[student_id]["score"] = new_score
    print("Score updated.")

def delete_student(student_id):
    """Delete a student record."""

    if student_id in database:
        del database[student_id]
        print("Student deleted.")
    else:
        print("Student not found.")

def display_database():
    """Display every student record."""

    if not database:
        print("Database is empty.")
        return

    for student_id, details in database.items():
        print("\nID:", student_id)

        for key, value in details.items():
            print(f"{key}: {value}")

# Add sample students.

add_student("AI001", "Abdulsamad", "Artificial Intelligence", 95)
add_student("AI002", "Ali", "Computer Science", 87)
add_student("AI003", "Sara", "Machine Learning", 91)

display_database()

print("\nSearching for AI001:")
print(find_student("AI001"))

update_student_score("AI002", 93)

print("\nUpdated database:")
display_database()

delete_student("AI003")

print("\nFinal database:")
display_database()

# =========================================================
# SECTION 20: SIMPLE AI DATA CONFIGURATION
# =========================================================

print("\nSECTION 20: AI CONFIGURATION")

model_config = {
    "model_name": "ImageClassifier",
    "input_size": (224, 224),
    "learning_rate": 0.001,
    "epochs": 20,
    "optimizer": "Adam",
    "classes": {"cat", "dog", "bird"}
}

print("Model:", model_config["model_name"])
print("Input size:", model_config["input_size"])
print("Learning rate:", model_config["learning_rate"])
print("Classes:", model_config["classes"])

# Update the model configuration.

model_config["epochs"] = 50
model_config["device"] = "CPU"

print("Updated configuration:", model_config)

# =========================================================
# SECTION 21: DATA VALIDATION
# =========================================================

print("\nSECTION 21: DATA VALIDATION")

required_fields = {"name", "age", "course"}

submitted_record = {
    "name": "Abdulsamad",
    "age": 20,
    "course": "Artificial Intelligence"
}

available_fields = set(submitted_record.keys())

missing_fields = required_fields.difference(available_fields)

if not missing_fields:
    print("Record is valid.")
else:
    print("Missing fields:", missing_fields)

# =========================================================
# SECTION 22: PRACTICAL EXERCISES
# =========================================================

print("\nSECTION 22: PRACTICAL EXERCISES")

print("""
EXERCISE 1:
Create a dictionary containing your name, age,
country, university and degree.

EXERCISE 2:
Add three programming languages to your dictionary.

EXERCISE 3:
Update your age and degree.

EXERCISE 4:
Create a nested dictionary containing five students.

EXERCISE 5:
Calculate the average score of five students.

EXERCISE 6:
Create two sets of programming languages.

EXERCISE 7:
Find the union and intersection of those sets.

EXERCISE 8:
Remove duplicates from a list of 20 names.

EXERCISE 9:
Build a simple inventory database.

EXERCISE 10:
Create an AI model configuration dictionary.
""")

# =========================================================
# SECTION 23: FINAL KNOWLEDGE CHECK
# =========================================================

print("\nSECTION 23: KNOWLEDGE CHECK")

questions = {
    "What does a dictionary store?":
        "Key-value pairs",

    "Which method safely retrieves a dictionary value?":
        "get()",

    "Which collection stores unique values?":
        "Set",

    "Which set operation combines two sets?":
        "Union",

    "Which set operation finds common values?":
        "Intersection"
}

for question, answer in questions.items():
    print("\nQuestion:", question)
    print("Answer:", answer)

# =========================================================
# COMPLETION
# =========================================================

print("\n" + "=" * 60)
print("PYTHON DAY 07 COMPLETED!")
print("Keep practising. Build real projects.")
print("Learn -> Understand -> Code -> Experiment -> Build.")
print("=" * 60)
