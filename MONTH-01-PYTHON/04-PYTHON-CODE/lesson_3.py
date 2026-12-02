
"""
===============================================================================
AI SYSTEMS ENGINEERING — 14-MONTH PROGRAMME
MONTH 01: PYTHON PROGRAMMING
LESSON 03: LOOPS AND ITERATION
===============================================================================

Student: Abdulsamad Mohamed Hussein
Lesson: 03
Topic: Python Loops and Iteration

OBJECTIVES:
1. Understand repetition in programming.
2. Master for loops.
3. Master while loops.
4. Understand range().
5. Iterate through strings and collections.
6. Understand nested loops.
7. Use break, continue and pass.
8. Use enumerate() and zip().
9. Understand loop else clauses.
10. Understand list comprehensions.
11. Apply loops to practical software and AI examples.

Run:
    python lesson_3.py

===============================================================================
"""

# =============================================================================
# SECTION 01 — INTRODUCTION TO LOOPS
# =============================================================================

print("\n" + "=" * 75)
print("SECTION 01: INTRODUCTION TO LOOPS")
print("=" * 75)

# A loop allows us to repeat instructions.
# Without loops, we would need to write repetitive code manually.

print("Python")
print("Python")
print("Python")
print("Python")
print("Python")

# The same operation using a loop:

for number in range(5):
    print("Learning Python using a loop!")

# range(5) generates:
# 0, 1, 2, 3, 4
#
# The loop executes five times.


# =============================================================================
# SECTION 02 — UNDERSTANDING THE FOR LOOP
# =============================================================================

print("\n" + "=" * 75)
print("SECTION 02: FOR LOOPS")
print("=" * 75)

# A for loop iterates over items in an iterable.
#
# Syntax:
#
# for variable in iterable:
#     instructions

for number in range(5):
    print("Current number:", number)

# Explanation:
# 1. Python obtains the next value from range(5).
# 2. It assigns the value to number.
# 3. It executes the indented code.
# 4. It repeats until there are no more values.


# =============================================================================
# SECTION 03 — THE RANGE() FUNCTION
# =============================================================================

print("\n" + "=" * 75)
print("SECTION 03: THE RANGE FUNCTION")
print("=" * 75)

# range() creates a sequence of integers.
#
# Three common forms:
#
# range(stop)
# range(start, stop)
# range(start, stop, step)

print("\nExample 1: range(5)")

for i in range(5):
    print(i)

print("\nExample 2: range(1, 6)")

for i in range(1, 6):
    print(i)

# Starts at 1 and stops before 6.

print("\nExample 3: range(2, 11, 2)")

for i in range(2, 11, 2):
    print(i)

# The step is 2.

print("\nExample 4: Counting backwards")

for i in range(10, 0, -1):
    print(i)

# Negative steps allow reverse counting.


# =============================================================================
# SECTION 04 — LOOPING THROUGH STRINGS
# =============================================================================

print("\n" + "=" * 75)
print("SECTION 04: LOOPING THROUGH STRINGS")
print("=" * 75)

language = "PYTHON"

for character in language:
    print(character)

# A string is iterable.
# Each loop iteration obtains one character.

word = "ENGINEERING"

vowels = "AEIOU"
vowel_count = 0

for character in word:
    if character in vowels:
        vowel_count += 1

print("Word:", word)
print("Number of vowels:", vowel_count)

# This is a simple text-processing example.


# =============================================================================
# SECTION 05 — LOOPING THROUGH LISTS
# =============================================================================

print("\n" + "=" * 75)
print("SECTION 05: LOOPING THROUGH LISTS")
print("=" * 75)

programming_languages = [
    "Python",
    "Java",
    "JavaScript",
    "C++",
    "R"
]

for language in programming_languages:
    print("Language:", language)

# Lists are iterable collections.
# The loop processes one item at a time.

print("\nAI technologies:")

ai_technologies = [
    "NumPy",
    "Pandas",
    "PyTorch",
    "TensorFlow",
    "Scikit-learn"
]

for technology in ai_technologies:
    print("Learning:", technology)


# =============================================================================
# SECTION 06 — LOOPING THROUGH LISTS WITH CONDITIONS
# =============================================================================

print("\n" + "=" * 75)
print("SECTION 06: LOOPS WITH CONDITIONS")
print("=" * 75)

scores = [45, 78, 92, 33, 88, 65, 49, 100]

for score in scores:

    if score >= 50:
        print(score, "PASS")
    else:
        print(score, "FAIL")

# Loops and conditions can work together.
# This is useful for filtering and classifying information.


# =============================================================================
# SECTION 07 — ACCUMULATORS AND COUNTERS
# =============================================================================

print("\n" + "=" * 75)
print("SECTION 07: COUNTERS AND ACCUMULATORS")
print("=" * 75)

numbers = [10, 20, 30, 40, 50]

total = 0

for number in numbers:
    total += number

print("Total:", total)

# total += number means:
# total = total + number

# Counting elements:

count = 0

for number in numbers:
    count += 1

print("Number of elements:", count)

# Calculating an average:

average = total / count

print("Average:", average)

# A counter counts occurrences.
# An accumulator collects values.


# =============================================================================
# SECTION 08 — FINDING THE MAXIMUM AND MINIMUM
# =============================================================================

print("\n" + "=" * 75)
print("SECTION 08: MAXIMUM AND MINIMUM")
print("=" * 75)

temperatures = [24, 31, 19, 35, 28, 22]

maximum = temperatures[0]
minimum = temperatures[0]

for temperature in temperatures:

    if temperature > maximum:
        maximum = temperature

    if temperature < minimum:
        minimum = temperature

print("Maximum temperature:", maximum)
print("Minimum temperature:", minimum)

# This demonstrates how algorithms can examine collections.
# Python also provides max() and min(), but understanding the
# algorithm is important.


# =============================================================================
# SECTION 09 — THE WHILE LOOP
# =============================================================================

print("\n" + "=" * 75)
print("SECTION 09: WHILE LOOPS")
print("=" * 75)

# A while loop repeats while its condition is True.
#
# Syntax:
#
# while condition:
#     instructions

counter = 1

while counter <= 5:

    print("Counter:", counter)

    counter += 1

# The counter must change.
# Otherwise, this loop could run indefinitely.


# =============================================================================
# SECTION 10 — FOR LOOP VS WHILE LOOP
# =============================================================================

print("\n" + "=" * 75)
print("SECTION 10: FOR VS WHILE")
print("=" * 75)

# FOR LOOP:
# Useful when iterating through a known collection or sequence.

for number in range(1, 6):
    print("FOR:", number)

# WHILE LOOP:
# Useful when repetition depends on a condition.

attempts = 0
maximum_attempts = 3

while attempts < maximum_attempts:

    print("Attempt:", attempts + 1)

    attempts += 1

# Both loops can sometimes solve the same problem.
# Choose the version that makes your intention clearest.


# =============================================================================
# SECTION 11 — BREAK STATEMENT
# =============================================================================

print("\n" + "=" * 75)
print("SECTION 11: BREAK")
print("=" * 75)

# break immediately terminates the nearest enclosing loop.

for number in range(1, 11):

    if number == 6:
        print("Stopping at 6")
        break

    print(number)

print("Loop finished.")

# Practical example: searching for an item.

students = ["Ahmed", "Sarah", "David", "John"]

target = "David"

for student in students:

    if student == target:
        print("Student found:", student)
        break


# =============================================================================
# SECTION 12 — CONTINUE STATEMENT
# =============================================================================

print("\n" + "=" * 75)
print("SECTION 12: CONTINUE")
print("=" * 75)

# continue skips the remaining instructions in the current iteration.
# The loop then moves to its next iteration.

for number in range(1, 11):

    if number == 5:
        continue

    print(number)

# Number 5 is skipped.


# Practical example: filtering invalid scores.

scores = [80, -5, 65, 110, 90, -2]

for score in scores:

    if score < 0 or score > 100:
        print("Invalid score skipped:", score)
        continue

    print("Valid score:", score)


# =============================================================================
# SECTION 13 — PASS STATEMENT
# =============================================================================

print("\n" + "=" * 75)
print("SECTION 13: PASS")
print("=" * 75)

# pass is a placeholder statement.
# It does nothing when executed.

for number in range(5):

    if number == 2:
        pass

    print("Number:", number)

# Unlike break and continue, pass does not stop or skip an iteration.
# It allows an empty code block to exist temporarily.


# =============================================================================
# SECTION 14 — NESTED LOOPS
# =============================================================================

print("\n" + "=" * 75)
print("SECTION 14: NESTED LOOPS")
print("=" * 75)

# A nested loop is a loop inside another loop.

for outer in range(1, 4):

    print("\nOuter loop:", outer)

    for inner in range(1, 4):

        print("Inner loop:", inner)

# For each outer iteration, the inner loop runs completely.
#
# 3 outer iterations x 3 inner iterations = 9 inner executions.


# =============================================================================
# SECTION 15 — MULTIPLICATION TABLE
# =============================================================================

print("\n" + "=" * 75)
print("SECTION 15: MULTIPLICATION TABLE")
print("=" * 75)

for number in range(1, 6):

    print("\nMultiplication table:", number)

    for multiplier in range(1, 11):

        result = number * multiplier

        print(
            number,
            "x",
            multiplier,
            "=",
            result
        )


# =============================================================================
# SECTION 16 — LOOPING THROUGH TWO-DIMENSIONAL LISTS
# =============================================================================

print("\n" + "=" * 75)
print("SECTION 16: TWO-DIMENSIONAL LISTS")
print("=" * 75)

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

for row in matrix:

    for value in row:

        print(value, end=" ")

    print()

# A matrix is organised into rows and columns.
# Nested loops are useful for processing matrix elements.
# NumPy provides more efficient numerical operations for
# large numerical arrays.


# =============================================================================
# SECTION 17 — ENUMERATE()
# =============================================================================

print("\n" + "=" * 75)
print("SECTION 17: ENUMERATE")
print("=" * 75)

# enumerate() gives us both the index and the value.

students = ["Ahmed", "Sarah", "David", "Mary"]

for index, student in enumerate(students):

    print(index, student)

# Starting index can be changed.

for index, student in enumerate(students, start=1):

    print(f"{index}. {student}")


# =============================================================================
# SECTION 18 — ZIP()
# =============================================================================

print("\n" + "=" * 75)
print("SECTION 18: ZIP")
print("=" * 75)

names = ["Ahmed", "Sarah", "David"]

scores = [85, 92, 78]

for name, score in zip(names, scores):

    print(name, "scored", score)

# zip() combines corresponding elements from iterables.
# It stops when the shortest iterable is exhausted.


# =============================================================================
# SECTION 19 — LOOP ELSE
# =============================================================================

print("\n" + "=" * 75)
print("SECTION 19: LOOP ELSE")
print("=" * 75)

# A loop else block executes when the loop finishes normally.
# It does not execute if the loop terminates through break.

for number in range(1, 6):

    print(number)

else:

    print("The loop completed normally.")

# Practical search example:

numbers = [10, 20, 30, 40]

search_value = 50

for number in numbers:

    if number == search_value:

        print("Value found.")
        break

else:

    print("Value was not found.")


# =============================================================================
# SECTION 20 — LIST COMPREHENSIONS
# =============================================================================

print("\n" + "=" * 75)
print("SECTION 20: LIST COMPREHENSIONS")
print("=" * 75)

# A list comprehension creates a new list from an iterable.

squares = []

for number in range(1, 6):

    squares.append(number ** 2)

print("Traditional method:", squares)

# Equivalent comprehension:

squares = [number ** 2 for number in range(1, 6)]

print("Comprehension method:", squares)

# Comprehension with a condition:

even_numbers = [
    number
    for number in range(1, 21)
    if number % 2 == 0
]

print("Even numbers:", even_numbers)


# =============================================================================
# SECTION 21 — DICTIONARY ITERATION
# =============================================================================

print("\n" + "=" * 75)
print("SECTION 21: DICTIONARY ITERATION")
print("=" * 75)

student = {
    "name": "Ahmed",
    "age": 22,
    "course": "Computer Science",
    "score": 88
}

# Loop through keys:

for key in student:
    print("Key:", key)

# Loop through values:

for value in student.values():
    print("Value:", value)

# Loop through keys and values:

for key, value in student.items():
    print(key, ":", value)


# =============================================================================
# SECTION 22 — SET ITERATION
# =============================================================================

print("\n" + "=" * 75)
print("SECTION 22: SET ITERATION")
print("=" * 75)

unique_languages = {"Python", "Java", "C++", "Python"}

for language in unique_languages:
    print(language)

# Sets contain unique values.
# Their iteration order should not be assumed.


# =============================================================================
# SECTION 23 — PRACTICAL PROJECT 01: STUDENT PERFORMANCE ANALYSER
# =============================================================================

print("\n" + "=" * 75)
print("PROJECT 01: STUDENT PERFORMANCE ANALYSER")
print("=" * 75)

student_scores = {
    "Ahmed": 85,
    "Sarah": 92,
    "David": 45,
    "Mary": 76,
    "John": 38
}

total_score = 0
passed = 0
failed = 0

for name, score in student_scores.items():

    total_score += score

    if score >= 50:

        passed += 1
        status = "PASS"

    else:

        failed += 1
        status = "FAIL"

    print(name, score, status)

average_score = total_score / len(student_scores)

print("\nTotal students:", len(student_scores))
print("Average:", round(average_score, 2))
print("Passed:", passed)
print("Failed:", failed)


# =============================================================================
# SECTION 24 — PRACTICAL PROJECT 02: DATA VALIDATION
# =============================================================================

print("\n" + "=" * 75)
print("PROJECT 02: DATA VALIDATION")
print("=" * 75)

dataset = [25, 30, None, 45, -10, 60, None, 90, 120]

valid_records = []
invalid_records = []

for value in dataset:

    if value is None:

        invalid_records.append(value)
        continue

    if not isinstance(value, (int, float)):

        invalid_records.append(value)
        continue

    if value < 0 or value > 100:

        invalid_records.append(value)
        continue

    valid_records.append(value)

print("Original dataset:", dataset)
print("Valid records:", valid_records)
print("Invalid records:", invalid_records)

# This is a simplified data-validation example.
# Real pipelines also validate types, missingness, ranges,
# schema requirements and domain-specific rules.


# =============================================================================
# SECTION 25 — PRACTICAL PROJECT 03: SIMPLE AI TRAINING SIMULATION
# =============================================================================

print("\n" + "=" * 75)
print("PROJECT 03: AI TRAINING SIMULATION")
print("=" * 75)

# This simulates the repeated training epochs of a model.
# It does NOT train a real neural network.

epochs = 10

for epoch in range(1, epochs + 1):

    simulated_loss = 1.0 / epoch

    print(
        f"Epoch {epoch}/{epochs} | "
        f"Simulated loss: {simulated_loss:.4f}"
    )

print("Simulation completed.")

# In actual machine learning, an epoch usually represents
# one complete pass through the training dataset.
# Training also involves forward propagation, loss calculation,
# backpropagation and parameter updates.


# =============================================================================
# SECTION 26 — PRACTICAL PROJECT 04: SIMPLE BATCH PROCESSING
# =============================================================================

print("\n" + "=" * 75)
print("PROJECT 04: BATCH PROCESSING")
print("=" * 75)

data = list(range(1, 24))

batch_size = 5

for start in range(0, len(data), batch_size):

    batch = data[start:start + batch_size]

    print("Processing batch:", batch)

# Batch processing is common in machine learning.
# Large datasets are divided into smaller groups.


# =============================================================================
# SECTION 27 — PRACTICAL PROJECT 05: SIMPLE SEARCH ENGINE
# =============================================================================

print("\n" + "=" * 75)
print("PROJECT 05: SIMPLE SEARCH")
print("=" * 75)

documents = [
    "Python is used in AI engineering.",
    "Machine learning uses data.",
    "Deep learning uses neural networks.",
    "Python supports data processing.",
    "RAG systems retrieve relevant documents."
]

keyword = "python"

matches = []

for index, document in enumerate(documents, start=1):

    if keyword.lower() in document.lower():

        matches.append((index, document))

print("Search keyword:", keyword)

for document_number, document in matches:

    print(document_number, document)


# =============================================================================
# SECTION 28 — FUNCTION WITH A LOOP
# =============================================================================

print("\n" + "=" * 75)
print("SECTION 28: FUNCTIONS AND LOOPS")
print("=" * 75)

def calculate_average(numbers):

    if not numbers:
        raise ValueError("The list cannot be empty.")

    total = 0

    for number in numbers:

        total += number

    return total / len(numbers)


results = [70, 80, 90, 100]

print("Average:", calculate_average(results))

# Functions allow us to reuse loop-based logic.


# =============================================================================
# SECTION 29 — LOOP DEBUGGING
# =============================================================================

print("\n" + "=" * 75)
print("SECTION 29: LOOP DEBUGGING")
print("=" * 75)

# Common mistakes:
#
# 1. Forgetting to update a while-loop counter.
# 2. Using the wrong range endpoint.
# 3. Incorrect indentation.
# 4. Modifying a collection while iterating over it.
# 5. Accidentally creating an infinite loop.
# 6. Using break when continue is required.
# 7. Using an incorrect loop condition.

counter = 0

while counter < 5:

    print("Debugging counter:", counter)

    counter += 1

# Always check:
# - Does the loop start correctly?
# - Does it terminate?
# - Does it process every required item?
# - Are the results correct?


# =============================================================================
# SECTION 30 — INDEPENDENT PRACTICE EXERCISES
# =============================================================================

print("\n" + "=" * 75)
print("SECTION 30: INDEPENDENT PRACTICE")
print("=" * 75)

# Complete these exercises independently.
# Write your solutions below each problem.

# EXERCISE 01:
# Print all numbers from 1 to 100.

# EXERCISE 02:
# Print all even numbers from 1 to 100.

# EXERCISE 03:
# Calculate the sum of numbers from 1 to 100.

# EXERCISE 04:
# Calculate the factorial of a given positive integer.

# EXERCISE 05:
# Count the number of vowels in a sentence.

# EXERCISE 06:
# Find the largest number in a list without using max().

# EXERCISE 07:
# Find the smallest number in a list without using min().

# EXERCISE 08:
# Count how many times a particular item appears in a list.

# EXERCISE 09:
# Print a multiplication table for a number supplied by the user.

# EXERCISE 10:
# Create a program that validates a list of examination scores.

# EXERCISE 11:
# Use nested loops to print a right-angled triangle of stars.

# EXERCISE 12:
# Process a dataset in batches of five records.

# EXERCISE 13:
# Find all words containing a particular keyword.

# EXERCISE 14:
# Use enumerate() to number a list of tasks.

# EXERCISE 15:
# Use zip() to combine student names and examination scores.

# EXERCISE 16:
# Create a number-guessing simulation using while and break.

# EXERCISE 17:
# Create a list of squares using a list comprehension.

# EXERCISE 18:
# Count valid and invalid records in a dataset.

# EXERCISE 19:
# Calculate the average of multiple student scores.

# EXERCISE 20:
# Build a simple batch-processing application.


# =============================================================================
# SECTION 31 — FINAL KNOWLEDGE CHECK
# =============================================================================

print("\n" + "=" * 75)
print("LESSON 03 COMPLETED — KNOWLEDGE CHECK")
print("=" * 75)

# Answer these questions in lesson_3.md.

print("""
1. What is a loop?
2. What is the difference between for and while?
3. What does range() do?
4. What is an iterable?
5. What is a nested loop?
6. What does break do?
7. What does continue do?
8. What is the difference between break and pass?
9. What is an accumulator?
10. What is enumerate()?
11. What does zip() do?
12. What is a loop else block?
13. What is a list comprehension?
14. Why must while loops have a termination condition?
15. How are loops used in machine learning?
16. What is batch processing?
17. Why are nested loops sometimes expensive?
18. When should you use a for loop?
19. When should you use a while loop?
20. How can loops help process AI datasets?
""")

print("\nLESSON 03 PROGRAM EXECUTION FINISHED.")
print("Keep practising. Understand every line. Build independently.")
