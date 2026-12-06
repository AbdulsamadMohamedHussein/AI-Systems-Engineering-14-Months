
# PYTHON DAY 11: EXCEPTION HANDLING

## AI SYSTEMS ENGINEERING - 14 MONTHS

**Student:** Abdulsamad Mohamed Hussein  
**Month:** 01 - Python Programming  
**Day:** 11  
**Topic:** Exception Handling  
**Level:** Beginner to Intermediate

---

# 1. Introduction to Exception Handling

Exception handling is one of the most important concepts
in Python programming.

A program can encounter unexpected situations while
running.

Examples include:

- Dividing a number by zero.
- Opening a file that does not exist.
- Converting invalid text into an integer.
- Accessing a dictionary key that is missing.
- Accessing a list position that does not exist.
- Receiving unexpected input from a user.

Without proper exception handling, these situations
can terminate a program unexpectedly.

Exception handling allows developers to detect,
manage, and respond to errors.

## Why is exception handling important?

1. It improves program reliability.
2. It prevents unexpected crashes.
3. It improves user experience.
4. It helps developers debug applications.
5. It protects important operations.
6. It makes software easier to maintain.
7. It improves data processing reliability.

---

# 2. Understanding Errors

Python errors can be divided into different categories.

## 2.1 Syntax Errors

Syntax errors occur when Python code does not follow
the correct language structure.

Example:

    if 10 > 5
        print("Correct")

The colon is missing.

Correct version:

    if 10 > 5:
        print("Correct")

## 2.2 Runtime Errors

Runtime errors occur while a program is executing.

Example:

    number = 10
    result = number / 0

Python raises ZeroDivisionError.

## 2.3 Logical Errors

Logical errors occur when a program executes but
produces an incorrect result.

Example:

    length = 10
    width = 5

    area = length + width

The program runs, but the correct formula is:

    area = length * width

Logical errors require careful testing and reasoning.

---

# 3. What Is an Exception?

An exception is an event that interrupts the normal
execution of a Python program.

Python provides several built-in exception classes.

Important examples:

| Exception | Meaning |
|---|---|
| ZeroDivisionError | Division by zero |
| ValueError | Invalid value |
| TypeError | Incorrect data type operation |
| NameError | Undefined variable |
| IndexError | Invalid sequence index |
| KeyError | Missing dictionary key |
| FileNotFoundError | File does not exist |
| PermissionError | Insufficient access permission |
| ImportError | Import operation failed |
| AttributeError | Missing object attribute |
| ModuleNotFoundError | Module cannot be found |

Understanding these exceptions helps developers
identify the cause of problems.

---

# 4. The try Statement

The try statement contains code that might generate
an exception.

Structure:

    try:
        # Code that might fail

    except:
        # Error handling

Example:

    try:
        number = 10 / 2
        print(number)

    except ZeroDivisionError:
        print("Cannot divide by zero.")

The try block executes first.

If the operation succeeds, Python continues normally.

If an exception occurs, Python searches for a matching
except handler.

---

# 5. The except Statement

The except statement handles an exception.

Example:

    try:
        number = int("Python")

    except ValueError:
        print("Invalid integer.")

The conversion fails because Python cannot convert
the word Python into an integer.

The except block handles the problem.

## Why specify exception types?

Avoid catching every possible error unnecessarily.

Better:

    except ValueError:
        print("Invalid value.")

Less precise:

    except:
        print("Something went wrong.")

Specific exception handling makes debugging easier.

---

# 6. Handling Multiple Exceptions

A program can encounter different types of errors.

Example:

    try:
        number = int(input("Enter a number: "))
        result = 100 / number

    except ValueError:
        print("Enter a valid integer.")

    except ZeroDivisionError:
        print("Zero is not allowed.")

Each exception has its own handler.

This improves the accuracy of error messages.

---

# 7. Exception Objects

Python allows developers to capture exception objects.

Example:

    try:
        number = int("hello")

    except ValueError as error:
        print(error)

The variable error contains information about
the exception.

This is useful when investigating unexpected behavior.

---

# 8. The else Block

The else block executes when the try block completes
without raising an exception.

Structure:

    try:
        # Risky operation

    except ValueError:
        # Handle error

    else:
        # Successful operation

Example:

    try:
        number = int("100")

    except ValueError:
        print("Conversion failed.")

    else:
        print("Conversion successful.")

The else block helps separate successful operations
from error handling.

---

# 9. The finally Block

The finally block executes when the try statement
finishes, whether an exception occurred or not.

Example:

    try:
        print("Starting operation.")

    except Exception as error:
        print(error)

    finally:
        print("Operation finished.")

Common uses:

- Cleanup operations.
- Releasing resources.
- Closing manually managed connections.
- Completing final operations.

The with statement is generally preferred for
managing files and other context-managed resources.

---

# 10. Combining try, except, else and finally

All four components can work together.

Example:

    try:
        number = int("50")
        result = 100 / number

    except ValueError:
        print("Invalid number.")

    except ZeroDivisionError:
        print("Cannot divide by zero.")

    else:
        print("Result:", result)

    finally:
        print("Calculation completed.")

Execution order:

1. Python enters try.
2. An exception is checked for.
3. A matching except handler runs if necessary.
4. Else runs when try succeeds.
5. Finally runs when the statement finishes.

---

# 11. Raising Exceptions

The raise keyword allows programmers to generate
exceptions intentionally.

Example:

    age = -5

    if age < 0:
        raise ValueError("Age cannot be negative.")

Why use raise?

- Enforce business rules.
- Validate input.
- Prevent invalid operations.
- Protect data integrity.
- Make program behavior predictable.

Raising exceptions is an important part of
professional software development.

---

# 12. Custom Exceptions

Python allows programmers to define their own
exception classes.

Example:

    class InvalidAgeError(Exception):
        pass

Usage:

    def validate_age(age):

        if age < 0:
            raise InvalidAgeError(
                "Age cannot be negative."
            )

        return True

    try:
        validate_age(-10)

    except InvalidAgeError as error:
        print(error)

Custom exceptions are especially useful in
large applications.

Examples:

- InvalidStudentError
- InsufficientBalanceError
- InvalidConfigurationError
- AuthenticationError
- DataValidationError

---

# 13. Input Validation

Input validation checks whether supplied data
meets the requirements of an application.

Examples:

- Names should not be empty.
- Ages should be valid.
- Marks should be between 0 and 100.
- Prices should not be negative.
- Email addresses should have an expected format.
- Required fields should contain values.

Example:

    def validate_marks(marks):

        if not isinstance(marks, (int, float)):
            raise TypeError("Marks must be numeric.")

        if marks < 0 or marks > 100:
            raise ValueError(
                "Marks must be between 0 and 100."
            )

        return True

Input validation prevents invalid data from
entering important parts of a program.

---

# 14. File Exception Handling

Files can generate several exceptions.

Examples:

- FileNotFoundError
- PermissionError
- IsADirectoryError
- OSError

Example:

    try:
        with open("data.txt", "r") as file:
            content = file.read()

    except FileNotFoundError:
        print("File not found.")

    except PermissionError:
        print("Permission denied.")

The with statement manages the file resource
and closes it automatically.

This connects today's lesson with Day 10:
File Handling.

---

# 15. Defensive Programming

Defensive programming means writing code that
anticipates invalid input and unexpected conditions.

Important principles:

1. Validate input.
2. Check data types.
3. Check numerical boundaries.
4. Handle expected exceptions.
5. Avoid unnecessary assumptions.
6. Use meaningful error messages.
7. Test unusual conditions.
8. Protect important operations.

Example:

    def calculate_discount(price, discount):

        if price < 0:
            raise ValueError("Invalid price.")

        if discount < 0 or discount > 100:
            raise ValueError("Invalid discount.")

        return price - (price * discount / 100)

Defensive programming is essential for dependable
AI applications and production software.

---

# 16. Assertions

Assertions are statements used to check assumptions
during development.

Example:

    age = 20

    assert age >= 0, "Age cannot be negative."

If the condition is false, Python raises
AssertionError.

Important:

Assertions should not replace normal input validation.
They can be disabled when Python runs with optimization.

---

# 17. Logging Errors

Logging allows applications to record important
events and errors.

Python provides the logging module.

Example:

    import logging

    logging.basicConfig(level=logging.INFO)

    logging.info("Application started.")

    try:
        result = 10 / 0

    except ZeroDivisionError:
        logging.exception("Calculation failed.")

Logging levels include:

- DEBUG
- INFO
- WARNING
- ERROR
- CRITICAL

Logging is useful for debugging larger applications
and monitoring software systems.

---

# 18. Exception Handling in AI Engineering

Exception handling becomes especially important
when building artificial intelligence applications.

Consider an AI application that receives data,
processes it, and generates predictions.

Possible problems include:

1. Missing datasets.
2. Invalid numerical values.
3. Incorrect image formats.
4. Missing model files.
5. Invalid configuration settings.
6. Failed API requests.
7. Unexpected input dimensions.
8. Missing dependencies.
9. Invalid model parameters.
10. Data preprocessing failures.

A reliable AI engineer must anticipate and handle
these situations.

Example:

    def validate_image_dimensions(width, height):

        if width <= 0 or height <= 0:
            raise ValueError(
                "Image dimensions must be positive."
            )

        return True

This idea will become important when we study
computer vision and deep learning.

---

# 19. Practical Project: Student Result Management

Build a small application that:

1. Accepts student names.
2. Accepts student marks.
3. Validates marks.
4. Calculates grades.
5. Handles invalid input.
6. Displays student results.
7. Uses custom exceptions.

Suggested grading:

| Marks | Grade |
|---|---|
| 80–100 | A |
| 70–79 | B |
| 60–69 | C |
| 50–59 | D |
| 0–49 | F |

The project combines:

- Functions
- Classes
- Conditional statements
- Exception handling
- Input validation
- Object-oriented programming

---

# 20. Day 11 Practical Exercises

## Beginner Exercises

1. Handle division by zero.
2. Convert a string into an integer safely.
3. Handle invalid user input.
4. Handle a missing file.
5. Handle an invalid list index.
6. Handle a missing dictionary key.
7. Use try and finally.
8. Use try, except and else.

## Intermediate Exercises

9. Create a safe calculator.
10. Create an age validation function.
11. Build a marks validation system.
12. Create a custom exception.
13. Build a safe file reader.
14. Create a bank withdrawal validator.
15. Build an email validation function.
16. Use logging to record errors.

## Advanced Exercises

17. Build a student registration system.
18. Build a student result management application.
19. Create a reusable validation module.
20. Design a robust data processing pipeline.

---

# 21. Interview Questions

1. What is an exception in Python?
2. What is the difference between an error and an exception?
3. What is the purpose of try?
4. What does except do?
5. What is the purpose of finally?
6. When does else execute?
7. What does raise do?
8. What is a custom exception?
9. What is the difference between ValueError and TypeError?
10. Why should broad exception handling be avoided?
11. What is defensive programming?
12. What is the purpose of logging?
13. How does Python handle multiple exceptions?
14. What is the difference between assert and raise?
15. Why is exception handling important in AI systems?

---

# 22. Important Python Concepts to Remember

| Concept | Purpose |
|---|---|
| try | Tests potentially failing operations |
| except | Handles exceptions |
| else | Runs after successful try |
| finally | Performs final cleanup |
| raise | Generates an exception |
| Exception | Base class for most built-in exceptions |
| Custom exception | Defines application-specific errors |
| assert | Checks development assumptions |
| logging | Records application events |
| with | Manages resources safely |

---

# 23. Day 11 Learning Checklist

- [ ] Understand errors and exceptions.
- [ ] Understand syntax and runtime errors.
- [ ] Practice try and except.
- [ ] Handle multiple exceptions.
- [ ] Understand exception objects.
- [ ] Use else and finally.
- [ ] Practice raise.
- [ ] Create custom exceptions.
- [ ] Validate user input.
- [ ] Handle file errors.
- [ ] Understand defensive programming.
- [ ] Practice assertions.
- [ ] Learn basic logging.
- [ ] Complete the student result project.
- [ ] Solve the 20 exercises.
- [ ] Answer the interview questions.

---

# 24. Connection to Our AI Engineering Roadmap

Exception handling is a foundation for future topics.

| Future Topic | How Exception Handling Helps |
|---|---|
| NumPy | Validate numerical operations |
| Pandas | Handle missing and invalid data |
| Machine Learning | Protect training pipelines |
| Deep Learning | Handle tensor and model errors |
| PyTorch | Validate model inputs |
| Computer Vision | Handle image loading failures |
| LLM Engineering | Handle API and configuration errors |
| RAG Systems | Handle document processing failures |
| AI Agents | Manage tool and execution failures |
| Production AI | Improve system reliability |

---

# 25. Day 11 Final Summary

Today we learned how to write programs that
respond intelligently to unexpected situations.

We studied:

- Errors and exceptions
- try and except
- Multiple exception handling
- else and finally
- Raising exceptions
- Custom exception classes
- Input validation
- Safe file operations
- Defensive programming
- Assertions
- Logging
- Practical software development

The goal is not simply to write code that works.

The goal is to write code that behaves responsibly
even when unexpected situations occur.

## Engineering Philosophy

Learn → Understand → Code → Experiment → Debug → Build.

**DAY 11: COMPLETED.**

"Great engineers do not only build systems that work.
They build systems that handle failure intelligently."
