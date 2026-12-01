
# =============================================================================
# MONTH 01 | LESSON 01
# PYTHON FUNDAMENTALS FOR AI SYSTEMS ENGINEERING
# =============================================================================
#
# Student: AI Systems Engineering Programme
# Duration: 14 Months
# Lesson: 01
#
# PURPOSE:
# This file teaches Python fundamentals through executable examples.
# It covers programming concepts from basic syntax through lists and tuples.
#
# HOW TO USE THIS FILE:
# 1. Read each section.
# 2. Understand the comments.
# 3. Run the code.
# 4. Change the values and experiment.
# 5. Complete the exercises at the bottom.
#
# IMPORTANT:
# Comments beginning with # explain what the code does.
# Python ignores these comments when executing the program.
#
# =============================================================================


# =============================================================================
# SECTION 01: INTRODUCTION TO PYTHON
# =============================================================================

# Python is a general-purpose programming language.
# It is widely used in:
#
# 1. Artificial Intelligence
# 2. Machine Learning
# 3. Deep Learning
# 4. Data Science
# 5. Automation
# 6. Backend Development
# 7. Scientific Computing
#
# In our AI Engineering programme, Python will be our main language.

# The print() function displays information in the terminal.

print("Hello World!")
print("Welcome to AI Systems Engineering.")
print("This is my first Python lesson.")

# Multiple print statements produce multiple lines of output.

print("Python is powerful.")
print("Python is readable.")
print("Python is useful for AI.")

# You can print numbers without quotation marks.

print(100)
print(250)
print(2026)

# You can also perform calculations inside print().

print(10 + 20)
print(100 - 50)
print(5 * 10)
print(100 / 4)

# Expected results:
# 30
# 50
# 50
# 25.0


# =============================================================================
# SECTION 02: COMMENTS AND DOCUMENTATION
# =============================================================================

# A comment is a message written for programmers.
# Python does not execute ordinary comments.

# This is a single-line comment.

"""
This is a multiline string.
Triple-quoted strings are commonly used as documentation strings.
They can explain the purpose of a module, class or function.
"""

# Good documentation helps engineers understand complex systems.

# Example: calculating the price of products.

product_price = 100
product_quantity = 5

# Multiply the price by the quantity.
total_price = product_price * product_quantity

print("Total price:", total_price)


# =============================================================================
# SECTION 03: VARIABLES
# =============================================================================

# A variable is a name that refers to a value.
#
# Think of a variable as a labelled container.
# The name helps us access the value stored in our program.

# Creating variables:

student_name = "Ahmad"
student_age = 27
student_country = "Pakistan"

print(student_name)
print(student_age)
print(student_country)

# Assigning different values:

score = 50
print("Original score:", score)

score = 90
print("Updated score:", score)

# Variables can be used in calculations.

first_number = 20
second_number = 30

result = first_number + second_number

print("Calculation result:", result)

# Multiple variables can be assigned together.

x, y, z = 10, 20, 30

print(x)
print(y)
print(z)

# The same value can be assigned to multiple variables.

a = b = c = 100

print(a, b, c)

# Variable naming conventions:
#
# Use descriptive names.
# Use lowercase letters.
# Separate multiple words with underscores.
#
# Recommended:

student_name = "Ali"
total_marks = 450
average_score = 90

# Avoid unclear variable names:

x = 450
y = 90

# Rules:
#
# 1. Variable names cannot begin with numbers.
# 2. Variable names cannot contain spaces.
# 3. Variable names cannot use hyphens.
# 4. Python is case-sensitive.
#
# For example:

student = "Ali"
Student = "Sara"

print(student)
print(Student)

# These are two different variables.


# =============================================================================
# SECTION 04: PYTHON DATA TYPES
# =============================================================================

# Python uses data types to identify the kind of information
# stored in a variable.

# 1. STRING (str)
# A string represents text.

name = "Ahmad"
country = "Pakistan"
university = "Ningxia Medical University"

print(name)
print(country)
print(university)

# 2. INTEGER (int)
# An integer represents a whole number.

age = 27
year = 2026
number_of_students = 150

print(age)
print(year)
print(number_of_students)

# 3. FLOAT (float)
# A float represents a decimal number.

height = 1.75
temperature = 36.5
price = 99.99

print(height)
print(temperature)
print(price)

# 4. BOOLEAN (bool)
# Boolean values are either True or False.

is_student = True
is_graduated = False
has_certificate = True

print(is_student)
print(is_graduated)
print(has_certificate)

# 5. LIST (list)
# A list stores multiple items.
# We will explore lists in detail later.

subjects = ["Python", "Mathematics", "AI"]

print(subjects)

# 6. TUPLE (tuple)
# A tuple stores multiple items in an ordered collection.
# Unlike a list, a tuple cannot be modified after creation.

coordinates = (10, 20)

print(coordinates)

# 7. DICTIONARY (dict)
# A dictionary stores key-value pairs.

student = {
    "name": "Ahmad",
    "age": 27,
    "country": "Pakistan"
}

print(student)

# 8. SET (set)
# A set stores unique values.

unique_numbers = {1, 2, 3, 4, 4, 4}

print(unique_numbers)

# Python automatically removes duplicate set values.

# Checking data types with type():

print(type(name))
print(type(age))
print(type(height))
print(type(is_student))
print(type(subjects))
print(type(coordinates))
print(type(student))
print(type(unique_numbers))


# =============================================================================
# SECTION 05: TYPE CONVERSION
# =============================================================================

# Type conversion means changing a value from one data type to another.

# Convert a string to an integer.

age_text = "25"

age_number = int(age_text)

print(age_number)
print(type(age_number))

# Convert a string to a float.

price_text = "99.50"

price_number = float(price_text)

print(price_number)
print(type(price_number))

# Convert a number to a string.

score = 95

score_text = str(score)

print(score_text)
print(type(score_text))

# Convert a number to a Boolean.

number = 1

result = bool(number)

print(result)

# Important:
# int("hello") will produce a ValueError.
# Python cannot convert arbitrary text into a number.

# Example:

number_text = "100"

converted_number = int(number_text)

print(converted_number + 50)


# =============================================================================
# SECTION 06: USER INPUT AND OUTPUT
# =============================================================================

# input() receives information from the user.
#
# IMPORTANT:
# input() always returns a string.

# Example:

# user_name = input("Enter your name: ")
# print("Welcome", user_name)

# The following example is interactive.
# Uncomment it when you want to run it.

# name = input("Enter your name: ")
# country = input("Enter your country: ")
#
# print("Your name is:", name)
# print("Your country is:", country)

# Collecting numerical input:

# age = int(input("Enter your age: "))
# print("Next year you will be:", age + 1)

# Collecting decimal input:

# price = float(input("Enter product price: "))
# print("Product price:", price)

# Why do we use int() and float()?
#
# Because input() returns strings.
# We convert the input into numerical data before calculations.

# Formatted strings (f-strings):

name = "Ahmad"
age = 27

print(f"My name is {name}.")
print(f"My age is {age}.")

# F-strings allow us to insert variables directly into text.

price = 100
quantity = 5

print(f"The total cost is {price * quantity}.")


# =============================================================================
# SECTION 07: MATHEMATICAL OPERATORS
# =============================================================================

# Python supports mathematical operations.

a = 20
b = 5

# Addition

addition = a + b
print("Addition:", addition)

# Subtraction

subtraction = a - b
print("Subtraction:", subtraction)

# Multiplication

multiplication = a * b
print("Multiplication:", multiplication)

# Division

division = a / b
print("Division:", division)

# Floor division
# Returns the quotient rounded down.

floor_result = 17 // 5
print("Floor division:", floor_result)

# Modulus
# Returns the remainder.

remainder = 17 % 5
print("Remainder:", remainder)

# Exponentiation
# Raises one number to the power of another.

power = 2 ** 3
print("Power:", power)

# Operator precedence:
#
# Python follows mathematical order of operations.
# Parentheses can make the intended order explicit.

result_1 = 10 + 5 * 2
result_2 = (10 + 5) * 2

print(result_1)
print(result_2)

# Compound assignment operators:

counter = 10

counter += 5
print(counter)

counter -= 2
print(counter)

counter *= 3
print(counter)

counter /= 2
print(counter)


# =============================================================================
# SECTION 08: COMPARISON OPERATORS
# =============================================================================

# Comparison operators compare values.
# Their results are Boolean: True or False.

number_a = 20
number_b = 10

print(number_a == number_b)  # Equal
print(number_a != number_b)  # Not equal
print(number_a > number_b)   # Greater than
print(number_a < number_b)   # Less than
print(number_a >= number_b)  # Greater than or equal
print(number_a <= number_b)  # Less than or equal

# Remember:
#
# =  means assignment.
# == means equality comparison.

age = 20

is_twenty = age == 20

print(is_twenty)


# =============================================================================
# SECTION 09: LOGICAL OPERATORS
# =============================================================================

# Logical operators combine or reverse Boolean conditions.

# AND:
# Both conditions must be True.

age = 25
has_identification = True

can_register = age >= 18 and has_identification

print(can_register)

# OR:
# At least one condition must be True.

has_python = True
has_java = False

knows_programming = has_python or has_java

print(knows_programming)

# NOT:
# Reverses a Boolean value.

is_completed = False

print(not is_completed)

# These operators are essential when building decision-making
# systems and processing information.


# =============================================================================
# SECTION 10: STRINGS
# =============================================================================

# Strings are sequences of characters.
# They are used to represent text.

message = "Welcome to Python"

print(message)

# String length:

print(len(message))

# Accessing characters:
# Python indexing starts at zero.

word = "PYTHON"

print(word[0])  # P
print(word[1])  # Y
print(word[2])  # T

# Negative indexing starts from the end.

print(word[-1])  # N
print(word[-2])  # O

# String slicing:
#
# string[start:stop]
# The stop position is excluded.

print(word[0:3])
print(word[2:5])
print(word[:3])
print(word[3:])
print(word[:])

# Changing letter case:

name = "ahmad"

print(name.upper())
print(name.lower())
print(name.capitalize())
print(name.title())

# Removing spaces:

text = "   Python Programming   "

print(text.strip())
print(text.lstrip())
print(text.rstrip())

# Replacing text:

sentence = "I love Java"

new_sentence = sentence.replace("Java", "Python")

print(new_sentence)

# Splitting strings:

data = "Python,AI,Machine Learning"

parts = data.split(",")

print(parts)

# Joining strings:

words = ["Python", "AI", "Engineering"]

joined_text = " - ".join(words)

print(joined_text)

# Checking strings:

email = "student@example.com"

print(email.startswith("student"))
print(email.endswith(".com"))
print("@" in email)

# Finding text:

text = "Python is useful for AI engineering"

print(text.find("AI"))

# String formatting:

student_name = "Ahmad"
score = 95

report = f"Student {student_name} achieved {score} marks."

print(report)

# String immutability:
#
# Strings cannot be modified in place.
# String methods return new strings.

original = "python"

modified = original.upper()

print(original)
print(modified)


# =============================================================================
# SECTION 11: LISTS
# =============================================================================

# A list is an ordered, mutable collection.
#
# Ordered:
# Elements maintain their positions.
#
# Mutable:
# Elements can be changed after the list is created.
#
# Lists can contain different data types.

# Creating lists:

numbers = [10, 20, 30, 40, 50]

names = ["Ali", "Sara", "John"]

mixed_data = ["Ahmad", 27, 1.75, True]

print(numbers)
print(names)
print(mixed_data)

# Empty list:

empty_list = []

print(empty_list)

# Accessing list elements:

subjects = ["Python", "Mathematics", "Physics", "AI"]

print(subjects[0])
print(subjects[1])
print(subjects[2])
print(subjects[3])

# Negative indexing:

print(subjects[-1])
print(subjects[-2])

# List slicing:

print(subjects[0:2])
print(subjects[1:3])
print(subjects[:2])
print(subjects[2:])
print(subjects[:])

# Finding the number of elements:

print(len(subjects))

# Changing a list element:

subjects[0] = "Advanced Python"

print(subjects)

# Adding elements:

subjects.append("Deep Learning")

print(subjects)

# Insert at a specific position:

subjects.insert(1, "Statistics")

print(subjects)

# Extending a list with another collection:

subjects.extend(["Numpy", "Pandas"])

print(subjects)

# Removing elements by value:

subjects.remove("Physics")

print(subjects)

# Removing the last element:

removed_item = subjects.pop()

print("Removed:", removed_item)
print(subjects)

# Removing an element by index:

subjects.pop(0)

print(subjects)

# Deleting an element using del:

del subjects[0]

print(subjects)

# Clearing all elements:

temporary_list = [1, 2, 3]

temporary_list.clear()

print(temporary_list)

# Checking whether an element exists:

languages = ["Python", "Java", "JavaScript"]

print("Python" in languages)
print("C++" in languages)

# Counting occurrences:

scores = [90, 80, 90, 70, 90]

print(scores.count(90))

# Finding the position:

print(languages.index("Java"))

# Sorting numbers:

numbers = [50, 10, 40, 20, 30]

numbers.sort()

print(numbers)

# Reverse sorting:

numbers.sort(reverse=True)

print(numbers)

# Sorting without changing the original list:

original_numbers = [50, 10, 40, 20]

sorted_numbers = sorted(original_numbers)

print("Original:", original_numbers)
print("Sorted:", sorted_numbers)

# Reversing a list:

numbers = [1, 2, 3, 4, 5]

numbers.reverse()

print(numbers)

# Copying a list:

original_list = [10, 20, 30]

copied_list = original_list.copy()

print(copied_list)

# Joining lists:

list_a = [1, 2, 3]
list_b = [4, 5, 6]

combined_list = list_a + list_b

print(combined_list)

# Repeating list elements:

repeated = [1, 2] * 3

print(repeated)

# Nested lists:
# A nested list is a list containing other lists.

student_scores = [
    [80, 85, 90],
    [70, 75, 80],
    [90, 95, 100]
]

print(student_scores)

# Accessing a nested list:

print(student_scores[0])
print(student_scores[0][0])
print(student_scores[1][2])

# First index selects the inner list.
# Second index selects an element inside that list.

# Unpacking a list:

coordinates = [10, 20, 30]

x, y, z = coordinates

print(x)
print(y)
print(z)

# List unpacking with a starred variable:

numbers = [10, 20, 30, 40, 50]

first, *middle, last = numbers

print(first)
print(middle)
print(last)

# List comprehensions:
#
# A concise way to create a new list.

numbers = [1, 2, 3, 4, 5]

squares = [number ** 2 for number in numbers]

print(squares)

# List comprehension with a condition:

even_numbers = [number for number in numbers if number % 2 == 0]

print(even_numbers)

# List comprehensions are commonly used when preparing datasets.


# =============================================================================
# SECTION 12: TUPLES
# =============================================================================

# A tuple is an ordered, immutable collection.
#
# Ordered:
# Elements maintain their positions.
#
# Immutable:
# Elements cannot be reassigned after the tuple is created.

# Creating a tuple:

coordinates = (10, 20)

print(coordinates)

# Tuple with multiple values:

student = ("Ahmad", 27, "Pakistan", 90)

print(student)

# Accessing tuple elements:

print(student[0])
print(student[1])
print(student[2])
print(student[3])

# Negative indexing:

print(student[-1])

# Tuple slicing:

print(student[0:2])

# Length:

print(len(student))

# A tuple with one element requires a comma.

single_item = ("Python",)

print(type(single_item))

# Without the comma, this is a string, not a tuple.

not_a_tuple = ("Python")

print(type(not_a_tuple))

# Tuple count:

numbers = (10, 20, 10, 30, 10)

print(numbers.count(10))

# Finding an element's position:

print(numbers.index(20))

# Tuple unpacking:

student_data = ("Ali", 22, 85)

name, age, score = student_data

print(name)
print(age)
print(score)

# Tuple immutability:
#
# The following operation would produce a TypeError:
#
# coordinates[0] = 100
#
# A tuple does not allow direct item reassignment.

# However, a tuple can contain a mutable object such as a list.
# That nested list can still be modified.

mixed_tuple = ("Student", [80, 90, 95])

mixed_tuple[1].append(100)

print(mixed_tuple)

# Converting a list into a tuple:

my_list = [10, 20, 30]

my_tuple = tuple(my_list)

print(my_tuple)

# Converting a tuple into a list:

my_tuple = (10, 20, 30)

my_list = list(my_tuple)

print(my_list)

# When should we use tuples?
#
# Use tuples when:
# 1. The collection should remain structurally unchanged.
# 2. Representing coordinates or fixed records.
# 3. Returning multiple values from a function.
# 4. Representing fixed configuration information.


# =============================================================================
# SECTION 13: LISTS VS TUPLES
# =============================================================================

# LIST:
# - Uses square brackets []
# - Mutable
# - Can add and remove elements
#
# TUPLE:
# - Uses parentheses ()
# - Immutable
# - Cannot directly add or remove elements

student_subjects = ["Python", "AI", "Mathematics"]

student_coordinates = (10, 20)

# Lists are appropriate for collections that change.

student_subjects.append("Deep Learning")

print(student_subjects)

# Tuples are appropriate for fixed collections.

print(student_coordinates)

# Example: AI model configuration.

model_configuration = (
    "neural_network",
    100,
    0.001
)

print(model_configuration)

# These values represent:
# Model type, training epochs, learning rate.
#
# In real projects, we may choose dictionaries or specialised
# configuration objects instead. This is a simple tuple example.


# =============================================================================
# SECTION 14: PYTHON IN AI ENGINEERING
# =============================================================================

# Python allows us to prepare information for AI applications.
#
# Example 1: Representing a small dataset.

students = [
    {
        "name": "Ali",
        "study_hours": 5,
        "score": 85
    },
    {
        "name": "Sara",
        "study_hours": 3,
        "score": 70
    },
    {
        "name": "John",
        "study_hours": 7,
        "score": 95
    }
]

print(students)

# Example 2: Extracting information.

student_names = [student["name"] for student in students]

print(student_names)

# Example 3: Extracting numerical features.

study_hours = [student["study_hours"] for student in students]

print(study_hours)

# Example 4: Extracting target values.

exam_scores = [student["score"] for student in students]

print(exam_scores)

# In machine learning:
#
# Features are input information used by a model.
# Targets are the values we want a supervised model to predict.
#
# This small example illustrates how we can organise data.
# It does not train a machine learning model.

# Example 5: Preparing a user question for an AI assistant.

user_request = {
    "question": "What is machine learning?",
    "language": "English",
    "response_format": "Detailed explanation"
}

print(user_request["question"])
print(user_request["language"])

# Later, we will send structured information like this
# to real language models through APIs.


# =============================================================================
# SECTION 15: PRACTICAL APPLICATION 01
# STUDENT INFORMATION SYSTEM
# =============================================================================

# This project combines:
# Variables, strings, integers, floats, lists and dictionaries.

student_name = "Ahmad"

student = {
    "name": student_name,
    "age": 27,
    "country": "Pakistan",
    "subjects": [
        "Python",
        "Mathematics",
        "Artificial Intelligence"
    ],
    "scores": [90, 85, 95]
}

total_score = sum(student["scores"])

average_score = total_score / len(student["scores"])

print("\n===== STUDENT INFORMATION SYSTEM =====")

print("Name:", student["name"])
print("Age:", student["age"])
print("Country:", student["country"])

print("Subjects:", student["subjects"])
print("Scores:", student["scores"])

print("Total:", total_score)
print("Average:", average_score)


# =============================================================================
# SECTION 16: PRACTICAL APPLICATION 02
# BASIC DATA ANALYSIS
# =============================================================================

# This project introduces basic numerical data analysis.

exam_scores = [75, 80, 90, 85, 95, 70, 88]

total = sum(exam_scores)

number_of_students = len(exam_scores)

average = total / number_of_students

highest = max(exam_scores)

lowest = min(exam_scores)

print("\n===== BASIC DATA ANALYSIS =====")

print("Scores:", exam_scores)
print("Number of scores:", number_of_students)
print("Total:", total)
print("Average:", average)
print("Highest:", highest)
print("Lowest:", lowest)

# This is a simple example of data analysis.
# In Month 04, we will learn to perform similar operations
# using NumPy and Pandas on much larger datasets.


# =============================================================================
# SECTION 17: PRACTICAL APPLICATION 03
# AI KNOWLEDGE ASSISTANT SIMULATION
# =============================================================================

# This is a simulation, not a real AI model.
#
# It demonstrates how an application receives and organises
# a user's request.

user_question = "Explain artificial intelligence"

user_preferences = {
    "language": "English",
    "detail": "Beginner",
    "format": "Explanation"
}

assistant_request = {
    "question": user_question,
    "preferences": user_preferences
}

print("\n===== AI ASSISTANT REQUEST =====")

print("Question:", assistant_request["question"])

print("Language:", assistant_request["preferences"]["language"])

print("Level:", assistant_request["preferences"]["detail"])

# In a later lesson, we will connect an application to
# a real AI model through an API.


# =============================================================================
# SECTION 18: COMMON PYTHON ERRORS
# =============================================================================

# 1. SyntaxError:
# Incorrect syntax.
#
# Example of incorrect code:
# print("Hello"
#
# Correct:
print("Correct syntax")

# 2. NameError:
# Using a variable that has not been defined.
#
# Example:
# print(unknown_variable)

# 3. TypeError:
# Performing an unsupported operation between data types.
#
# Example:
# age = 20
# print("Age: " + age)
#
# Correct:
age = 20
print("Age: " + str(age))

# 4. ValueError:
# A value cannot be converted to the requested type.
#
# Example:
# number = int("hello")
#
# This conversion is invalid.


# =============================================================================
# SECTION 19: INDEPENDENT EXERCISES
# =============================================================================

# EXERCISE 01:
# Create variables for your:
# Name, age, country, profession and learning goal.
# Print a formatted personal profile.


# EXERCISE 02:
# Create two numerical variables.
# Perform addition, subtraction, multiplication and division.


# EXERCISE 03:
# Ask a user to enter their name and age.
# Display a message containing both values.


# EXERCISE 04:
# Create a student dictionary containing:
# Name, age, university, subjects and scores.


# EXERCISE 05:
# Create a list containing ten examination scores.
# Calculate the total, average, highest and lowest scores.


# EXERCISE 06:
# Create a tuple containing three coordinates.
# Unpack the tuple into three separate variables.


# EXERCISE 07:
# Create a list of five programming languages.
# Add two more languages.
# Remove one language.
# Sort the remaining languages.


# EXERCISE 08:
# Create a list of ten numbers.
# Create another list containing only the even numbers.


# EXERCISE 09:
# Create a nested list representing the examination
# results of three students.


# EXERCISE 10:
# Create a dictionary containing an AI assistant's:
# Name, language, model, capabilities and status.


# =============================================================================
# END OF LESSON 01
# =============================================================================
#
# COMPLETION REQUIREMENTS:
#
# [ ] Understand Python and programming fundamentals.
# [ ] Understand variables and naming conventions.
# [ ] Understand Python data types.
# [ ] Understand input and output.
# [ ] Understand type conversion.
# [ ] Understand mathematical operators.
# [ ] Understand comparison and logical operators.
# [ ] Understand strings and string manipulation.
# [ ] Understand lists and list operations.
# [ ] Understand tuples and tuple operations.
# [ ] Complete all ten independent exercises.
# [ ] Complete the lesson assessment.
# [ ] Save the lesson documentation.
#
# NEXT LESSON:
# LESSON 02 - CONDITIONAL STATEMENTS, LOOPS AND CONTROL FLOW.
#
# =============================================================================
