
# MONTH 01 — LESSON 01
# Python Fundamentals for AI Systems Engineering

**Programme:** 14-Month AI Systems Engineering  
**Module:** Programming Foundations  
**Lesson:** 01  
**Level:** Beginner to Intermediate Foundations  
**Estimated Duration:** 3–4 Hours  
**Primary Language:** Python

---

# 1. LESSON OVERVIEW

This lesson establishes the programming foundations required for the
remaining stages of the AI Systems Engineering programme.

Python is the primary programming language used throughout this
programme because it provides a practical ecosystem for:

- Data engineering.
- Machine learning.
- Deep learning.
- Artificial intelligence.
- Large language models.
- Retrieval-Augmented Generation (RAG).
- AI agents and automation.
- Backend application development.
- Production AI systems.

The purpose of this lesson is to understand Python fundamentals
and learn how to write, execute and organise basic programs.

The lesson progresses from programming concepts to variables,
data types, operators, strings, lists and tuples.

# 2. LEARNING OBJECTIVES

By the end of this lesson, I should be able to:

1. Explain what computer programming is.
2. Explain what Python is and why it is used in AI engineering.
3. Understand how the Python interpreter executes programs.
4. Write and execute basic Python instructions.
5. Understand Python syntax, comments and indentation.
6. Create variables using appropriate naming conventions.
7. Identify and use fundamental Python data types.
8. Convert values between data types.
9. Collect user information using input().
10. Display information using print().
11. Perform mathematical operations.
12. Use comparison and logical operators.
13. Manipulate strings.
14. Create and manipulate lists.
15. Understand tuples and their immutability.
16. Organise structured information for future AI applications.
17. Identify and correct common Python errors.

# 3. INTRODUCTION TO COMPUTER PROGRAMMING

## 3.1 What is programming?

Computer programming is the process of writing instructions that
tell a computer how to perform specific tasks.

A computer executes instructions provided through software.

Examples of programming applications include:

- Calculating examination results.
- Managing student records.
- Processing financial transactions.
- Analysing datasets.
- Automating repetitive tasks.
- Training machine learning models.
- Developing intelligent applications.

Programming requires logical thinking, problem-solving and
an understanding of how computers process information.

## 3.2 What is Python?

Python is a high-level, general-purpose programming language.

It is designed to be relatively readable and supports several
programming paradigms, including procedural, object-oriented
and functional programming.

Python is widely used in scientific computing, data science,
automation, web development and artificial intelligence.

## 3.3 Why Python for AI Systems Engineering?

Python has a large ecosystem of libraries and frameworks
that simplify AI development.

Important technologies we will study include:

| Technology | Application |
|---|---|
| NumPy | Numerical computing |
| Pandas | Data processing and analysis |
| Matplotlib | Data visualisation |
| Scikit-learn | Machine learning |
| PyTorch | Deep learning |
| Hugging Face | Transformers and AI models |
| FastAPI | Backend API development |
| LangChain | LLM application development |
| LangGraph | Stateful AI workflows |
| OpenAI API | Language model integration |

Python will connect different components of our AI applications.

For example:

User Interface
       |
       v
Python Backend
       |
       v
AI Model API
       |
       v
Database / Knowledge Retrieval
       |
       v
Response to User

Python is not itself an AI model. It is the programming
language used to build applications and integrate AI technologies.

# 4. PYTHON EXECUTION ENVIRONMENT

## 4.1 Python interpreter

The Python interpreter executes Python instructions.

The general workflow is:

1. Write source code.
2. Save the program in a .py file.
3. Execute the file using Python.
4. Observe the output.
5. Debug errors when necessary.

## 4.2 Development environment

Our primary development environment is Visual Studio Code.

Tools:

- Python interpreter.
- Visual Studio Code.
- PowerShell terminal.
- Python extensions for VS Code.

## 4.3 Running Python

Check installation:

    python --version

Run a file:

    python lesson_1.py

On Windows, the Python launcher can also be used:

    py lesson_1.py

# 5. PYTHON SYNTAX AND COMMENTS

## 5.1 Syntax

Syntax refers to the rules governing how Python instructions
must be written.

Example:

    print("Hello World")

The print() function displays information.

## 5.2 Comments

Comments explain code and are ignored by the Python interpreter.

Single-line comment:

    # This is a comment

Comments improve readability and maintainability.

Triple-quoted strings are commonly used as documentation strings
(docstrings), especially for modules, classes and functions.

## 5.3 Indentation

Indentation means spaces at the beginning of a code line.

Python uses indentation to define code blocks.

Four spaces are the standard convention.

Incorrect indentation can cause IndentationError.

# 6. VARIABLES

## 6.1 Definition

A variable is a name that refers to a value.

Example:

    student_name = "Ahmad"
    age = 27
    score = 95

Variables allow programs to store and reuse information.

## 6.2 Assignment operator

The = operator assigns a value to a variable.

Example:

    age = 25

This assigns the integer 25 to age.

The == operator is different. It compares two values.

Example:

    age == 25

This evaluates whether age equals 25.

## 6.3 Naming conventions

Recommended:

    student_name
    total_marks
    average_score
    model_accuracy

Avoid:

    student name
    2students
    total-marks

Python is case-sensitive.

Student and student are different variable names.

## 6.4 Descriptive variables

Use meaningful names instead of unclear abbreviations.

Preferred:

    product_price = 100
    quantity = 5
    total_cost = product_price * quantity

Descriptive variable names make code easier to understand.

# 7. PYTHON DATA TYPES

A data type identifies the type of information stored
in a variable.

## 7.1 String (str)

Strings represent text.

Example:

    name = "Ahmad"
    country = "Pakistan"

Strings use single or double quotation marks.

## 7.2 Integer (int)

Integers represent whole numbers.

Example:

    age = 27
    students = 100

## 7.3 Float (float)

Floats represent decimal numbers.

Example:

    temperature = 36.5
    average = 88.75

## 7.4 Boolean (bool)

Boolean values represent logical truth.

Possible values:

    True
    False

Examples:

    is_registered = True
    has_paid = False

## 7.5 List (list)

Lists store ordered collections of elements.

Example:

    subjects = ["Python", "Mathematics", "AI"]

Lists are mutable, meaning their elements can be changed.

Detailed list operations are covered in Section 11.

## 7.6 Tuple (tuple)

Tuples store ordered collections of elements.

Example:

    coordinates = (10, 20)

Tuples are immutable, meaning their elements cannot be
reassigned after creation.

Detailed tuple operations are covered in Section 12.

## 7.7 Dictionary (dict)

Dictionaries store information as key-value pairs.

Example:

    student = {
        "name": "Ahmad",
        "age": 27
    }

Dictionaries are important when working with structured
data and JSON-based APIs.

## 7.8 Set (set)

Sets store unique elements.

Example:

    numbers = {1, 2, 3, 4}

Duplicate values are removed.

## 7.9 Checking data types

Use:

    type(variable)

Examples:

    type("Ahmad")
    type(27)
    type(27.5)
    type(True)

# 8. TYPE CONVERSION

Type conversion changes a value from one data type to another.

Important conversion functions:

| Function | Purpose |
|---|---|
| int() | Convert to integer |
| float() | Convert to float |
| str() | Convert to string |
| bool() | Convert to Boolean |
| list() | Convert an iterable to a list |
| tuple() | Convert an iterable to a tuple |

Example:

    age = "25"
    age = int(age)

Invalid conversions can produce ValueError or TypeError,
depending on the operation.

# 9. INPUT AND OUTPUT

## 9.1 Output

The print() function displays information.

Example:

    print("Hello Python")

## 9.2 Input

The input() function receives information from a user.

Example:

    name = input("Enter your name: ")

Important:

input() returns a string by default.

## 9.3 Numerical input

To perform calculations, convert numerical input.

Integer:

    age = int(input("Enter age: "))

Decimal:

    price = float(input("Enter price: "))

## 9.4 Formatted strings

F-strings insert variable values into text.

Example:

    name = "Ahmad"
    print(f"My name is {name}")

F-strings are useful when generating reports,
application messages and formatted AI responses.

# 10. PYTHON OPERATORS

## 10.1 Arithmetic operators

| Operator | Operation |
|---|---|
| + | Addition |
| - | Subtraction |
| * | Multiplication |
| / | Division |
| // | Floor division |
| % | Modulus |
| ** | Exponentiation |

Example:

    result = 10 + 5

## 10.2 Comparison operators

| Operator | Meaning |
|---|---|
| == | Equal |
| != | Not equal |
| > | Greater than |
| < | Less than |
| >= | Greater than or equal |
| <= | Less than or equal |

Comparison operations return Boolean values.

## 10.3 Logical operators

AND:
Both conditions must be True.

OR:
At least one condition must be True.

NOT:
Reverses a Boolean value.

These operators are important for building decision-making
logic in software and AI applications.

## 10.4 Assignment operators

Examples:

    x += 5
    x -= 2
    x *= 3
    x /= 2

These update the value of a variable.

# 11. STRINGS AND STRING MANIPULATION

A string is an immutable sequence of characters.

## 11.1 String indexing

Python starts indexing at zero.

Example:

    word = "PYTHON"

    word[0]  # P
    word[1]  # Y
    word[-1] # N

## 11.2 String slicing

Syntax:

    string[start:stop]

The stop index is excluded.

Example:

    word = "PYTHON"

    word[0:3]

Result:

    PYT

## 11.3 Important string methods

| Method | Purpose |
|---|---|
| upper() | Convert to uppercase |
| lower() | Convert to lowercase |
| capitalize() | Capitalise first character |
| title() | Capitalise words |
| strip() | Remove surrounding whitespace |
| replace() | Replace text |
| split() | Split into a list |
| join() | Join strings |
| find() | Find a substring |
| startswith() | Check beginning |
| endswith() | Check ending |
| count() | Count occurrences |

## 11.4 String immutability

Strings cannot be changed in place.

String methods return new strings.

Example:

    original = "python"
    modified = original.upper()

The original remains unchanged.

## 11.5 Applications in AI

String processing is essential in:

- Natural Language Processing.
- Text preprocessing.
- Document processing.
- Tokenisation.
- Search systems.
- Prompt construction.
- Chatbot development.

# 12. LISTS

## 12.1 Definition

A list is an ordered and mutable collection of elements.

Lists are created using square brackets.

Example:

    numbers = [10, 20, 30, 40]

Lists can contain multiple data types.

    information = ["Ahmad", 27, 1.75, True]

## 12.2 List indexing

Python uses zero-based indexing.

    subjects = ["Python", "Math", "AI"]

    subjects[0]
    subjects[1]
    subjects[2]

Negative indexing accesses elements from the end.

    subjects[-1]

## 12.3 List slicing

Syntax:

    list[start:stop]

Examples:

    subjects[0:2]
    subjects[:2]
    subjects[1:]
    subjects[:]

## 12.4 Modifying lists

Lists are mutable.

Example:

    subjects[0] = "Advanced Python"

This changes the first element.

## 12.5 Important list methods

| Method | Purpose |
|---|---|
| append() | Add one element |
| insert() | Add at a specific position |
| extend() | Add multiple elements |
| remove() | Remove a specified value |
| pop() | Remove and return an element |
| clear() | Remove all elements |
| sort() | Sort the list |
| reverse() | Reverse element order |
| index() | Find an element position |
| count() | Count occurrences |
| copy() | Create a shallow copy |

## 12.6 Useful list operations

Length:

    len(my_list)

Membership:

    "Python" in subjects

Concatenation:

    list_a + list_b

Repetition:

    [1, 2] * 3

Sorting:

    sorted(numbers)

## 12.7 Nested lists

A nested list contains other lists.

Example:

    scores = [
        [80, 90, 85],
        [70, 75, 80]
    ]

Accessing nested elements:

    scores[0][0]

This accesses the first element of the first inner list.

Nested lists can represent simple matrices and tabular information.

## 12.8 List unpacking

Example:

    coordinates = [10, 20, 30]

    x, y, z = coordinates

The values are assigned to separate variables.

## 12.9 List comprehensions

List comprehensions provide a concise way to create lists.

Example:

    numbers = [1, 2, 3, 4]

    squares = [x ** 2 for x in numbers]

Conditional example:

    even_numbers = [
        x for x in numbers if x % 2 == 0
    ]

List comprehensions are useful for data transformation
and dataset preparation.

## 12.10 Lists in AI engineering

Lists are useful for:

- Storing numerical features.
- Preparing datasets.
- Organising text documents.
- Collecting predictions.
- Managing model outputs.
- Processing collections of records.

# 13. TUPLES

## 13.1 Definition

A tuple is an ordered and immutable collection.

Tuples use parentheses.

Example:

    coordinates = (10, 20)

## 13.2 Tuple indexing

    student = ("Ahmad", 27, "Pakistan")

    student[0]
    student[1]
    student[-1]

## 13.3 Tuple slicing

    student[0:2]

## 13.4 Tuple methods

Tuples have two commonly used methods:

| Method | Purpose |
|---|---|
| count() | Count occurrences |
| index() | Find an element position |

## 13.5 Single-element tuples

A comma is required.

Correct:

    item = ("Python",)

Without the comma, the expression is simply a string.

## 13.6 Tuple immutability

A tuple does not allow direct item reassignment.

Example:

    coordinates = (10, 20)

    coordinates[0] = 100

The assignment above raises TypeError.

However, if a tuple contains a mutable object such as a list,
that inner list can still be modified.

## 13.7 Tuple unpacking

Example:

    student = ("Ali", 22, 90)

    name, age, score = student

## 13.8 List versus tuple

| Feature | List | Tuple |
|---|---|---|
| Brackets | [] | () |
| Ordered | Yes | Yes |
| Mutable | Yes | No |
| Supports indexing | Yes | Yes |
| Supports slicing | Yes | Yes |
| Supports duplicates | Yes | Yes |
| Main use | Changeable collections | Fixed collections |

## 13.9 When to use tuples

Use tuples when:

- Representing fixed coordinates.
- Storing fixed records.
- Returning multiple values from functions.
- Representing collections that should not be reassigned.

Lists are generally better when elements must be added,
removed or modified.

# 14. APPLICATION OF PYTHON FUNDAMENTALS IN AI

The concepts in this lesson are not isolated programming exercises.

They are the foundations of AI applications.

## Variables

Store model inputs, predictions, configuration settings
and application information.

## Data types

Represent numerical features, text, Boolean conditions
and structured information.

## Strings

Process user prompts, documents and natural language.

## Lists

Store datasets, text chunks, predictions and collections
of model outputs.

## Tuples

Represent fixed collections such as coordinates
and configuration values.

## Dictionaries

Represent structured records and JSON information
received from APIs.

## Operators

Perform numerical calculations and logical comparisons.

These concepts will become increasingly important when we study
NumPy, Pandas, Scikit-learn, PyTorch and LLM applications.

# 15. PRACTICAL PROJECTS

Complete these projects using the concepts covered in this lesson.

## Project 01: Personal Information System

Requirements:

- Collect user information.
- Store information in variables.
- Display a formatted profile.
- Convert numerical input correctly.

File:

    personal_profile.py

## Project 02: Student Examination Calculator

Requirements:

- Collect examination scores.
- Store scores in a list.
- Calculate total marks.
- Calculate average marks.
- Find highest and lowest scores.

File:

    student_grade_calculator.py

## Project 03: Basic Data Analysis

Requirements:

- Create a numerical dataset.
- Calculate its length.
- Calculate the total and average.
- Find minimum and maximum values.
- Create a list of even numbers.

File:

    basic_data_analysis.py

## Project 04: Student Record System

Requirements:

- Create student dictionaries.
- Store multiple students in a list.
- Store examination scores.
- Retrieve individual records.
- Calculate average results.

File:

    student_record_system.py

## Project 05: AI Request Preparation

Requirements:

- Create a structured user request.
- Store the question and preferences.
- Use dictionaries and strings.
- Display a simulated AI request.

File:

    ai_request_preparation.py

This is not yet a real AI application.
It prepares us for future API integration.

# 16. INDEPENDENT ASSIGNMENTS

Complete the ten exercises included in lesson_1.py.

Additional requirements:

1. Write the programs independently.
2. Do not simply copy the examples.
3. Use descriptive variable names.
4. Include appropriate comments.
5. Test the programs.
6. Record errors and solutions.
7. Save the completed code in the exercise folder.

# 17. COMMON ERRORS

| Error | Explanation |
|---|---|
| SyntaxError | Incorrect Python syntax |
| NameError | Undefined variable or name |
| TypeError | Unsupported operation between types |
| ValueError | Invalid value for an operation |
| IndentationError | Incorrect indentation |
| IndexError | List or tuple index out of range |
| KeyError | Dictionary key not found |

Learning to read error messages is an essential
software engineering skill.

# 18. KNOWLEDGE ASSESSMENT

The student should be able to explain:

1. What is Python?
2. Why is Python useful in AI engineering?
3. What is a variable?
4. What is the difference between int and float?
5. What is a Boolean?
6. What does input() return?
7. What is the difference between = and ==?
8. What is string slicing?
9. What is the difference between a list and a tuple?
10. What does list mutability mean?
11. Why are dictionaries useful in API applications?
12. How can lists help prepare machine learning data?

Assessment target: At least 80%.

Any incorrect concepts should be revised before progression.

# 19. COMPLETION CHECKLIST

- [ ] Understand programming fundamentals.
- [ ] Explain the role of Python in AI engineering.
- [ ] Run Python programs in VS Code.
- [ ] Understand variables and naming conventions.
- [ ] Identify the main Python data types.
- [ ] Perform type conversions.
- [ ] Use input() and print().
- [ ] Apply mathematical operators.
- [ ] Apply comparison and logical operators.
- [ ] Manipulate strings.
- [ ] Create and modify lists.
- [ ] Use list slicing and comprehensions.
- [ ] Create and unpack tuples.
- [ ] Explain tuple immutability.
- [ ] Complete all independent exercises.
- [ ] Complete the knowledge assessment.
- [ ] Document practical projects.
- [ ] Update the daily learning log.

# 20. LESSON DELIVERABLES

The following files should exist after completing this lesson.

    01-LESSONS/
        lesson_1.md

    04-PYTHON-CODE/
        lesson_1.py
        personal_profile.py
        student_grade_calculator.py
        basic_data_analysis.py
        student_record_system.py
        ai_request_preparation.py

    05-EXERCISES/
        exercise_01.py
        exercise_02.py
        exercise_03.py
        exercise_04.py
        exercise_05.py
        exercise_06.py
        exercise_07.py
        exercise_08.py
        exercise_09.py
        exercise_10.py

    07-ASSESSMENTS/
        lesson_1_assessment.md

    09-DAILY-LEARNING-LOG/
        DAY-001.md

# 21. NEXT LESSON

## LESSON 02 — CONTROL FLOW AND PROGRAMMING LOGIC

Topics:

- Conditional statements.
- if, elif and else.
- Nested conditions.
- for loops.
- while loops.
- break and continue.
- pass statement.
- Logical conditions.
- Looping through lists and dictionaries.
- Practical programming challenges.

The next lesson will focus on teaching Python how to make
decisions and repeat operations.

---

# FINAL LESSON OBJECTIVE

The purpose of Lesson 01 is to establish the programming
knowledge required for more advanced software and AI engineering.

By completing this lesson, the student should be comfortable
creating variables, processing information, manipulating strings,
working with lists and tuples, and writing small Python programs.

**Learning principle: Understand the concept, implement it,
test it, and document the result.**
