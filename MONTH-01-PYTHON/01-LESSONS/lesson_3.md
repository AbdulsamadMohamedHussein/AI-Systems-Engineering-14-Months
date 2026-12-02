
# MONTH 01 — LESSON 03
# PYTHON LOOPS AND ITERATION

**Programme:** AI Systems Engineering — 14 Months  
**Module:** Programming Foundations  
**Lesson:** 03  
**Level:** Programming Foundations / Intermediate Practice  
**Estimated Duration:** 3–4 Hours  
**Practical File:** `lesson_3.py`

---

# 1. LESSON INTRODUCTION

In Lesson 01, we studied Python fundamentals, including variables,
data types, strings, lists, tuples and basic operators.

In Lesson 02, we learned how Python makes decisions through
conditional statements such as if, elif and else.

In Lesson 03, we introduce one of the most important concepts
in programming: LOOPS AND ITERATION.

A loop allows a program to repeat a particular instruction
without requiring the programmer to write that instruction
multiple times.

Consider a situation in which we need to print the numbers
from 1 to 1,000.

Writing 1,000 separate print statements would be inefficient.

Instead, we can use a loop.

    for number in range(1, 1001):
        print(number)

With just two lines of code, Python can perform the operation
1,000 times.

Loops are fundamental to software development, automation,
data processing, scientific computing and artificial intelligence.

# 2. LEARNING OBJECTIVES

By the end of this lesson, I should be able to:

1. Explain the concept of iteration.
2. Understand why loops are necessary.
3. Write for loops.
4. Write while loops.
5. Understand the range() function.
6. Loop through strings.
7. Loop through lists.
8. Loop through tuples.
9. Loop through dictionaries.
10. Loop through sets.
11. Use conditions inside loops.
12. Understand counters and accumulators.
13. Calculate totals and averages using loops.
14. Find maximum and minimum values.
15. Understand nested loops.
16. Process two-dimensional lists.
17. Use break.
18. Use continue.
19. Understand pass.
20. Use enumerate().
21. Use zip().
22. Understand loop else blocks.
23. Write list comprehensions.
24. Identify infinite loops.
25. Debug loop-related errors.
26. Apply loops to data processing.
27. Understand loops in machine learning.
28. Build practical applications using iteration.

# 3. WHAT IS ITERATION?

Iteration is the process of repeating a set of instructions.

In programming, iteration is achieved using loops.

For example:

    for number in range(5):
        print("Hello")

The program prints Hello five times.

The loop repeats the same instruction while obtaining
the next value from the range.

## 3.1 Why iteration matters

Iteration allows us to:

- Process large collections of information.
- Repeat calculations.
- Examine records individually.
- Search through information.
- Validate datasets.
- Perform repetitive tasks.
- Automate operations.
- Process training data.

Without iteration, many programming tasks would require
unnecessarily repetitive code.

# 4. UNDERSTANDING THE FOR LOOP

## 4.1 Definition

A for loop is used to iterate over the items of an iterable.

An iterable is an object that can provide its elements
one at a time.

Examples include:

- Strings.
- Lists.
- Tuples.
- Dictionaries.
- Sets.
- Ranges.

## 4.2 Syntax

    for variable in iterable:
        instruction

Example:

    languages = ["Python", "Java", "C++"]

    for language in languages:
        print(language)

Python processes one language at a time.

## 4.3 How the for loop works

Suppose we have:

    numbers = [10, 20, 30]

    for number in numbers:
        print(number)

Execution:

1. Python obtains 10.
2. It assigns 10 to number.
3. It executes print(number).
4. Python obtains 20.
5. It executes print(number).
6. Python obtains 30.
7. It executes print(number).
8. The iterable is exhausted and the loop ends.

The variable number changes as the loop progresses.

## 4.4 When should we use for loops?

Use a for loop when:

- Iterating through a collection.
- Processing every element in a dataset.
- Repeating an operation a known number of times.
- Reading records from a collection.
- Calculating values from multiple observations.

# 5. UNDERSTANDING THE RANGE() FUNCTION

The range() function generates a sequence of integers.

It is frequently used with for loops.

There are three main forms.

## 5.1 range(stop)

Example:

    for number in range(5):
        print(number)

Output:

    0
    1
    2
    3
    4

Important: The stopping value is excluded.

Therefore, range(5) generates five integers, beginning
with zero and ending with four.

## 5.2 range(start, stop)

Example:

    for number in range(1, 6):
        print(number)

Output:

    1
    2
    3
    4
    5

The sequence starts at 1 and stops before 6.

## 5.3 range(start, stop, step)

Example:

    for number in range(2, 11, 2):
        print(number)

Output:

    2
    4
    6
    8
    10

The step determines how much the value changes
between iterations.

## 5.4 Counting backwards

Example:

    for number in range(10, 0, -1):
        print(number)

The negative step produces descending values.

## 5.5 Important observations

- The start value is included.
- The stop value is excluded.
- The step controls the interval.
- A positive step normally moves forwards.
- A negative step moves backwards.
- A zero step is invalid.

# 6. ITERATING THROUGH STRINGS

A string is an iterable sequence of characters.

Example:

    word = "PYTHON"

    for character in word:
        print(character)

Output:

    P
    Y
    T
    H
    O
    N

## 6.1 Character counting

We can use loops to count specific characters.

Example:

    word = "ENGINEERING"

    count = 0

    for character in word:
        if character == "E":
            count += 1

    print(count)

## 6.2 Applications in AI

String iteration is useful for:

- Examining text.
- Counting characters.
- Cleaning text.
- Identifying patterns.
- Processing simple textual information.

Modern natural language processing often uses specialised
tokenisation libraries and vectorised operations, but
iteration remains an important programming foundation.

# 7. ITERATING THROUGH LISTS

Lists are among the most frequently used collections in Python.

Example:

    students = ["Ahmed", "Sarah", "David"]

    for student in students:
        print(student)

Each iteration retrieves one student.

## 7.1 Processing numerical lists

    scores = [80, 90, 70, 85]

    for score in scores:
        print(score)

## 7.2 Filtering information

    scores = [40, 80, 65, 30, 95]

    for score in scores:

        if score >= 50:
            print("Pass")
        else:
            print("Fail")

This combines iteration with conditional logic.

## 7.3 Applications

List iteration is useful for:

- Processing examination results.
- Examining customer records.
- Processing datasets.
- Filtering information.
- Calculating statistics.

# 8. COUNTERS AND ACCUMULATORS

Counters and accumulators are common programming techniques.

## 8.1 Counter

A counter records how many times something occurs.

Example:

    count = 0

    for number in range(5):
        count += 1

    print(count)

Result:

    5

## 8.2 Accumulator

An accumulator collects values as a loop executes.

Example:

    numbers = [10, 20, 30]

    total = 0

    for number in numbers:
        total += number

    print(total)

Result:

    60

## 8.3 Calculating averages

    numbers = [10, 20, 30, 40]

    total = 0

    for number in numbers:
        total += number

    average = total / len(numbers)

    print(average)

## 8.4 Important distinction

A counter increases to track occurrences.

An accumulator collects or combines values.

These concepts are frequently used in statistics,
data processing and machine learning.

# 9. FINDING MAXIMUM AND MINIMUM VALUES

Loops allow us to examine a collection and identify
the largest or smallest value.

Example:

    numbers = [12, 45, 7, 89, 23]

    maximum = numbers[0]
    minimum = numbers[0]

    for number in numbers:

        if number > maximum:
            maximum = number

        if number < minimum:
            minimum = number

    print(maximum)
    print(minimum)

This demonstrates how a simple algorithm examines
a collection one element at a time.

Python also provides:

    max(numbers)
    min(numbers)

However, understanding the underlying algorithm
is important.

# 10. THE WHILE LOOP

## 10.1 Definition

A while loop repeats a block of instructions while
a condition remains True.

Syntax:

    while condition:
        instruction

Example:

    counter = 1

    while counter <= 5:

        print(counter)

        counter += 1

## 10.2 How the while loop works

1. Python evaluates the condition.
2. If it is True, the loop body executes.
3. The instructions are performed.
4. Python evaluates the condition again.
5. The process continues while the condition is True.
6. When the condition becomes False, the loop stops.

## 10.3 Importance of updating the condition

Consider:

    counter = 1

    while counter <= 5:
        print(counter)

This is dangerous because counter never changes.

The condition remains True.

The program may continue indefinitely.

The correct version is:

    counter = 1

    while counter <= 5:
        print(counter)
        counter += 1

Always make sure that a while loop has a termination condition
or another clearly designed exit mechanism.

# 11. FOR LOOP VS WHILE LOOP

Both loops support repetition, but they are useful
in different situations.

| Feature | for loop | while loop |
|---|---|---|
| Main purpose | Iterate over an iterable | Repeat while a condition is True |
| Common use | Lists, strings and ranges | Condition-controlled repetition |
| Termination | Usually iterable exhaustion | Condition becomes False |
| Counter | Often unnecessary | Frequently used |
| Risk of infinite loop | Lower in ordinary iteration | Higher if condition never changes |

Example using for:

    for number in range(5):
        print(number)

Example using while:

    number = 0

    while number < 5:
        print(number)
        number += 1

Both produce the same sequence.

Choose the loop that makes the program easier to understand.

# 12. BREAK STATEMENT

The break statement immediately terminates the nearest
enclosing loop.

Example:

    for number in range(1, 11):

        if number == 5:
            break

        print(number)

The loop stops when number becomes 5.

## Applications

- Stop searching after finding an item.
- Terminate a menu loop.
- Exit a processing operation.
- Stop an algorithm when a condition is satisfied.

# 13. CONTINUE STATEMENT

The continue statement skips the remaining instructions
in the current iteration.

The loop then proceeds to its next iteration.

Example:

    for number in range(1, 6):

        if number == 3:
            continue

        print(number)

The number 3 is skipped.

## Applications

- Skip invalid records.
- Ignore missing information.
- Exclude unwanted values.
- Continue processing remaining data.

# 14. PASS STATEMENT

The pass statement does nothing.

It acts as a placeholder when Python requires
a statement but no action is currently needed.

Example:

    for number in range(5):

        if number == 2:
            pass

        print(number)

Important distinction:

- break terminates a loop.
- continue skips the current iteration.
- pass performs no operation.

# 15. NESTED LOOPS

A nested loop is a loop inside another loop.

Example:

    for row in range(3):

        for column in range(3):

            print(row, column)

The inner loop executes completely for each iteration
of the outer loop.

If the outer loop executes three times and the inner loop
executes three times per outer iteration, the inner
instructions execute nine times.

## 15.1 Multiplication tables

Nested loops can generate multiplication tables.

    for number in range(1, 6):

        for multiplier in range(1, 11):

            print(number * multiplier)

## 15.2 Two-dimensional data

Example:

    matrix = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]

    for row in matrix:

        for value in row:
            print(value)

Nested loops are useful for:

- Matrices.
- Tables.
- Grids.
- Image pixel processing.
- Comparing elements.
- Multidimensional data.

## 15.3 Computational complexity

Nested loops may increase computational cost.

For example, if both loops process n elements,
the number of inner operations may grow approximately
as n multiplied by n.

This is commonly described as O(n²).

Understanding this concept becomes important when working
with large datasets and computationally expensive algorithms.

# 16. ENUMERATE()

enumerate() allows us to access both the index
and the value during iteration.

Example:

    students = ["Ahmed", "Sarah", "David"]

    for index, student in enumerate(students):
        print(index, student)

Output:

    0 Ahmed
    1 Sarah
    2 David

We can also choose a starting index.

    for index, student in enumerate(students, start=1):
        print(index, student)

Applications:

- Numbering records.
- Tracking positions.
- Displaying ranked lists.
- Processing indexed information.

# 17. ZIP()

zip() combines corresponding elements from multiple iterables.

Example:

    names = ["Ahmed", "Sarah", "David"]
    scores = [85, 92, 78]

    for name, score in zip(names, scores):
        print(name, score)

Result:

    Ahmed 85
    Sarah 92
    David 78

By default, zip() stops when the shortest iterable
is exhausted.

Applications:

- Combining names and scores.
- Matching labels with data.
- Processing parallel collections.
- Preparing structured records.

# 18. LOOP ELSE

Python allows an else block to be associated
with a for or while loop.

The else block executes if the loop completes normally
without being terminated by break.

Example:

    for number in range(5):
        print(number)

    else:
        print("Loop completed.")

A search example:

    numbers = [10, 20, 30]

    target = 40

    for number in numbers:

        if number == target:
            print("Found")
            break

    else:
        print("Not found")

This is useful for searching and checking whether
an operation completed without an early exit.

# 19. LIST COMPREHENSIONS

List comprehensions provide a concise way to create
new lists from iterables.

Traditional method:

    squares = []

    for number in range(1, 6):
        squares.append(number ** 2)

Comprehension:

    squares = [number ** 2 for number in range(1, 6)]

Both create:

    [1, 4, 9, 16, 25]

## 19.1 Comprehensions with conditions

    even_numbers = [
        number
        for number in range(1, 21)
        if number % 2 == 0
    ]

This creates a list containing even numbers.

## 19.2 When to use comprehensions

Use comprehensions when:

- Creating a list from another iterable.
- Applying simple transformations.
- Filtering elements.
- Writing concise and readable code.

Avoid complicated comprehensions when an ordinary loop
would be easier to understand.

# 20. ITERATING THROUGH DICTIONARIES

Dictionaries contain key-value pairs.

Example:

    student = {
        "name": "Ahmed",
        "age": 22,
        "score": 88
    }

Looping through keys:

    for key in student:
        print(key)

Looping through values:

    for value in student.values():
        print(value)

Looping through both:

    for key, value in student.items():
        print(key, value)

Dictionary iteration is important when processing
structured records and configuration information.

# 21. ITERATING THROUGH SETS

Sets store unique elements.

Example:

    languages = {"Python", "Java", "C++"}

    for language in languages:
        print(language)

Remember that sets are unordered collections.
Do not assume a particular iteration order.

# 22. LOOPS AND FUNCTIONS

Loops can be placed inside functions to create
reusable operations.

Example:

    def calculate_total(numbers):

        total = 0

        for number in numbers:
            total += number

        return total

    result = calculate_total([10, 20, 30])

    print(result)

Combining functions and loops allows us to develop
modular and reusable software.

# 23. LOOPS IN ARTIFICIAL INTELLIGENCE

Loops are essential in AI engineering.

## 23.1 Data preprocessing

A dataset may contain thousands of records.

Loops can be used to:

- Examine individual records.
- Check missing values.
- Validate data.
- Transform information.
- Identify invalid entries.

## 23.2 Machine learning training

Machine learning algorithms repeatedly process information.

A training process may involve:

1. Loading a batch of data.
2. Making predictions.
3. Calculating a loss.
4. Computing gradients.
5. Updating model parameters.
6. Repeating the process.

An epoch represents one complete pass through
the training dataset.

Modern machine learning frameworks such as PyTorch
abstract many of these operations, but understanding
the underlying iteration is essential.

## 23.3 Batch processing

Large datasets are often divided into smaller batches.

Example:

    dataset = list(range(100))
    batch_size = 10

    for start in range(0, len(dataset), batch_size):

        batch = dataset[start:start + batch_size]

        print(batch)

Batch processing is common in model training
and large-scale data pipelines.

## 23.4 RAG applications

A RAG system may process multiple documents.

A simplified workflow might:

1. Load documents.
2. Iterate through the documents.
3. Divide documents into chunks.
4. Generate embeddings.
5. Store embeddings in a vector database.
6. Retrieve relevant information.

Loops help coordinate repeated document-processing operations.

## 23.5 AI agents

An agent may repeatedly:

- Receive information.
- Select an action.
- Execute a tool.
- Observe the result.
- Decide whether another step is needed.

Loops can help implement these repeated workflows,
subject to appropriate termination and safety controls.

# 24. IMPORTANT PROGRAMMING MISTAKES

Common loop errors include:

1. Forgetting to update a while-loop counter.
2. Using an incorrect range endpoint.
3. Incorrect indentation.
4. Confusing break and continue.
5. Accidentally creating an infinite loop.
6. Modifying a collection while iterating over it.
7. Using the wrong variable inside a nested loop.
8. Incorrectly calculating totals.
9. Forgetting that range() excludes its stopping value.
10. Assuming sets have a fixed order.

Debugging requires understanding the loop's initial state,
conditions, updates and termination behaviour.

# 25. PRACTICAL PROJECTS

Complete the following projects using the examples
and concepts in lesson_3.py.

## PROJECT 01 — Student Performance Analyser

Requirements:

- Store multiple student scores.
- Process each student.
- Determine pass or fail.
- Calculate the average.
- Count successful and unsuccessful students.
- Identify the highest score.

## PROJECT 02 — Dataset Validation System

Requirements:

- Process a list of data records.
- Identify missing information.
- Identify invalid values.
- Separate valid and invalid records.
- Report the total number of valid records.

## PROJECT 03 — AI Training Simulation

Requirements:

- Simulate multiple training epochs.
- Display the current epoch.
- Display a simulated loss value.
- Understand repeated training operations.

Note: This project is a simulation, not an actual machine
learning training implementation.

## PROJECT 04 — Batch Processing Application

Requirements:

- Create a dataset.
- Divide it into batches.
- Display each batch.
- Count the total number of batches.
- Handle the final smaller batch correctly.

## PROJECT 05 — Simple Text Search Engine

Requirements:

- Store several text documents.
- Receive a search keyword.
- Search every document.
- Identify matching documents.
- Display the matching results.

# 26. INDEPENDENT EXERCISES

Complete all 20 exercises inside lesson_3.py.

1. Print numbers from 1 to 100.
2. Print even numbers from 1 to 100.
3. Calculate the sum of numbers from 1 to 100.
4. Calculate a factorial.
5. Count vowels in a sentence.
6. Find the largest value without max().
7. Find the smallest value without min().
8. Count occurrences of an item.
9. Generate a multiplication table.
10. Validate examination scores.
11. Print a triangle using nested loops.
12. Process a dataset in batches of five.
13. Search for words containing a keyword.
14. Number tasks using enumerate().
15. Combine student names and scores using zip().
16. Build a number-guessing simulation.
17. Create squares using list comprehension.
18. Count valid and invalid records.
19. Calculate the average of multiple scores.
20. Build a simple batch-processing application.

# 27. KNOWLEDGE ASSESSMENT

Answer these questions independently.

1. What is iteration?
2. Why do programmers use loops?
3. What is the difference between for and while?
4. What does range() do?
5. Why is the stop value excluded in range()?
6. What is an iterable?
7. How do you iterate through a string?
8. How do you process a dictionary?
9. What is an accumulator?
10. What is the difference between a counter and accumulator?
11. What does break do?
12. What does continue do?
13. What does pass do?
14. What is a nested loop?
15. What is enumerate()?
16. What is zip()?
17. How does loop else work?
18. What is a list comprehension?
19. Why can nested loops be computationally expensive?
20. How are loops used in AI engineering?

**Assessment target:** 80% or higher.

# 28. LESSON COMPLETION CHECKLIST

- [ ] Understand iteration.
- [ ] Understand for loops.
- [ ] Understand while loops.
- [ ] Understand range().
- [ ] Iterate through strings.
- [ ] Iterate through lists.
- [ ] Iterate through tuples.
- [ ] Iterate through dictionaries.
- [ ] Iterate through sets.
- [ ] Combine loops with conditions.
- [ ] Use counters and accumulators.
- [ ] Calculate totals and averages.
- [ ] Find maximum and minimum values.
- [ ] Write nested loops.
- [ ] Understand break.
- [ ] Understand continue.
- [ ] Understand pass.
- [ ] Use enumerate().
- [ ] Use zip().
- [ ] Understand loop else.
- [ ] Write list comprehensions.
- [ ] Understand infinite loops.
- [ ] Complete five practical projects.
- [ ] Complete 20 independent exercises.
- [ ] Complete the knowledge assessment.
- [ ] Update the daily learning log.

# 29. REQUIRED DELIVERABLES

All main lesson content must remain organised in the
appropriate lesson folders.

    MONTH-01-PYTHON/
    |
    |-- 01-LESSONS/
    |   |-- lesson_3.md
    |
    |-- 04-PYTHON-CODE/
    |   |-- lesson_3.py
    |
    |-- 05-EXERCISES/
    |-- 06-PRACTICAL-PROJECTS/
    |-- 07-ASSESSMENTS/
    |-- 08-CERTIFICATES/
    |-- 09-RESOURCES/

Do not create separate Python files for individual examples.
Keep all main lesson examples together in lesson_3.py.

# 30. NEXT LESSON

## LESSON 04 — DICTIONARIES AND SETS

Next topics:

- Dictionary fundamentals.
- Creating dictionaries.
- Accessing dictionary values.
- Adding and updating entries.
- Removing entries.
- Dictionary methods.
- Nested dictionaries.
- Dictionary iteration.
- Dictionary comprehensions.
- Set fundamentals.
- Creating sets.
- Adding and removing elements.
- Set operations.
- Union.
- Intersection.
- Difference.
- Symmetric difference.
- Practical data-processing applications.

We will learn how to organise structured information
and work with unique collections of data.

---

# FINAL LESSON OBJECTIVE

By completing Lesson 03, I should be able to write
programs that repeat instructions efficiently, process
collections of information, perform calculations,
filter datasets and implement repeated operations.

I should understand how loops form the foundation
of data processing, model training, batch processing
and automated AI workflows.

**Engineering principle: Write one instruction correctly,
then learn how to repeat it intelligently.**

**Programme:** AI Systems Engineering — 14 Months  
**Month:** 01 — Python Programming  
**Lesson:** 03 — Loops and Iteration  
**Status:** In Progress
