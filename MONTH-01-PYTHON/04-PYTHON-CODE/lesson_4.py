
"""
====================================================================
AI SYSTEMS ENGINEERING — 14-MONTH PROGRAMME
MONTH 01: PROGRAMMING FOUNDATIONS
LESSON 04: PYTHON DICTIONARIES AND SETS
====================================================================

Author: Abdulsamad Mohamed Hussein
Lesson: 04
Topic: Dictionaries and Sets
Level: Intermediate Foundations
Estimated Duration: 4–5 Hours

LEARNING OBJECTIVES
-------------------
1. Understand dictionaries and key-value pairs.
2. Create, access, modify, and delete dictionary entries.
3. Use dictionary methods effectively.
4. Work with nested dictionaries.
5. Iterate through dictionary keys, values, and items.
6. Understand sets and uniqueness.
7. Perform mathematical set operations.
8. Use dictionaries and sets in practical data processing.
9. Apply these concepts to AI engineering workflows.

====================================================================
"""


# ================================================================
# SECTION 01 — INTRODUCTION TO DICTIONARIES
# ================================================================

print("\n" + "=" * 65)
print("SECTION 01: INTRODUCTION TO DICTIONARIES")
print("=" * 65)

# A dictionary stores information as KEY-VALUE pairs.
#
# Example:
# A student has a name, age, university, and department.
#
# Instead of storing these values separately, we organize
# them inside one dictionary.

student = {
    "name": "Abdulsamad",
    "age": 22,
    "university": "Guilin University",
    "department": "Artificial Intelligence"
}

print(student)

# Dictionary characteristics:
#
# 1. Dictionaries store key-value pairs.
# 2. Keys must be unique.
# 3. Values can be duplicated.
# 4. Dictionaries are mutable.
# 5. Keys must be hashable.
# 6. Dictionaries preserve insertion order.


# ================================================================
# SECTION 02 — ACCESSING DICTIONARY VALUES
# ================================================================

print("\n" + "=" * 65)
print("SECTION 02: ACCESSING DICTIONARY VALUES")
print("=" * 65)

# Method 1: Access using square brackets.

print("Student name:", student["name"])
print("University:", student["university"])

# Important:
# Accessing a nonexistent key using [] produces a KeyError.

# Method 2: Use get().

print("Student age:", student.get("age"))

# If the key does not exist, get() returns None by default.

print("Email:", student.get("email"))

# We can provide a default value.

print("Email:", student.get("email", "Not provided"))

# Difference:
#
# student["email"]  -> KeyError if missing.
# student.get("email") -> None if missing.


# ================================================================
# SECTION 03 — ADDING NEW DICTIONARY ENTRIES
# ================================================================

print("\n" + "=" * 65)
print("SECTION 03: ADDING NEW ENTRIES")
print("=" * 65)

student["email"] = "abdulsamadmohamed09@gmail.com"
student["country"] = "Pakistan"

print(student)

# Adding an existing key replaces its value.

student["age"] = 23

print("Updated age:", student["age"])


# ================================================================
# SECTION 04 — MODIFYING DICTIONARIES
# ================================================================

print("\n" + "=" * 65)
print("SECTION 04: MODIFYING DICTIONARIES")
print("=" * 65)

# update() modifies several entries simultaneously.

student.update({
    "age": 24,
    "department": "AI Systems Engineering",
    "status": "Learning"
})

print(student)

# setdefault() inserts a key only if it does not already exist.

student.setdefault("city", "Guilin")

print("City:", student["city"])

# If the key already exists, setdefault() does not replace it.

student.setdefault("city", "Beijing")

print("City remains:", student["city"])


# ================================================================
# SECTION 05 — REMOVING DICTIONARY ENTRIES
# ================================================================

print("\n" + "=" * 65)
print("SECTION 05: REMOVING ENTRIES")
print("=" * 65)

# pop() removes a specified key and returns its value.

removed_country = student.pop("country")

print("Removed country:", removed_country)

# popitem() removes the last inserted key-value pair.

last_item = student.popitem()

print("Last removed item:", last_item)

# del removes a specific key.

del student["status"]

print("After deletion:", student)

# clear() removes everything.

temporary = {"A": 1, "B": 2}
temporary.clear()

print("Cleared dictionary:", temporary)


# ================================================================
# SECTION 06 — IMPORTANT DICTIONARY METHODS
# ================================================================

print("\n" + "=" * 65)
print("SECTION 06: DICTIONARY METHODS")
print("=" * 65)

employee = {
    "name": "David",
    "position": "AI Developer",
    "salary": 5000,
    "department": "Engineering"
}

# keys() returns all keys.

print("KEYS:")
print(employee.keys())

# values() returns all values.

print("\nVALUES:")
print(employee.values())

# items() returns key-value pairs.

print("\nITEMS:")
print(employee.items())

# copy() creates a shallow copy.

employee_copy = employee.copy()

print("\nCOPY:")
print(employee_copy)

# fromkeys() creates a dictionary from a sequence of keys.

subjects = ["Python", "Mathematics", "Machine Learning"]

subject_status = dict.fromkeys(subjects, "Not started")

print("\nSUBJECT STATUS:")
print(subject_status)


# ================================================================
# SECTION 07 — LOOPING THROUGH DICTIONARIES
# ================================================================

print("\n" + "=" * 65)
print("SECTION 07: LOOPING THROUGH DICTIONARIES")
print("=" * 65)

model_scores = {
    "Linear Regression": 0.82,
    "Decision Tree": 0.87,
    "Random Forest": 0.93,
    "Neural Network": 0.96
}

# Loop through keys.

print("MODEL NAMES:")

for model in model_scores:
    print(model)

# Loop through values.

print("\nMODEL SCORES:")

for score in model_scores.values():
    print(score)

# Loop through keys and values.

print("\nMODEL PERFORMANCE:")

for model, score in model_scores.items():
    print(f"{model}: {score}")

# Filtering dictionary entries.

print("\nMODELS WITH SCORES ABOVE 0.90:")

for model, score in model_scores.items():

    if score > 0.90:
        print(model, score)


# ================================================================
# SECTION 08 — NESTED DICTIONARIES
# ================================================================

print("\n" + "=" * 65)
print("SECTION 08: NESTED DICTIONARIES")
print("=" * 65)

# A dictionary can contain another dictionary.

students = {

    "student_001": {
        "name": "Ali",
        "age": 21,
        "score": 85
    },

    "student_002": {
        "name": "Sarah",
        "age": 22,
        "score": 92
    },

    "student_003": {
        "name": "John",
        "age": 23,
        "score": 78
    }

}

print(students)

# Accessing nested information.

print("\nStudent 001:")
print(students["student_001"])

print("\nStudent 002 name:")
print(students["student_002"]["name"])

print("\nStudent 003 score:")
print(students["student_003"]["score"])

# Modifying nested information.

students["student_001"]["score"] = 95

print("\nUpdated student:")
print(students["student_001"])


# ================================================================
# SECTION 09 — DICTIONARY COMPREHENSIONS
# ================================================================

print("\n" + "=" * 65)
print("SECTION 09: DICTIONARY COMPREHENSIONS")
print("=" * 65)

# A dictionary comprehension creates a dictionary
# using a concise expression.

numbers = [1, 2, 3, 4, 5]

squares = {
    number: number ** 2
    for number in numbers
}

print("Squares:", squares)

# Filtering with dictionary comprehension.

scores = {
    "Ali": 85,
    "Sarah": 92,
    "John": 67,
    "David": 95
}

passed_students = {
    name: score
    for name, score in scores.items()
    if score >= 70
}

print("Passed students:", passed_students)

# Transforming dictionary values.

temperatures_celsius = {
    "Monday": 25,
    "Tuesday": 30,
    "Wednesday": 22
}

temperatures_fahrenheit = {
    day: (temperature * 9 / 5) + 32
    for day, temperature in temperatures_celsius.items()
}

print("Fahrenheit:", temperatures_fahrenheit)


# ================================================================
# SECTION 10 — INTRODUCTION TO SETS
# ================================================================

print("\n" + "=" * 65)
print("SECTION 10: INTRODUCTION TO SETS")
print("=" * 65)

# A set stores UNIQUE elements.
#
# Unlike lists:
# Sets do not allow duplicate elements.
#
# Sets are unordered collections.
# They are mutable.
# Set elements must be hashable.

numbers = {1, 2, 3, 4, 5}

print(numbers)

# Duplicate elements are automatically removed.

duplicate_numbers = {1, 2, 2, 3, 3, 3, 4}

print("Unique numbers:", duplicate_numbers)

# Creating an empty set.

empty_set = set()

# IMPORTANT:
# {} creates an empty dictionary, NOT an empty set.

empty_dictionary = {}

print("Empty set:", empty_set)
print("Empty dictionary:", empty_dictionary)


# ================================================================
# SECTION 11 — ADDING AND REMOVING SET ELEMENTS
# ================================================================

print("\n" + "=" * 65)
print("SECTION 11: ADDING AND REMOVING SET ELEMENTS")
print("=" * 65)

programming_languages = {"Python", "Java", "C++"}

# add() inserts one element.

programming_languages.add("JavaScript")

print(programming_languages)

# update() inserts multiple elements.

programming_languages.update(["Go", "Rust", "Python"])

print(programming_languages)

# remove() removes an element.
# It raises KeyError if the element does not exist.

programming_languages.remove("Java")

print(programming_languages)

# discard() removes an element if it exists.
# It does not raise KeyError if missing.

programming_languages.discard("Ruby")

print(programming_languages)

# pop() removes and returns an arbitrary element.

removed_language = programming_languages.pop()

print("Removed:", removed_language)

# clear() removes every element.

temporary_set = {10, 20, 30}
temporary_set.clear()

print("Cleared set:", temporary_set)


# ================================================================
# SECTION 12 — MATHEMATICAL SET OPERATIONS
# ================================================================

print("\n" + "=" * 65)
print("SECTION 12: SET OPERATIONS")
print("=" * 65)

python_students = {"Ali", "Sarah", "John", "David"}

machine_learning_students = {"Sarah", "David", "Mary", "Peter"}

# UNION:
# All unique elements from both sets.

union = python_students | machine_learning_students

print("UNION:")
print(union)

# INTERSECTION:
# Elements that appear in both sets.

intersection = python_students & machine_learning_students

print("\nINTERSECTION:")
print(intersection)

# DIFFERENCE:
# Elements present in the first set but not the second.

difference = python_students - machine_learning_students

print("\nDIFFERENCE:")
print(difference)

# SYMMETRIC DIFFERENCE:
# Elements appearing in either set, but not both.

symmetric_difference = (
    python_students ^ machine_learning_students
)

print("\nSYMMETRIC DIFFERENCE:")
print(symmetric_difference)

# Equivalent method syntax.

print("\nMETHOD-BASED OPERATIONS:")

print(python_students.union(machine_learning_students))

print(
    python_students.intersection(
        machine_learning_students
    )
)

print(
    python_students.difference(
        machine_learning_students
    )
)


# ================================================================
# SECTION 13 — SET COMPARISONS
# ================================================================

print("\n" + "=" * 65)
print("SECTION 13: SET COMPARISONS")
print("=" * 65)

basic_skills = {"Python", "Git"}

advanced_skills = {"Python", "Git", "Machine Learning", "Deep Learning"}

# issubset(): Are all elements in another set?

print(
    "Basic skills are a subset:",
    basic_skills.issubset(advanced_skills)
)

# issuperset(): Does this set contain another set?

print(
    "Advanced skills are a superset:",
    advanced_skills.issuperset(basic_skills)
)

# isdisjoint(): Do two sets share no elements?

skills_a = {"Python", "Java"}
skills_b = {"HTML", "CSS"}

print(
    "Disjoint sets:",
    skills_a.isdisjoint(skills_b)
)


# ================================================================
# SECTION 14 — CONVERTING BETWEEN DATA STRUCTURES
# ================================================================

print("\n" + "=" * 65)
print("SECTION 14: DATA STRUCTURE CONVERSION")
print("=" * 65)

# List to set: removes duplicates.

student_names = [
    "Ali", "Sarah", "Ali", "John", "Sarah"
]

unique_names = set(student_names)

print("Original list:", student_names)
print("Unique names:", unique_names)

# Set to list.

names_list = list(unique_names)

print("Converted list:", names_list)

# Dictionary keys to list.

student_dictionary = {
    "Ali": 90,
    "Sarah": 95,
    "John": 80
}

student_keys = list(student_dictionary.keys())

print("Student keys:", student_keys)


# ================================================================
# SECTION 15 — PRACTICAL PROJECT 1
# STUDENT RECORD MANAGEMENT SYSTEM
# ================================================================

print("\n" + "=" * 65)
print("PROJECT 1: STUDENT RECORD MANAGEMENT")
print("=" * 65)

student_records = {

    "ST001": {
        "name": "Ali",
        "python": 85,
        "mathematics": 90
    },

    "ST002": {
        "name": "Sarah",
        "python": 95,
        "mathematics": 88
    },

    "ST003": {
        "name": "John",
        "python": 72,
        "mathematics": 78
    }

}

# Display all student records.

for student_id, information in student_records.items():

    print("\nStudent ID:", student_id)

    print("Name:", information["name"])

    print("Python:", information["python"])

    print("Mathematics:", information["mathematics"])

    average = (
        information["python"] +
        information["mathematics"]
    ) / 2

    print("Average:", average)

    if average >= 80:
        print("Performance: Excellent")

    elif average >= 70:
        print("Performance: Good")

    else:
        print("Performance: Needs improvement")


# ================================================================
# SECTION 16 — PRACTICAL PROJECT 2
# AI MODEL PERFORMANCE TRACKER
# ================================================================

print("\n" + "=" * 65)
print("PROJECT 2: AI MODEL PERFORMANCE TRACKER")
print("=" * 65)

ai_models = {

    "Model_A": {
        "accuracy": 0.85,
        "precision": 0.82,
        "recall": 0.80
    },

    "Model_B": {
        "accuracy": 0.91,
        "precision": 0.90,
        "recall": 0.88
    },

    "Model_C": {
        "accuracy": 0.95,
        "precision": 0.93,
        "recall": 0.92
    }

}

for model_name, metrics in ai_models.items():

    print("\nMODEL:", model_name)

    for metric_name, value in metrics.items():

        print(f"{metric_name}: {value:.2f}")

# Find the model with the highest accuracy.

best_model = max(
    ai_models,
    key=lambda model: ai_models[model]["accuracy"]
)

print("\nBest model:", best_model)

print(
    "Accuracy:",
    ai_models[best_model]["accuracy"]
)


# ================================================================
# SECTION 17 — PRACTICAL PROJECT 3
# DATA DEDUPLICATION
# ================================================================

print("\n" + "=" * 65)
print("PROJECT 3: DATA DEDUPLICATION")
print("=" * 65)

# Duplicate records can appear in datasets.
# Sets can help identify repeated values.

raw_emails = [

    "ali@example.com",
    "sarah@example.com",
    "ali@example.com",
    "john@example.com",
    "sarah@example.com",
    "david@example.com"

]

unique_emails = set(raw_emails)

print("Original records:", len(raw_emails))

print("Unique records:", len(unique_emails))

print("Duplicates removed:", len(raw_emails) - len(unique_emails))

print("Unique emails:", sorted(unique_emails))


# ================================================================
# SECTION 18 — PRACTICAL PROJECT 4
# WORD FREQUENCY COUNTER
# ================================================================

print("\n" + "=" * 65)
print("PROJECT 4: WORD FREQUENCY COUNTER")
print("=" * 65)

text_data = """
artificial intelligence is transforming technology
artificial intelligence uses machine learning
machine learning uses data
"""

# Normalize the text.

words = text_data.lower().split()

# Dictionary to count each word.

word_frequency = {}

for word in words:

    if word in word_frequency:

        word_frequency[word] += 1

    else:

        word_frequency[word] = 1

print("WORD FREQUENCIES:")

for word, frequency in word_frequency.items():

    print(f"{word}: {frequency}")

# Identify unique words.

unique_words = set(words)

print("\nUnique words:", unique_words)

print("Total words:", len(words))

print("Unique words count:", len(unique_words))


# ================================================================
# SECTION 19 — PRACTICAL PROJECT 5
# SIMPLE INVENTORY MANAGEMENT
# ================================================================

print("\n" + "=" * 65)
print("PROJECT 5: INVENTORY MANAGEMENT")
print("=" * 65)

inventory = {

    "laptop": {
        "quantity": 10,
        "price": 800
    },

    "keyboard": {
        "quantity": 25,
        "price": 30
    },

    "mouse": {
        "quantity": 40,
        "price": 15
    }

}

# Display inventory.

for product, details in inventory.items():

    total_value = (
        details["quantity"] * details["price"]
    )

    print(
        f"{product}: "
        f"Quantity={details['quantity']}, "
        f"Price=${details['price']}, "
        f"Total=${total_value}"
    )

# Update stock.

inventory["laptop"]["quantity"] += 5

# Add a new product.

inventory["monitor"] = {
    "quantity": 12,
    "price": 150
}

print("\nUPDATED INVENTORY:")

for product, details in inventory.items():

    print(product, details)


# ================================================================
# SECTION 20 — ERROR HANDLING WITH DICTIONARIES
# ================================================================

print("\n" + "=" * 65)
print("SECTION 20: ERROR HANDLING")
print("=" * 65)

user_profile = {
    "username": "abdulsamad",
    "role": "student"
}

requested_key = "email"

# Safe lookup.

if requested_key in user_profile:

    print(user_profile[requested_key])

else:

    print("The requested information does not exist.")

# Using get().

email = user_profile.get("email", "No email registered")

print(email)


# ================================================================
# SECTION 21 — COMMON MISTAKES
# ================================================================

print("\n" + "=" * 65)
print("SECTION 21: COMMON MISTAKES")
print("=" * 65)

# MISTAKE 1:
# Using a list as a dictionary key.

# Incorrect:
# invalid = {[1, 2]: "value"}

# Lists are mutable and cannot be dictionary keys.

# Correct:
valid = {
    (1, 2): "value"
}

print("Tuple dictionary key:", valid)

# MISTAKE 2:
# Forgetting that set elements must be hashable.

# Incorrect:
# invalid_set = {[1, 2], [3, 4]}

# Correct:
valid_set = {
    (1, 2),
    (3, 4)
}

print("Set of tuples:", valid_set)

# MISTAKE 3:
# Confusing empty set and empty dictionary.

wrong_assumption = {}
correct_empty_set = set()

print("Empty dictionary:", wrong_assumption)
print("Empty set:", correct_empty_set)

# MISTAKE 4:
# Accessing missing dictionary keys without protection.

# Incorrect:
# print(user_profile["phone"])

# Correct:
print(user_profile.get("phone", "Unavailable"))


# ================================================================
# SECTION 22 — PERFORMANCE AND ENGINEERING NOTES
# ================================================================

print("\n" + "=" * 65)
print("SECTION 22: ENGINEERING NOTES")
print("=" * 65)

# Dictionaries:
#
# Average lookup: O(1)
# Average insertion: O(1)
# Average deletion: O(1)
#
# Sets:
#
# Average membership checking: O(1)
# Average insertion: O(1)
# Average deletion: O(1)
#
# These are average-case complexities, not guarantees.
#
# Dictionaries are useful for:
# - API responses
# - JSON data
# - Model configurations
# - Database records
# - Feature mappings
# - Counters
#
# Sets are useful for:
# - Removing duplicates
# - Membership checking
# - Finding common elements
# - Comparing datasets
# - Tracking unique identifiers


# ================================================================
# SECTION 23 — LESSON COMPLETION
# ================================================================

print("\n" + "=" * 65)
print("DAY 04 COMPLETED")
print("=" * 65)

print("""
TODAY'S SKILLS:

[✓] Dictionary creation
[✓] Dictionary access and modification
[✓] Dictionary methods
[✓] Nested dictionaries
[✓] Dictionary iteration
[✓] Dictionary comprehensions
[✓] Set creation
[✓] Set modification
[✓] Set operations
[✓] Data deduplication
[✓] Word frequency analysis
[✓] AI model performance tracking
[✓] Inventory management

NEXT LESSON:
DAY 05 — PYTHON FUNCTIONS AND MODULAR PROGRAMMING

Keep learning. Keep building.
""")
