# PYTHON DAY 07: DICTIONARIES AND SETS

## AI SYSTEMS ENGINEERING PROGRAMME

**Student:** Abdulsamad Mohamed Hussein  
**Module:** Month 01 - Python Programming  
**Lesson:** Day 07  
**Level:** Beginner to Intermediate  
**Topics:** Dictionaries, Sets, Data Management and Practical Applications

---

# 1. INTRODUCTION

Python provides several built-in data structures for organizing information.

Two important structures are:

- Dictionaries
- Sets

Dictionaries organize information using keys and values.

Sets store unique elements without duplicate values.

These structures are important in software engineering, data science, machine learning and artificial intelligence.

## Learning objectives

By the end of this lesson, you should be able to:

1. Explain dictionaries.
2. Create dictionaries.
3. Access dictionary values.
4. Add new dictionary entries.
5. Update existing entries.
6. Delete dictionary entries.
7. Use dictionary methods.
8. Iterate through dictionaries.
9. Create nested dictionaries.
10. Apply dictionary comprehension.
11. Explain Python sets.
12. Create and modify sets.
13. Perform set operations.
14. Remove duplicate records.
15. Build a small student database.
16. Represent AI configurations using dictionaries.

---

# 2. WHAT IS A PYTHON DICTIONARY?

A dictionary is a Python collection that stores information as key-value pairs.

General structure:

    dictionary = {
        "key": "value",
        "key2": "value2"
    }

Example:

    student = {
        "name": "Abdulsamad",
        "age": 20,
        "course": "Artificial Intelligence"
    }

Explanation:

- name is a key.
- Abdulsamad is its value.
- age is another key.
- 20 is its value.
- course is another key.
- Artificial Intelligence is its value.

A dictionary is mutable, meaning its contents can be changed after creation.

Dictionary keys must be unique and hashable.

Values can be strings, numbers, lists, sets, tuples or other dictionaries.

---

# 3. CREATING DICTIONARIES

Example 1:

    student = {
        "name": "Ali",
        "age": 21
    }

Example 2:

    employee = {
        "name": "Sara",
        "salary": 5000,
        "department": "Engineering"
    }

Example 3:

    empty_dictionary = {}

Example 4:

    empty_dictionary = dict()

Example 5:

    coordinates = {
        "x": 10,
        "y": 20,
        "z": 30
    }

You can create dictionaries with different kinds of values.

---

# 4. ACCESSING DICTIONARY VALUES

Use the key to access its corresponding value.

Example:

    student = {
        "name": "Abdulsamad",
        "age": 20
    }

    print(student["name"])
    print(student["age"])

Output:

    Abdulsamad
    20

Important:

Accessing a key that does not exist using square brackets raises a KeyError.

A safer approach is get().

    print(student.get("name"))
    print(student.get("grade"))

You can provide a default value:

    print(student.get("grade", "Not available"))

This prevents an error when the key is missing.

---

# 5. ADDING NEW DICTIONARY VALUES

You can add information using a new key.

Example:

    student = {
        "name": "Abdulsamad"
    }

    student["age"] = 20
    student["country"] = "Kenya"

    print(student)

Python creates the new entries automatically.

This is useful when building databases and collecting information.

---

# 6. UPDATING DICTIONARY VALUES

You can change an existing value.

    student = {
        "name": "Ali",
        "age": 20
    }

    student["age"] = 22

    print(student)

The age changes from 20 to 22.

You can also update multiple values using update().

    student.update({
        "age": 23,
        "course": "Machine Learning"
    })

This method is useful when updating records from external sources.

---

# 7. REMOVING DICTIONARY VALUES

Python provides several ways to remove dictionary entries.

## pop()

Removes a specific key and returns its value.

    student.pop("age")

## popitem()

Removes the most recently inserted key-value pair.

    student.popitem()

## del

Deletes a specified entry.

    del student["name"]

It can also delete the complete dictionary variable.

## clear()

Removes every entry.

    student.clear()

Choose the method based on what you want to remove.

---

# 8. IMPORTANT DICTIONARY METHODS

| Method | Purpose |
|---|---|
| keys() | Returns dictionary keys |
| values() | Returns dictionary values |
| items() | Returns key-value pairs |
| get() | Safely retrieves a value |
| update() | Adds or updates entries |
| pop() | Removes a specified key |
| popitem() | Removes the last inserted entry |
| clear() | Removes all entries |
| copy() | Creates a shallow copy |
| setdefault() | Retrieves a key or inserts a default |

Example:

    student = {
        "name": "Abdulsamad",
        "age": 20
    }

    print(student.keys())
    print(student.values())
    print(student.items())

---

# 9. LOOPING THROUGH DICTIONARIES

Loops allow us to process dictionary information automatically.

## Loop through keys

    for key in student:
        print(key)

## Loop through values

    for value in student.values():
        print(value)

## Loop through key-value pairs

    for key, value in student.items():
        print(key, value)

This is especially useful when processing hundreds or thousands of records.

---

# 10. NESTED DICTIONARIES

A nested dictionary is a dictionary inside another dictionary.

Example:

    students = {
        "001": {
            "name": "Ali",
            "score": 90
        },
        "002": {
            "name": "Sara",
            "score": 95
        }
    }

Accessing nested information:

    print(students["001"]["name"])

Output:

    Ali

Nested dictionaries are useful for representing:

- Student databases
- Employee records
- Customer information
- Product catalogues
- API responses
- AI model configurations

---

# 11. DICTIONARY COMPREHENSION

Dictionary comprehension provides a compact way to create dictionaries.

Example:

    numbers = [1, 2, 3, 4, 5]

    squares = {
        number: number ** 2
        for number in numbers
    }

Output:

    {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}

With a condition:

    even_numbers = {
        number: number
        for number in numbers
        if number % 2 == 0
    }

This produces a dictionary containing only even numbers.

---

# 12. WHAT IS A PYTHON SET?

A set is a collection that stores unique elements.

Example:

    languages = {
        "Python",
        "Java",
        "C++",
        "Python"
    }

The repeated Python entry appears only once.

Important properties:

- Sets contain unique elements.
- Sets are mutable.
- Sets are unordered.
- Sets do not support indexing.
- Set elements must be hashable.
- Sets are useful for membership testing and mathematical operations.

An empty set is created using:

    my_set = set()

Do not use {} for an empty set because that creates an empty dictionary.

---

# 13. ADDING SET ELEMENTS

Use add() to add one element.

    languages = {"Python", "Java"}

    languages.add("C++")

Use update() to add multiple elements.

    languages.update(["SQL", "JavaScript"])

A set automatically avoids duplicates.

---

# 14. REMOVING SET ELEMENTS

Python offers different removal methods.

## remove()

    languages.remove("Java")

Raises KeyError if the element does not exist.

## discard()

    languages.discard("Ruby")

Does not raise an error if the element is missing.

## pop()

Removes and returns an arbitrary element.

## clear()

Removes all elements.

---

# 15. SET UNION

Union combines all unique elements from two sets.

Mathematical symbol: U

Python method:

    set_a.union(set_b)

Operator:

    set_a | set_b

Example:

    python_students = {"Ali", "Sara"}
    ml_students = {"Sara", "John"}

    all_students = python_students | ml_students

Result:

    {"Ali", "Sara", "John"}

The common student is not duplicated.

---

# 16. SET INTERSECTION

Intersection finds elements that exist in both sets.

Mathematical symbol: ∩

Python method:

    set_a.intersection(set_b)

Operator:

    set_a & set_b

Example:

    set_a = {1, 2, 3, 4}
    set_b = {3, 4, 5, 6}

    print(set_a & set_b)

Result:

    {3, 4}

This is useful when finding common records or shared interests.

---

# 17. SET DIFFERENCE

Difference finds elements that exist in the first set but not the second.

Python method:

    set_a.difference(set_b)

Operator:

    set_a - set_b

Example:

    set_a = {1, 2, 3, 4}
    set_b = {3, 4, 5}

    print(set_a - set_b)

Result:

    {1, 2}

The operation is directional.

The result of A - B may be different from B - A.

---

# 18. SYMMETRIC DIFFERENCE

Symmetric difference returns elements found in either set but not both.

Python method:

    set_a.symmetric_difference(set_b)

Operator:

    set_a ^ set_b

Example:

    set_a = {1, 2, 3}
    set_b = {3, 4, 5}

    print(set_a ^ set_b)

Result:

    {1, 2, 4, 5}

---

# 19. SET RELATIONSHIPS

Python supports several useful relationships.

## Subset

Checks whether every element in one set exists in another.

    set_a.issubset(set_b)

## Superset

Checks whether a set contains every element of another set.

    set_a.issuperset(set_b)

## Disjoint

Checks whether two sets have no common elements.

    set_a.isdisjoint(set_b)

These operations are useful when comparing datasets.

---

# 20. REMOVING DUPLICATES FROM DATA

Duplicates are common in real-world datasets.

Example:

    names = [
        "Ali",
        "Sara",
        "Ali",
        "John",
        "Sara"
    ]

    unique_names = set(names)

This removes duplicates.

However, sets do not preserve the original list order.

If you need to preserve order:

    unique_names = list(dict.fromkeys(names))

This approach removes duplicates while retaining the first occurrence of each item.

---

# 21. PRACTICAL APPLICATION: STUDENT DATABASE

A student database can use dictionaries to store records.

Example:

    database = {
        "001": {
            "name": "Ali",
            "score": 90
        },
        "002": {
            "name": "Sara",
            "score": 95
        }
    }

Possible operations:

1. Add students.
2. Search students.
3. Update student scores.
4. Delete students.
5. Display all records.
6. Calculate average scores.

This small project introduces the fundamentals of data management.

---

# 22. DICTIONARIES IN ARTIFICIAL INTELLIGENCE

Dictionaries are widely used when developing AI applications.

Example: model configuration.

    model_config = {
        "model_name": "ImageClassifier",
        "learning_rate": 0.001,
        "epochs": 20,
        "optimizer": "Adam",
        "input_size": (224, 224)
    }

Explanation:

- model_name identifies the model.
- learning_rate controls the optimizer's step size.
- epochs represents training passes through the dataset.
- optimizer specifies the optimization algorithm.
- input_size represents expected image dimensions.

This is a simplified configuration example, not a complete training implementation.

Dictionaries also help represent:

- API request data
- JSON responses
- Dataset metadata
- Model settings
- Classification results
- Application configurations

---

# 23. SETS IN DATA SCIENCE

Sets are useful in data processing.

Applications include:

1. Finding unique categories.
2. Removing duplicate identifiers.
3. Comparing datasets.
4. Finding common features.
5. Checking category membership.
6. Comparing user preferences.

Example:

    dataset_categories = {
        "cat",
        "dog",
        "bird",
        "cat"
    }

    print(len(dataset_categories))

The number of unique categories is three.

---

# 24. DICTIONARIES AND JSON

JSON is a common data format used in web applications and AI APIs.

Python dictionaries can represent JSON objects.

Example:

    user = {
        "name": "Abdulsamad",
        "skills": [
            "Python",
            "Machine Learning"
        ],
        "active": True
    }

Using the json module:

    import json

    json_text = json.dumps(user, indent=4)

    print(json_text)

To convert JSON text back to a Python dictionary:

    restored_data = json.loads(json_text)

This is important when building applications that communicate with external services.

---

# 25. COMMON MISTAKES

## Mistake 1: Accessing a missing key

    print(student["missing"])

This raises KeyError.

Use get() when an absent key is expected.

## Mistake 2: Using duplicate dictionary keys

    data = {
        "name": "Ali",
        "name": "Sara"
    }

The later value replaces the earlier value.

## Mistake 3: Using {} for an empty set

    wrong = {}

This creates a dictionary.

Correct:

    correct = set()

## Mistake 4: Assuming sets have an order

Sets do not provide positional indexing.

## Mistake 5: Modifying a set while iterating over it

Changing a set during iteration can cause a runtime error.

Create a separate result or iterate over a copy.

## Mistake 6: Assuming copy() creates a deep copy

Dictionary copy() creates a shallow copy.

Nested mutable objects may still be shared.

---

# 26. PRACTICAL EXERCISES

Complete these exercises independently.

## Beginner exercises

1. Create a dictionary containing your personal learning information.
2. Store five programming languages in a dictionary.
3. Print all dictionary keys.
4. Print all dictionary values.
5. Add a new subject to your dictionary.
6. Change the value of an existing key.
7. Delete one dictionary entry.
8. Create an empty dictionary and populate it.

## Intermediate exercises

9. Create a nested dictionary containing five students.
10. Calculate the average score of five students.
11. Identify the student with the highest score.
12. Use dictionary comprehension to create square numbers.
13. Create two sets of programming languages.
14. Find their union.
15. Find their intersection.
16. Find their difference.
17. Remove duplicates from a list of 30 names.
18. Build an inventory management dictionary.

## Advanced practice

19. Create a student database with add, search and delete operations.
20. Create a simple product inventory system.
21. Create an AI model configuration dictionary.
22. Create a data validation function.
23. Store image classification results in a dictionary.
24. Compare two datasets using set operations.
25. Convert a dictionary into JSON.
26. Read JSON text and convert it into a Python dictionary.

---

# 27. MINI PROJECT: AI DATA MANAGEMENT SYSTEM

Build a small system that stores information about image classification experiments.

Each experiment should contain:

- Experiment ID
- Model name
- Dataset name
- Accuracy
- Number of training epochs
- Optimizer
- Image classes

Example structure:

    experiments = {
        "EXP001": {
            "model": "CNN",
            "dataset": "ImageDataset",
            "accuracy": 0.94,
            "epochs": 20,
            "optimizer": "Adam",
            "classes": {"cat", "dog", "bird"}
        }
    }

Your tasks:

1. Add a new experiment.
2. Search for an experiment.
3. Update experiment accuracy.
4. Compare experiment classes.
5. Find unique dataset classes.
6. Display every experiment.
7. Calculate average experiment accuracy.

This project connects Python fundamentals to your future computer vision studies.

---

# 28. DAY 07 KNOWLEDGE TEST

Answer these questions without looking at the notes.

1. What is a dictionary?
2. What is a key-value pair?
3. Can a dictionary be modified?
4. What happens when a key is missing?
5. What is the purpose of get()?
6. What does update() do?
7. What is a nested dictionary?
8. What is dictionary comprehension?
9. What is a set?
10. Why do sets remove duplicates?
11. What is union?
12. What is intersection?
13. What is difference?
14. What is symmetric difference?
15. What is the difference between a list and a set?
16. Why are dictionaries useful in AI?
17. How can dictionaries represent JSON?
18. How can sets help clean datasets?

---

# 29. DAY 07 SUMMARY

Today we studied two important Python data structures.

### Dictionaries

- Store key-value pairs.
- Support adding and updating.
- Support deleting records.
- Allow nested data structures.
- Support efficient key-based lookup.
- Help organize structured information.

### Sets

- Store unique elements.
- Remove duplicate values.
- Support union.
- Support intersection.
- Support difference.
- Help compare and clean datasets.

### Connection to future engineering

These structures will become useful when we study:

- NumPy
- Pandas
- Machine Learning
- Deep Learning
- PyTorch
- Computer Vision
- REST APIs
- Large Language Models

---

# 30. DAILY ENGINEERING PHILOSOPHY

Learning programming is not about memorizing every command.

It is about understanding problems and developing solutions.

My learning process:

    LEARN
       |
    UNDERSTAND
       |
    IMPLEMENT
       |
    EXPERIMENT
       |
    DEBUG
       |
    BUILD
       |
    DOCUMENT
       |
    IMPROVE

My objective is to become an AI Systems Engineer capable of building intelligent systems from fundamental programming concepts to production applications.

**DAY 07: COMPLETE THE EXERCISES BEFORE MOVING TO DAY 08.**

Learn deeply. Build consistently. Improve endlessly.

Author: Abdulsamad Mohamed Hussein
