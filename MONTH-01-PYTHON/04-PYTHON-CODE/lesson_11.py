
"""
============================================================
PYTHON DAY 11: EXCEPTION HANDLING
AI SYSTEMS ENGINEERING - 14 MONTHS
============================================================

Topics:
1. Understanding errors
2. Syntax errors and runtime errors
3. try and except
4. Multiple exceptions
5. else and finally
6. Raising exceptions
7. Custom exceptions
8. Input validation
9. Safe file handling
10. Defensive programming
11. Debugging
12. Practical mini-project

Author: Abdulsamad Mohamed Hussein
"""

# ==========================================================
# SECTION 1: INTRODUCTION TO ERRORS
# ==========================================================

print("\nDAY 11: EXCEPTION HANDLING")
print("=" * 60)

# An error is a problem that prevents a program
# from behaving as expected.

# Example of a runtime error:
# print(10 / 0)

# The statement above raises ZeroDivisionError.

# Example of a NameError:
# print(student_name)

# Example of a TypeError:
# print("Age: " + 20)

# Example of a ValueError:
# int("hello")

# ==========================================================
# SECTION 2: BASIC TRY AND EXCEPT
# ==========================================================

print("\nSECTION 2: BASIC TRY AND EXCEPT")

try:
    number = 10
    result = number / 2
    print("Result:", result)

except ZeroDivisionError:
    print("You cannot divide by zero.")

# The try block contains code that might fail.
# The except block handles a matching exception.

# ==========================================================
# SECTION 3: HANDLING DIVISION ERRORS
# ==========================================================

print("\nSECTION 3: SAFE DIVISION")

def safe_division(first_number, second_number):
    """
    Divide two numbers safely.
    """

    try:
        result = first_number / second_number
        return result

    except ZeroDivisionError:
        return "Error: Division by zero is not allowed."

print(safe_division(20, 5))
print(safe_division(20, 0))
print(safe_division(100, 4))

# ==========================================================
# SECTION 4: HANDLING MULTIPLE EXCEPTIONS
# ==========================================================

print("\nSECTION 4: MULTIPLE EXCEPTIONS")

def convert_to_integer(value):

    try:
        number = int(value)
        return number

    except ValueError:
        return "Invalid value: Enter a valid integer."

    except TypeError:
        return "Invalid type: A string or number is expected."

print(convert_to_integer("100"))
print(convert_to_integer("Python"))
print(convert_to_integer(45))

# ==========================================================
# SECTION 5: USING EXCEPTION OBJECTS
# ==========================================================

print("\nSECTION 5: EXCEPTION OBJECTS")

try:
    number = int("Python")

except ValueError as error:
    print("An error occurred:")
    print(error)

# 'as error' allows us to inspect the exception message.

# ==========================================================
# SECTION 6: THE ELSE BLOCK
# ==========================================================

print("\nSECTION 6: ELSE BLOCK")

try:
    number = int("250")

except ValueError:
    print("Conversion failed.")

else:
    print("Conversion successful!")
    print("Number:", number)

# ELSE runs only when the TRY block succeeds.

# ==========================================================
# SECTION 7: THE FINALLY BLOCK
# ==========================================================

print("\nSECTION 7: FINALLY BLOCK")

try:
    print("Opening a resource.")
    result = 50 / 5
    print("Result:", result)

except ZeroDivisionError:
    print("Division error.")

finally:
    print("Cleanup operation completed.")

# FINALLY normally executes whether an exception
# occurred or not.

# ==========================================================
# SECTION 8: COMBINING TRY, EXCEPT, ELSE AND FINALLY
# ==========================================================

print("\nSECTION 8: COMPLETE EXCEPTION STRUCTURE")

def calculate_average(total, count):

    try:
        average = total / count

    except ZeroDivisionError:
        print("Cannot calculate average with zero items.")

    else:
        print("Average:", average)

    finally:
        print("Average calculation finished.")

calculate_average(100, 5)
calculate_average(100, 0)

# ==========================================================
# SECTION 9: HANDLING TYPE ERRORS
# ==========================================================

print("\nSECTION 9: TYPE ERRORS")

def add_numbers(a, b):

    try:
        return a + b

    except TypeError as error:
        print("Type error:", error)
        return None

print(add_numbers(10, 20))
print(add_numbers("Python", " Programming"))
print(add_numbers(10, "Python"))

# ==========================================================
# SECTION 10: HANDLING VALUE ERRORS
# ==========================================================

print("\nSECTION 10: VALUE ERRORS")

def get_age_from_text(age_text):

    try:
        age = int(age_text)

        if age < 0:
            raise ValueError("Age cannot be negative.")

        return age

    except ValueError as error:
        print("Age validation failed:", error)
        return None

print(get_age_from_text("21"))
print(get_age_from_text("hello"))
print(get_age_from_text("-5"))

# ==========================================================
# SECTION 11: HANDLING INDEX ERRORS
# ==========================================================

print("\nSECTION 11: INDEX ERRORS")

students = ["Ali", "John", "Mary"]

try:
    print(students[10])

except IndexError:
    print("Student index does not exist.")

# ==========================================================
# SECTION 12: HANDLING KEY ERRORS
# ==========================================================

print("\nSECTION 12: KEY ERRORS")

student = {
    "name": "Abdulsamad",
    "course": "Artificial Intelligence",
    "year": 1
}

try:
    print(student["university"])

except KeyError:
    print("The requested key does not exist.")

# Safer alternative:

print(student.get("university", "Not specified"))

# ==========================================================
# SECTION 13: HANDLING FILE ERRORS
# ==========================================================

print("\nSECTION 13: FILE ERRORS")

filename = "day11_example.txt"

try:
    with open(filename, "r", encoding="utf-8") as file:
        content = file.read()
        print(content)

except FileNotFoundError:
    print("The requested file does not exist.")

except PermissionError:
    print("You do not have permission to access this file.")

# ==========================================================
# SECTION 14: CREATING A FILE SAFELY
# ==========================================================

print("\nSECTION 14: SAFE FILE CREATION")

try:
    with open(
        "day11_output.txt",
        "w",
        encoding="utf-8"
    ) as file:

        file.write("Python Day 11\n")
        file.write("Exception Handling\n")
        file.write("Learning AI Engineering\n")

    print("File created successfully.")

except OSError as error:
    print("File operation failed:", error)

# ==========================================================
# SECTION 15: RAISING EXCEPTIONS
# ==========================================================

print("\nSECTION 15: RAISE")

def withdraw_money(balance, amount):

    if amount <= 0:
        raise ValueError("Withdrawal must be positive.")

    if amount > balance:
        raise ValueError("Insufficient balance.")

    return balance - amount

try:
    new_balance = withdraw_money(1000, 300)
    print("Remaining balance:", new_balance)

except ValueError as error:
    print("Transaction failed:", error)

# RAISE allows a programmer to trigger an exception
# when a rule is violated.

# ==========================================================
# SECTION 16: CUSTOM EXCEPTIONS
# ==========================================================

print("\nSECTION 16: CUSTOM EXCEPTIONS")

class InvalidStudentAgeError(Exception):
    """Raised when a student age is invalid."""
    pass


def register_student(name, age):

    if not name.strip():
        raise ValueError("Student name cannot be empty.")

    if age < 0:
        raise InvalidStudentAgeError(
            "Student age cannot be negative."
        )

    if age > 120:
        raise InvalidStudentAgeError(
            "Student age is outside the accepted range."
        )

    return {
        "name": name,
        "age": age
    }


try:
    student_record = register_student("Abdulsamad", 20)
    print(student_record)

except InvalidStudentAgeError as error:
    print("Registration error:", error)

except ValueError as error:
    print("Input error:", error)

# ==========================================================
# SECTION 17: INPUT VALIDATION
# ==========================================================

print("\nSECTION 17: INPUT VALIDATION")

def validate_email(email):

    if not isinstance(email, str):
        raise TypeError("Email must be a string.")

    if not email.strip():
        raise ValueError("Email cannot be empty.")

    if "@" not in email or "." not in email:
        raise ValueError("Email format is invalid.")

    return True


emails = [
    "student@gmail.com",
    "invalid-email",
    "",
]

for email in emails:

    try:
        validate_email(email)
        print(email, "is valid.")

    except (ValueError, TypeError) as error:
        print(email, "is invalid:", error)

# ==========================================================
# SECTION 18: SAFE INTEGER INPUT
# ==========================================================

print("\nSECTION 18: SAFE INTEGER CONVERSION")

def safe_integer(value):

    try:
        return int(value)

    except (ValueError, TypeError):
        return None


test_values = ["10", "25", "hello", None, "100"]

for value in test_values:

    result = safe_integer(value)

    if result is None:
        print(value, "could not be converted.")

    else:
        print(value, "converted to", result)

# ==========================================================
# SECTION 19: DEFENSIVE PROGRAMMING
# ==========================================================

print("\nSECTION 19: DEFENSIVE PROGRAMMING")

def calculate_discount(price, percentage):

    if not isinstance(price, (int, float)):
        raise TypeError("Price must be numeric.")

    if not isinstance(percentage, (int, float)):
        raise TypeError("Percentage must be numeric.")

    if price < 0:
        raise ValueError("Price cannot be negative.")

    if not 0 <= percentage <= 100:
        raise ValueError("Discount must be between 0 and 100.")

    discount = price * percentage / 100

    return price - discount


try:
    final_price = calculate_discount(1000, 15)
    print("Final price:", final_price)

except (TypeError, ValueError) as error:
    print("Calculation failed:", error)

# ==========================================================
# SECTION 20: HANDLING NESTED EXCEPTIONS
# ==========================================================

print("\nSECTION 20: NESTED EXCEPTIONS")

def process_data(data):

    try:
        try:
            number = int(data)

        except ValueError:
            print("Inner handler: Invalid number.")
            raise

        result = number * 2
        return result

    except ValueError:
        print("Outer handler: Data processing failed.")
        return None


print(process_data("25"))
print(process_data("Python"))

# ==========================================================
# SECTION 21: USING ASSERTIONS
# ==========================================================

print("\nSECTION 21: ASSERTIONS")

def calculate_square(number):

    assert isinstance(number, (int, float)), (
        "Input must be numeric."
    )

    return number ** 2


print(calculate_square(5))

# Assertions are useful for internal assumptions.
# Do not use them as a replacement for user input validation.

# ==========================================================
# SECTION 22: LOGGING ERRORS
# ==========================================================

print("\nSECTION 22: LOGGING")

import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s"
)

def divide_with_logging(a, b):

    try:
        result = a / b
        logging.info("Division completed successfully.")
        return result

    except ZeroDivisionError:
        logging.exception("Division operation failed.")
        return None


print(divide_with_logging(20, 4))
print(divide_with_logging(20, 0))

# ==========================================================
# SECTION 23: PRACTICAL PROJECT
# STUDENT RESULT MANAGEMENT SYSTEM
# ==========================================================

print("\nSECTION 23: STUDENT RESULT SYSTEM")

class StudentResultError(Exception):
    pass


class Student:

    def __init__(self, name, marks):

        self.name = name
        self.marks = self.validate_marks(marks)

    def validate_marks(self, marks):

        if not isinstance(marks, (int, float)):
            raise TypeError("Marks must be numeric.")

        if marks < 0 or marks > 100:
            raise StudentResultError(
                "Marks must be between 0 and 100."
            )

        return marks

    def get_grade(self):

        if self.marks >= 80:
            return "A"

        elif self.marks >= 70:
            return "B"

        elif self.marks >= 60:
            return "C"

        elif self.marks >= 50:
            return "D"

        return "F"

    def display_result(self):

        print("\nSTUDENT RESULT")
        print("-" * 30)
        print("Name:", self.name)
        print("Marks:", self.marks)
        print("Grade:", self.get_grade())


try:

    student1 = Student("Abdulsamad", 88)
    student1.display_result()

except (TypeError, StudentResultError) as error:
    print("Student result error:", error)

# ==========================================================
# SECTION 24: TESTING DIFFERENT STUDENT RECORDS
# ==========================================================

print("\nSECTION 24: STUDENT TESTING")

student_records = [
    ("Ali", 90),
    ("Mary", 75),
    ("John", 62),
    ("Peter", 45),
    ("David", 110),
    ("Sarah", -5),
]

for name, marks in student_records:

    try:
        student = Student(name, marks)
        print(
            name,
            "| Marks:", marks,
            "| Grade:", student.get_grade()
        )

    except (TypeError, StudentResultError) as error:
        print(name, "| ERROR:", error)

# ==========================================================
# SECTION 25: GENERAL EXCEPTION HANDLING
# ==========================================================

print("\nSECTION 25: GENERAL EXCEPTION HANDLING")

try:
    result = 100 / 0

except Exception as error:
    print("Unexpected error:", error)

# Catch specific exceptions whenever possible.
# Broad Exception handling should be used carefully.

# ==========================================================
# SECTION 26: EXCEPTION HANDLING PRACTICE
# ==========================================================

print("\nSECTION 26: PRACTICE EXERCISES")

# Exercise 1:
# Create a function that safely divides two numbers.

# Exercise 2:
# Convert a list of strings into integers.
# Handle invalid values.

# Exercise 3:
# Create a function that validates a person's age.

# Exercise 4:
# Open a file and handle FileNotFoundError.

# Exercise 5:
# Create a custom exception for invalid marks.

# Exercise 6:
# Create a bank withdrawal function.
# Prevent negative withdrawals and overdrafts.

# Exercise 7:
# Create a student registration system.
# Validate student names and ages.

# Exercise 8:
# Write an error message to a log file.

# Exercise 9:
# Build a calculator with exception handling.

# Exercise 10:
# Build a complete student result management system.

# ==========================================================
# SECTION 27: DAY 11 SUMMARY
# ==========================================================

print("\nDAY 11 SUMMARY")
print("=" * 60)

topics = [
    "Understanding errors",
    "try and except",
    "Multiple exceptions",
    "Exception objects",
    "else and finally",
    "raise",
    "Custom exceptions",
    "Input validation",
    "Safe file handling",
    "Defensive programming",
    "Assertions",
    "Logging",
    "Practical projects",
]

for index, topic in enumerate(topics, start=1):
    print(f"{index}. {topic}")

print("\nDAY 11 EXECUTION COMPLETED SUCCESSFULLY!")
print("Learn -> Understand -> Code -> Experiment -> Build.")
