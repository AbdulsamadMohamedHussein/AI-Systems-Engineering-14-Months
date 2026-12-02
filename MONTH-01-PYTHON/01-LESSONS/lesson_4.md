
# AI SYSTEMS ENGINEERING — 14-MONTH PROGRAMME

## MONTH 01: PROGRAMMING FOUNDATIONS

# LESSON 04 — PYTHON DICTIONARIES AND SETS

**Student:** Abdulsamad Mohamed Hussein  
**Lesson:** 04  
**Module:** Programming Foundations  
**Level:** Intermediate Foundations  
**Estimated Duration:** 4–5 Hours  
**Language:** Python  
**Date:** 3 December 2026  

---

# 1. LESSON OVERVIEW

Today's lesson introduces two important Python data structures:

1. Dictionaries
2. Sets

These structures allow programmers to organize, retrieve, update, compare, and process information efficiently.

Dictionaries organize data using key-value pairs, while sets organize unique elements without duplicates.

Both are widely used in professional software development, data science, machine learning, artificial intelligence, and backend engineering.

### Why this lesson matters

An AI engineer regularly works with structured information.

Examples include:

- User information from an API.
- Machine learning model configurations.
- Dataset records.
- Model performance measurements.
- Unique identifiers.
- Feature mappings.
- Database records.
- Duplicate detection.

Understanding dictionaries and sets provides an important foundation for working with these systems.

---

# 2. LEARNING OBJECTIVES

By the end of this lesson, I should be able to:

1. Explain what dictionaries and sets are.
2. Create dictionaries using key-value pairs.
3. Retrieve dictionary values using keys.
4. Add, modify, and remove dictionary entries.
5. Use important dictionary methods.
6. Iterate through dictionaries.
7. Create and manipulate nested dictionaries.
8. Use dictionary comprehensions.
9. Create sets and understand uniqueness.
10. Add and remove set elements.
11. Perform union, intersection, difference, and symmetric difference.
12. Compare sets.
13. Convert between lists, dictionaries, and sets.
14. Apply dictionaries and sets to practical engineering problems.

---

# 3. PART ONE — PYTHON DICTIONARIES

## 3.1 What is a dictionary?

A dictionary is a Python data structure that stores information in key-value pairs.

Each entry contains:

- A key: identifies the information.
- A value: stores the information.

Example:

```python
student = {
    "name": "Abdulsamad",
    "age": 22,
    "department": "Artificial Intelligence"
}
```

Here:

| Key | Value |
|---|---|
| name | Abdulsamad |
| age | 22 |
| department | Artificial Intelligence |

A dictionary is useful when information has meaningful labels.

Instead of remembering that the first value represents a name and the second represents an age, we can access them directly using their keys.

## 3.2 Characteristics of dictionaries

1. Dictionaries store key-value pairs.
2. Dictionary keys must be unique.
3. Values may be duplicated.
4. Dictionaries are mutable.
5. Dictionaries preserve insertion order.
6. Keys must be hashable.
7. Values can contain different data types.

## 3.3 Creating dictionaries

```python
person = {
    "name": "David",
    "age": 25,
    "city": "London"
}
```

An empty dictionary:

```python
person = {}
```

Another method:

```python
person = dict()
```

## 3.4 Accessing dictionary values

Using square brackets:

```python
person = {
    "name": "David",
    "age": 25
}

print(person["name"])
```

Output:

```text
David
```

Using get():

```python
print(person.get("age"))
```

Output:

```text
25
```

### Important difference

```python
person["email"]
```

Produces a KeyError if the key does not exist.

However:

```python
person.get("email")
```

Returns None if the key does not exist.

We can also provide a default:

```python
print(person.get("email", "Not provided"))
```

## 3.5 Adding dictionary entries

```python
person["email"] = "example@gmail.com"

person["country"] = "Pakistan"
```

A new key-value pair is added when the key does not exist.

## 3.6 Modifying dictionary entries

```python
person["age"] = 26
```

This updates the existing age.

We can also update multiple entries:

```python
person.update({
    "age": 27,
    "city": "Singapore"
})
```

## 3.7 Removing dictionary entries

Python provides several methods.

### pop()

```python
person.pop("age")
```

Removes the specified key and returns its value.

### popitem()

```python
person.popitem()
```

Removes and returns the last inserted key-value pair.

### del

```python
del person["name"]
```

Deletes a specific entry.

### clear()

```python
person.clear()
```

Removes all entries.

---

# 4. IMPORTANT DICTIONARY METHODS

| Method | Purpose |
|---|---|
| keys() | Returns dictionary keys |
| values() | Returns dictionary values |
| items() | Returns key-value pairs |
| get() | Safely retrieves a value |
| update() | Adds or updates entries |
| pop() | Removes a specified entry |
| popitem() | Removes the last entry |
| clear() | Removes all entries |
| copy() | Creates a shallow copy |
| setdefault() | Returns a value or inserts a default |
| fromkeys() | Creates a dictionary from keys |

Example:

```python
student = {
    "name": "Ali",
    "age": 21,
    "score": 90
}

print(student.keys())
print(student.values())
print(student.items())
```

---

# 5. LOOPING THROUGH DICTIONARIES

Dictionaries can be processed using loops.

### Loop through keys

```python
student = {
    "name": "Ali",
    "age": 21,
    "score": 90
}

for key in student:
    print(key)
```

### Loop through values

```python
for value in student.values():
    print(value)
```

### Loop through keys and values

```python
for key, value in student.items():
    print(key, value)
```

This is especially useful when processing structured datasets.

---

# 6. NESTED DICTIONARIES

A nested dictionary is a dictionary containing another dictionary.

Example:

```python
students = {

    "student_001": {
        "name": "Ali",
        "age": 21,
        "score": 85
    },

    "student_002": {
        "name": "Sarah",
        "age": 22,
        "score": 95
    }

}
```

Accessing nested information:

```python
print(students["student_001"]["name"])
```

Output:

```text
Ali
```

Updating nested information:

```python
students["student_001"]["score"] = 90
```

### Engineering application

Nested dictionaries are particularly useful when working with:

- JSON responses.
- REST APIs.
- User profiles.
- Database records.
- AI model configurations.
- Structured datasets.

---

# 7. DICTIONARY COMPREHENSIONS

Dictionary comprehensions allow us to create dictionaries using compact expressions.

Example:

```python
numbers = [1, 2, 3, 4, 5]

squares = {
    number: number ** 2
    for number in numbers
}

print(squares)
```

Output:

```text
{
    1: 1,
    2: 4,
    3: 9,
    4: 16,
    5: 25
}
```

### Filtering

```python
scores = {
    "Ali": 85,
    "Sarah": 95,
    "John": 60
}

passed = {
    name: score
    for name, score in scores.items()
    if score >= 70
}
```

This creates a dictionary containing only students who passed.

---

# 8. PART TWO — PYTHON SETS

## 8.1 What is a set?

A set is a collection of unique elements.

Unlike lists, sets do not allow duplicate elements.

Example:

```python
numbers = {1, 2, 3, 4, 5}
```

Duplicate values are automatically removed:

```python
numbers = {1, 2, 2, 3, 3, 4}

print(numbers)
```

The resulting set contains only unique elements.

## 8.2 Characteristics of sets

1. Sets contain unique elements.
2. Sets are unordered.
3. Sets are mutable.
4. Set elements must be hashable.
5. Sets support mathematical operations.
6. Sets are useful for membership checking and deduplication.

## 8.3 Creating sets

```python
languages = {"Python", "Java", "C++"}
```

Creating an empty set:

```python
languages = set()
```

**Important:** `{}` creates an empty dictionary, not an empty set.

---

# 9. ADDING AND REMOVING SET ELEMENTS

### add()

Adds one element.

```python
languages.add("Python")
```

### update()

Adds multiple elements.

```python
languages.update(["Java", "C++", "JavaScript"])
```

### remove()

Removes an element.

```python
languages.remove("Java")
```

Raises KeyError if the element is missing.

### discard()

Removes an element without raising KeyError if it is missing.

```python
languages.discard("Ruby")
```

### pop()

Removes and returns an arbitrary element.

```python
languages.pop()
```

### clear()

Removes all elements.

```python
languages.clear()
```

---

# 10. MATHEMATICAL SET OPERATIONS

This is one of the most important parts of the lesson.

Consider two groups:

```python
python_students = {"Ali", "Sarah", "John"}

ml_students = {"Sarah", "John", "David"}
```

## 10.1 Union

Union combines all unique elements.

Mathematical symbol: ∪

```python
result = python_students | ml_students
```

Result:

```text
{"Ali", "Sarah", "John", "David"}
```

## 10.2 Intersection

Intersection finds common elements.

Mathematical symbol: ∩

```python
result = python_students & ml_students
```

Result:

```text
{"Sarah", "John"}
```

## 10.3 Difference

Difference finds elements in the first set that are not in the second.

Mathematical symbol: −

```python
result = python_students - ml_students
```

Result:

```text
{"Ali"}
```

## 10.4 Symmetric Difference

Returns elements that appear in either set but not both.

Mathematical symbol: △

```python
result = python_students ^ ml_students
```

Result:

```text
{"Ali", "David"}
```

## 10.5 Set comparison methods

| Method | Meaning |
|---|---|
| issubset() | Checks whether one set is contained in another |
| issuperset() | Checks whether one set contains another |
| isdisjoint() | Checks whether two sets have no common elements |

---

# 11. CONVERTING BETWEEN DATA STRUCTURES

Python allows us to convert between lists, sets, and dictionaries.

### List to set

```python
names = ["Ali", "Sarah", "Ali"]

unique_names = set(names)
```

This removes duplicates.

### Set to list

```python
names_list = list(unique_names)
```

Remember that the resulting order is not guaranteed.

### Dictionary keys to list

```python
student = {
    "name": "Ali",
    "age": 21
}

keys = list(student.keys())
```

---

# 12. PRACTICAL ENGINEERING APPLICATIONS

## Project 1: Student Record Management

Create a dictionary containing multiple student records.

Each student should have:

- Student ID.
- Name.
- Python score.
- Mathematics score.

Calculate the average and classify performance.

## Project 2: AI Model Performance Tracker

Create a nested dictionary containing:

- Model name.
- Accuracy.
- Precision.
- Recall.

Identify the model with the highest accuracy.

**Important:** Accuracy alone is not sufficient for evaluating every machine learning model. Precision, recall, and other metrics may also be important depending on the task.

## Project 3: Dataset Deduplication

Imagine a dataset containing repeated email addresses.

Use sets to:

1. Identify unique email addresses.
2. Remove duplicates.
3. Count the original records.
4. Count unique records.
5. Calculate how many duplicates were removed.

## Project 4: Word Frequency Counter

Use a dictionary to count how many times each word appears in a text.

This introduces a basic concept used in:

- Natural Language Processing.
- Text analysis.
- Search engines.
- Document processing.
- Language modelling.

## Project 5: Inventory Management

Create an inventory dictionary containing product names, quantities, and prices.

Calculate the total inventory value.

Update stock quantities and add new products.

---

# 13. TIME COMPLEXITY AND PERFORMANCE

Understanding performance is important when developing systems that process large amounts of information.

Average-case complexity:

| Operation | Dictionary | Set |
|---|---|---|
| Lookup / membership | O(1) | O(1) |
| Insertion | O(1) | O(1) |
| Deletion | O(1) | O(1) |

These are average-case expectations.

Worst-case performance can be different.

### When should I use each?

| Situation | Recommended structure |
|---|---|
| Store a student's name and score | Dictionary |
| Store API response data | Dictionary |
| Store model configurations | Dictionary |
| Remove duplicate records | Set |
| Find common elements | Set |
| Check whether an identifier exists | Set |
| Count word occurrences | Dictionary |
| Map feature names to values | Dictionary |

---

# 14. COMMON PROGRAMMING MISTAKES

### Mistake 1: Accessing missing keys

Incorrect:

```python
student["email"]
```

Safer:

```python
student.get("email", "Not available")
```

### Mistake 2: Confusing empty sets and dictionaries

Incorrect assumption:

```python
empty = {}
```

Correct empty set:

```python
empty = set()
```

### Mistake 3: Expecting sets to preserve order

Sets are unordered. Do not rely on their iteration order.

### Mistake 4: Using mutable objects as keys

Lists cannot be dictionary keys.

Incorrect:

```python
data = {[1, 2]: "value"}
```

Correct:

```python
data = {(1, 2): "value"}
```

### Mistake 5: Forgetting that sets remove duplicates

If repeated occurrences matter, preserve the original list or use a frequency dictionary.

---

# 15. EXERCISES

Complete these exercises independently before checking your solutions.

## Exercise 1 — Personal Profile

Create a dictionary containing:

- Name.
- Age.
- Country.
- University.
- Department.
- Email.

Print each value separately.

## Exercise 2 — Dictionary Modification

Create a dictionary containing five programming languages and their difficulty levels.

Then:

1. Add two languages.
2. Modify one difficulty level.
3. Remove one language.
4. Display all remaining entries.

## Exercise 3 — Student Performance

Create a dictionary containing five students and their examination scores.

Calculate:

- Highest score.
- Lowest score.
- Average score.
- Number of students who passed.

Assume a passing score of 50.

## Exercise 4 — Nested Dictionary

Create a dictionary containing three AI models.

Each model should have:

- Accuracy.
- Precision.
- Recall.
- Training time.

Display the information for each model.

## Exercise 5 — Set Operations

Create two sets:

```python
group_a = {"Python", "Java", "C++", "SQL"}

group_b = {"Python", "JavaScript", "SQL", "Go"}
```

Find:

1. Union.
2. Intersection.
3. Difference.
4. Symmetric difference.

## Exercise 6 — Duplicate Detection

Given:

```python
emails = [
    "a@gmail.com",
    "b@gmail.com",
    "a@gmail.com",
    "c@gmail.com",
    "b@gmail.com",
    "d@gmail.com"
]
```

Find the unique emails and count the duplicates.

## Exercise 7 — Word Frequency

Write a program that counts the frequency of every word in a paragraph.

Your program should:

1. Convert text to lowercase.
2. Split it into words.
3. Count each word.
4. Display the frequency of each word.
5. Identify the most frequent word.

## Exercise 8 — AI Model Selection

Create a dictionary containing five machine learning models and their accuracy scores.

Identify:

- The highest-performing model.
- The lowest-performing model.
- The average accuracy.

Explain why accuracy alone might not be sufficient to select a model.

---

# 16. MINI PROJECT — AI MODEL REGISTRY

**Project title:** Simple AI Model Registry

Build a small system that stores information about machine learning models.

Each model must contain:

- Model ID.
- Model name.
- Model type.
- Accuracy.
- Version.
- Status.

Example structure:

```python
models = {

    "AI001": {
        "name": "Random Forest",
        "type": "Classification",
        "accuracy": 0.92,
        "version": "1.0",
        "status": "Active"
    },

    "AI002": {
        "name": "Neural Network",
        "type": "Deep Learning",
        "accuracy": 0.96,
        "version": "2.0",
        "status": "Active"
    }

}
```

### Required functionality

1. Register a new model.
2. Display all registered models.
3. Search for a model using its ID.
4. Update a model's accuracy.
5. Remove a model.
6. Identify the highest-accuracy model.
7. Display all active models.

### Engineering objective

Understand how structured data can be organized and manipulated in a basic AI application.

This project is a simplified learning exercise, not a production model registry.

---

# 17. ASSESSMENT

Before moving to Day 05, I should be able to answer these questions without relying on notes.

1. What is a dictionary?
2. What is a key-value pair?
3. Can a dictionary contain duplicate keys?
4. What is the difference between get() and square-bracket access?
5. What is the difference between pop() and popitem()?
6. What is a nested dictionary?
7. What is dictionary comprehension?
8. What is a set?
9. Why do sets remove duplicates?
10. What is the difference between union and intersection?
11. What does symmetric difference mean?
12. What is the difference between remove() and discard()?
13. Why are sets useful for membership checking?
14. What is the average-case lookup complexity of a dictionary?
15. Give three applications of dictionaries in AI engineering.

### Practical assessment

Complete the AI Model Registry project without copying the example implementation.

---

# 18. LESSON COMPLETION CHECKLIST

- [ ] Understand dictionary structure.
- [ ] Create dictionaries.
- [ ] Retrieve values.
- [ ] Add and modify entries.
- [ ] Delete dictionary entries.
- [ ] Understand dictionary methods.
- [ ] Iterate through dictionaries.
- [ ] Create nested dictionaries.
- [ ] Use dictionary comprehensions.
- [ ] Create sets.
- [ ] Add and remove set elements.
- [ ] Perform set operations.
- [ ] Compare sets.
- [ ] Remove duplicate records.
- [ ] Complete practical projects.
- [ ] Complete exercises.
- [ ] Complete AI Model Registry.
- [ ] Complete assessment.

---

# 19. KEY TAKEAWAYS

Dictionaries and sets are essential Python data structures.

Dictionaries organize information using meaningful keys and corresponding values.

Sets maintain unique elements and provide efficient membership checking and mathematical comparisons.

Both structures are important foundations for working with structured data, APIs, databases, and machine learning applications.

The goal is not simply to memorize Python syntax. It is to understand when and why to use each data structure in real engineering problems.

---

# 20. NEXT LESSON — DAY 05

## PYTHON FUNCTIONS AND MODULAR PROGRAMMING

Upcoming topics:

1. What are functions?
2. Defining functions with def.
3. Parameters and arguments.
4. Return values.
5. Positional and keyword arguments.
6. Default parameters.
7. *args and **kwargs.
8. Variable scope.
9. Lambda functions.
10. Recursive functions.
11. Modular programming.
12. Reusable engineering code.

**Day 05 objective:** Learn how to transform repeated code into reusable, organized, and maintainable functions.

---

**LESSON 04 — DICTIONARIES AND SETS**

*Learn deeply. Build consistently. Improve endlessly.*

**AI Systems Engineering — 14-Month Professional Development Programme**
