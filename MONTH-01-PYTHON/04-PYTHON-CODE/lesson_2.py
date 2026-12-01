
# =============================================================================
# MONTH 01 - LESSON 02
# PYTHON CONDITIONAL STATEMENTS AND DECISION-MAKING
# =============================================================================
#
# Programme: AI Systems Engineering
# Module: Programming Foundations
# Lesson: 02
#
# OBJECTIVE:
# Learn how Python makes decisions using conditions and logical expressions.
#
# HOW TO STUDY:
# 1. Read the comments.
# 2. Run the code.
# 3. Study the output.
# 4. Change the values and observe the results.
# 5. Complete the exercises at the bottom.
#
# ALL LESSON 02 CODE EXAMPLES ARE IN THIS SINGLE FILE.
#
# =============================================================================


# =============================================================================
# SECTION 01: INTRODUCTION TO BOOLEAN LOGIC
# =============================================================================

# Boolean logic is the foundation of decision-making in Python.
#
# A Boolean value has only two possible states:
#
# True
# False
#
# Python evaluates conditions and produces Boolean results.

is_student = True
is_graduated = False

print("Is student:", is_student)
print("Is graduated:", is_graduated)

# Example: comparing two numbers.

print(10 > 5)       # True
print(10 < 5)       # False
print(10 == 10)     # True
print(10 != 10)     # False

# The type() function confirms the result is Boolean.

result = 10 > 5

print(result)
print(type(result))


# =============================================================================
# SECTION 02: THE IF STATEMENT
# =============================================================================

# An if statement executes a block of code when a condition is True.
#
# SYNTAX:
#
# if condition:
#     instruction
#
# The colon indicates the beginning of the block.
# Indentation identifies the instructions belonging to the block.

age = 25

if age >= 18:
    print("You are an adult.")

# The condition age >= 18 evaluates to True.
# Therefore, Python executes the indented print statement.

# Example 2: examination eligibility.

score = 75

if score >= 50:
    print("Congratulations! You passed.")

# Example 3: checking account balance.

balance = 1000

if balance > 0:
    print("Your account has a positive balance.")

# Example 4: checking temperature.

temperature = 38

if temperature >= 37.5:
    print("Temperature is above the illustrative threshold.")

# Note: This is a programming example, not a medical diagnosis.


# =============================================================================
# SECTION 03: THE IF-ELSE STATEMENT
# =============================================================================

# An if-else statement provides two possible paths.
#
# if condition:
#     instruction when True
# else:
#     instruction when False

score = 45

if score >= 50:
    print("Student passed.")
else:
    print("Student failed.")

# Because 45 is less than 50, Python executes the else block.

# Example 2: positive or non-positive balance.

balance = 0

if balance > 0:
    print("Positive balance.")
else:
    print("Balance is zero or negative.")

# Example 3: checking whether a number is even or odd.

number = 17

if number % 2 == 0:
    print("The number is even.")
else:
    print("The number is odd.")

# The modulus operator (%) calculates the remainder.
# If the remainder after division by 2 is zero, the number is even.


# =============================================================================
# SECTION 04: THE IF-ELIF-ELSE STATEMENT
# =============================================================================

# elif means "else if".
#
# It allows Python to check multiple conditions.
#
# Python checks conditions from top to bottom.
# The first True condition executes its block.
# The remaining conditions are skipped.

score = 85

if score >= 90:
    print("Grade A")
elif score >= 80:
    print("Grade B")
elif score >= 70:
    print("Grade C")
elif score >= 60:
    print("Grade D")
else:
    print("Grade F")

# The score is 85.
# The first condition is False.
# The second condition is True.
# Therefore, Grade B is displayed.

# Example 2: age classification.

age = 25

if age < 13:
    print("Child")
elif age < 18:
    print("Teenager")
elif age < 60:
    print("Adult")
else:
    print("Senior adult")

# Example 3: electricity consumption classification.

units = 350

if units <= 100:
    print("Low consumption")
elif units <= 300:
    print("Moderate consumption")
elif units <= 500:
    print("High consumption")
else:
    print("Very high consumption")


# =============================================================================
# SECTION 05: UNDERSTANDING CONDITION ORDER
# =============================================================================

# The order of conditions is extremely important.
#
# Incorrect ordering can produce unexpected results.

score = 95

# This example is incorrect.

if score >= 50:
    print("Passed")
elif score >= 90:
    print("Excellent")

# Why is this incorrect?
#
# The first condition is already True for 95.
# Python executes "Passed" and skips the remaining conditions.
#
# Correct ordering:

if score >= 90:
    print("Excellent")
elif score >= 50:
    print("Passed")
else:
    print("Failed")

# Always consider the most specific or highest threshold first
# when your conditions overlap.


# =============================================================================
# SECTION 06: COMPARISON OPERATORS
# =============================================================================

# Comparison operators compare two values.
# They produce True or False.

first = 20
second = 10

# Equal to.

print(first == second)

# Not equal to.

print(first != second)

# Greater than.

print(first > second)

# Less than.

print(first < second)

# Greater than or equal to.

print(first >= second)

# Less than or equal to.

print(first <= second)

# Practical example: admission age.

applicant_age = 19
minimum_age = 18

if applicant_age >= minimum_age:
    print("Applicant meets the age requirement.")
else:
    print("Applicant does not meet the age requirement.")


# =============================================================================
# SECTION 07: LOGICAL OPERATORS - AND
# =============================================================================

# AND requires BOTH conditions to be True.
#
# Example:
# A student must have a score of at least 50
# AND attendance of at least 75%.

score = 80
attendance = 90

if score >= 50 and attendance >= 75:
    print("Student meets both requirements.")
else:
    print("Student does not meet both requirements.")

# Testing different values.

score = 80
attendance = 60

if score >= 50 and attendance >= 75:
    print("Eligible")
else:
    print("Not eligible")

# The score condition is True.
# The attendance condition is False.
# True AND False produces False.


# =============================================================================
# SECTION 08: LOGICAL OPERATORS - OR
# =============================================================================

# OR requires at least ONE condition to be True.
#
# Example:
# A customer receives a discount if they are a member
# OR their purchase exceeds 500.

is_member = False
purchase_amount = 700

if is_member or purchase_amount > 500:
    print("Customer qualifies for a discount.")
else:
    print("Customer does not qualify for a discount.")


# =============================================================================
# SECTION 09: LOGICAL OPERATORS - NOT
# =============================================================================

# NOT reverses a Boolean result.

is_blocked = False

if not is_blocked:
    print("Access is available.")
else:
    print("Access is blocked.")

# not False becomes True.
# not True becomes False.

print(not True)
print(not False)

# Example: account status.

account_active = True

if not account_active:
    print("Account is inactive.")
else:
    print("Account is active.")


# =============================================================================
# SECTION 10: COMBINING LOGICAL OPERATORS
# =============================================================================

# We can combine AND, OR and NOT.
#
# Parentheses make complicated conditions easier to understand.

age = 25
has_certificate = True
has_experience = False

if age >= 18 and (has_certificate or has_experience):
    print("Applicant meets the example requirements.")
else:
    print("Applicant does not meet the example requirements.")

# Another example.

is_admin = False
is_owner = True
is_blocked = False

if (is_admin or is_owner) and not is_blocked:
    print("Access granted.")
else:
    print("Access denied.")

# This example combines:
# OR: user is an administrator or owner.
# NOT: user is not blocked.
# AND: both overall requirements must be satisfied.


# =============================================================================
# SECTION 11: NESTED IF STATEMENTS
# =============================================================================

# A nested if statement is an if statement inside another if statement.
#
# It allows decisions to be made in stages.

age = 25
has_identification = True

if age >= 18:
    print("Age requirement satisfied.")

    if has_identification:
        print("Identification verified.")
        print("Registration approved.")
    else:
        print("Identification is required.")

else:
    print("Age requirement not satisfied.")

# How does this work?
#
# 1. Python checks the age.
# 2. If age is sufficient, it checks identification.
# 3. If both conditions are satisfied, registration is approved.
#
# Example 2: student admission.

exam_score = 85
documents_submitted = True
application_fee_paid = True

if exam_score >= 70:

    if documents_submitted:

        if application_fee_paid:
            print("Admission requirements satisfied.")
        else:
            print("Application fee is pending.")

    else:
        print("Required documents are missing.")

else:
    print("Examination requirement not satisfied.")


# =============================================================================
# SECTION 12: MEMBERSHIP OPERATORS
# =============================================================================

# Membership operators check whether a value exists in a collection.
#
# in:
# Checks whether an element exists.
#
# not in:
# Checks whether an element does not exist.

languages = ["Python", "Java", "JavaScript"]

print("Python" in languages)
print("C++" in languages)

print("C++" not in languages)

# Example: checking available courses.

available_courses = [
    "Python",
    "Machine Learning",
    "Deep Learning",
    "Data Science"
]

requested_course = "Python"

if requested_course in available_courses:
    print("Course is available.")
else:
    print("Course is unavailable.")

# Example: checking a blocked username.

blocked_users = ["user123", "admin_test", "guest"]

username = "ahmad"

if username not in blocked_users:
    print("Username is available.")
else:
    print("Username is blocked.")


# =============================================================================
# SECTION 13: IDENTITY OPERATORS
# =============================================================================

# Identity operators:
#
# is
# is not
#
# They check whether two references point to the SAME object.
#
# IMPORTANT:
# == compares values.
# is checks object identity.

first_list = [10, 20, 30]
second_list = [10, 20, 30]

print(first_list == second_list)  # True
print(first_list is second_list)  # False

# Both lists have the same contents.
# However, they are separate list objects.

third_list = first_list

print(first_list is third_list)  # True

# Both names refer to the same object.

# Recommended use:
# Use "is" when checking singleton objects such as None.

user_name = None

if user_name is None:
    print("No username has been assigned.")

# Avoid using "is" to compare ordinary strings or numbers.
# Use == for value comparisons.


# =============================================================================
# SECTION 14: TRUTHY AND FALSY VALUES
# =============================================================================

# Python can evaluate some values as True or False
# even when they are not explicitly Boolean values.
#
# These are called truthy and falsy values.

# Common falsy values:
#
# False
# None
# 0
# 0.0
# ""
# []
# ()
# {}
# set()

# Examples:

print(bool(0))
print(bool(1))
print(bool(""))
print(bool("Python"))
print(bool([]))
print(bool([10, 20]))

# Empty collections are falsy.
# Non-empty collections are generally truthy.

user_name = ""

if user_name:
    print("Username provided.")
else:
    print("Username is empty.")

# Checking a list.

students = []

if students:
    print("Student records exist.")
else:
    print("No student records found.")

# This is useful when validating data before processing it.


# =============================================================================
# SECTION 15: CHAINED COMPARISONS
# =============================================================================

# Python allows multiple comparisons to be combined naturally.

age = 25

if 18 <= age <= 60:
    print("Age falls within the specified range.")
else:
    print("Age is outside the specified range.")

# This is equivalent to:

if age >= 18 and age <= 60:
    print("Age is within range.")

# Another example: examination marks.

score = 85

if 0 <= score <= 100:
    print("Valid examination score.")
else:
    print("Invalid examination score.")


# =============================================================================
# SECTION 16: CONDITIONAL EXPRESSIONS (TERNARY OPERATORS)
# =============================================================================

# A conditional expression provides a compact way to select a value.
#
# SYNTAX:
#
# value_if_true if condition else value_if_false

age = 20

status = "Adult" if age >= 18 else "Minor"

print(status)

# Equivalent longer version:

if age >= 18:
    status = "Adult"
else:
    status = "Minor"

print(status)

# Example: pass or fail.

score = 75

result = "Pass" if score >= 50 else "Fail"

print(result)

# Example: checking whether a number is even or odd.

number = 10

result = "Even" if number % 2 == 0 else "Odd"

print(result)

# Use conditional expressions for simple decisions.
# Use normal if-else blocks when the logic becomes complicated.


# =============================================================================
# SECTION 17: MATCH-CASE STATEMENTS
# =============================================================================

# match-case was introduced in Python 3.10.
#
# It provides structured pattern matching.
#
# It is useful when a value can match several possible patterns.

day = 3

match day:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case 4:
        print("Thursday")
    case 5:
        print("Friday")
    case _:
        print("Unknown day")

# The underscore (_) acts as a wildcard/default case.

# Example 2: application menu.

choice = "profile"

match choice:
    case "home":
        print("Opening home page.")
    case "profile":
        print("Opening user profile.")
    case "settings":
        print("Opening settings.")
    case "logout":
        print("Logging out.")
    case _:
        print("Unknown application command.")

# Match-case is particularly useful when checking one value
# against several known patterns.


# =============================================================================
# SECTION 18: INPUT VALIDATION
# =============================================================================

# Input validation checks whether information provided by a user
# satisfies the requirements of an application.
#
# Example 1: checking an examination score.

score = 85

if 0 <= score <= 100:
    print("Valid examination score.")
else:
    print("Invalid examination score.")

# Example 2: checking an email format.
#
# This is a simple illustration, not complete email validation.

email = "student@example.com"

if "@" in email and "." in email:
    print("Email passes the basic format check.")
else:
    print("Email format is invalid.")

# Example 3: checking an empty username.

username = "Ahmad"

if username.strip():
    print("Username accepted.")
else:
    print("Username cannot be empty.")

# Example 4: validating a purchase amount.

purchase_amount = 250

if purchase_amount > 0:
    print("Purchase amount is valid.")
else:
    print("Purchase amount must be positive.")


# =============================================================================
# SECTION 19: PRACTICAL PROJECT 01
# STUDENT GRADING SYSTEM
# =============================================================================

# This application demonstrates:
# if, elif, else, comparisons and conditional logic.

student_name = "Ahmad"
score = 85

print("\n===== STUDENT GRADING SYSTEM =====")

print("Student:", student_name)
print("Score:", score)

if not 0 <= score <= 100:
    print("Invalid examination score.")

elif score >= 90:
    print("Grade: A")
    print("Performance: Excellent")

elif score >= 80:
    print("Grade: B")
    print("Performance: Very Good")

elif score >= 70:
    print("Grade: C")
    print("Performance: Good")

elif score >= 60:
    print("Grade: D")
    print("Performance: Satisfactory")

else:
    print("Grade: F")
    print("Performance: Needs Improvement")


# =============================================================================
# SECTION 20: PRACTICAL PROJECT 02
# UNIVERSITY ADMISSION ELIGIBILITY
# =============================================================================

# This is an illustrative admission decision system.
# Real university requirements must be configured from official policies.

applicant_age = 22
exam_score = 85
documents_submitted = True
application_fee_paid = True

print("\n===== UNIVERSITY ADMISSION SYSTEM =====")

if applicant_age < 18:
    print("Applicant does not meet the age requirement.")

elif exam_score < 70:
    print("Applicant does not meet the academic requirement.")

elif not documents_submitted:
    print("Required documents are missing.")

elif not application_fee_paid:
    print("Application fee is pending.")

else:
    print("All illustrative admission conditions are satisfied.")
    print("Application is ready for further review.")


# =============================================================================
# SECTION 21: PRACTICAL PROJECT 03
# BANKING TRANSACTION VALIDATION
# =============================================================================

# This is a basic educational simulation, not a real banking system.

account_balance = 5000
transaction_amount = 1500
account_active = True

print("\n===== TRANSACTION VALIDATION =====")

if not account_active:
    print("Transaction rejected: account inactive.")

elif transaction_amount <= 0:
    print("Transaction rejected: invalid amount.")

elif transaction_amount > account_balance:
    print("Transaction rejected: insufficient funds.")

else:
    remaining_balance = account_balance - transaction_amount

    print("Transaction approved.")
    print("Transaction amount:", transaction_amount)
    print("Remaining balance:", remaining_balance)


# =============================================================================
# SECTION 22: PRACTICAL PROJECT 04
# USER ACCESS CONTROL SIMULATION
# =============================================================================

# This demonstrates role and account-status conditions.
# It is not a complete authentication or security system.

username = "ahmad"
user_role = "admin"
account_active = True
account_blocked = False

print("\n===== USER ACCESS CONTROL =====")

if account_blocked:
    print("Access denied: account blocked.")

elif not account_active:
    print("Access denied: account inactive.")

elif user_role == "admin":
    print("Administrator access granted.")

elif user_role == "user":
    print("Standard user access granted.")

else:
    print("Access denied: unknown user role.")


# =============================================================================
# SECTION 23: PRACTICAL PROJECT 05
# SIMPLE CUSTOMER DISCOUNT SYSTEM
# =============================================================================

purchase = 800
is_member = True

print("\n===== CUSTOMER DISCOUNT SYSTEM =====")

if purchase < 0:
    print("Invalid purchase amount.")

elif is_member and purchase >= 500:
    discount = 0.20

elif is_member:
    discount = 0.10

elif purchase >= 500:
    discount = 0.05

else:
    discount = 0

discount_amount = purchase * discount
final_price = purchase - discount_amount

print("Purchase:", purchase)
print("Discount percentage:", discount * 100)
print("Discount amount:", discount_amount)
print("Final price:", final_price)


# =============================================================================
# SECTION 24: PRACTICAL PROJECT 06
# AI CONTENT CLASSIFICATION RULE ENGINE
# =============================================================================

# This is a rule-based simulation.
# It is NOT a trained machine learning model.
#
# A rule-based system uses explicitly defined conditions
# to classify information.

message = "I cannot access my account and need help."

print("\n===== AI SUPPORT CLASSIFICATION =====")

if "cannot access" in message.lower():
    category = "Account Access"

elif "payment" in message.lower():
    category = "Billing"

elif "refund" in message.lower():
    category = "Refund Request"

else:
    category = "General Support"

print("Message:", message)
print("Predicted rule-based category:", category)

# This demonstrates how simple decision rules can classify text.
#
# Later, we will learn how machine learning models can classify
# text based on patterns learned from training data.


# =============================================================================
# SECTION 25: PRACTICAL PROJECT 07
# BASIC AI DECISION SUPPORT
# =============================================================================

# This example demonstrates simple rule-based recommendations.
#
# It is an educational simulation, not a real predictive AI system.

study_hours = 5
attendance = 90
previous_score = 75

print("\n===== STUDENT LEARNING SUPPORT =====")

if not 0 <= attendance <= 100:
    recommendation = "Check attendance data."

elif not 0 <= previous_score <= 100:
    recommendation = "Check examination data."

elif study_hours < 0:
    recommendation = "Check study-hours data."

elif previous_score < 50 and attendance < 60:
    recommendation = "Recommend academic support and attendance review."

elif previous_score < 50:
    recommendation = "Recommend additional academic practice."

elif attendance < 75:
    recommendation = "Recommend improving attendance."

else:
    recommendation = "Continue current learning activities."

print("Recommendation:", recommendation)

# Important:
# A real educational decision system should use validated data,
# appropriate policies, human oversight and fairness checks.


# =============================================================================
# SECTION 26: UNDERSTANDING OPERATOR PRECEDENCE
# =============================================================================

# Python evaluates logical expressions according to precedence.
#
# A simplified order:
#
# 1. Parentheses
# 2. Comparisons and membership/identity tests
# 3. NOT
# 4. AND
# 5. OR
#
# Parentheses are recommended for complicated conditions.

a = True
b = False
c = True

result_1 = a or b and c

result_2 = (a or b) and c

print(result_1)
print(result_2)

# The results differ because parentheses change evaluation order.


# =============================================================================
# SECTION 27: DEBUGGING CONDITIONAL STATEMENTS
# =============================================================================

# Common errors when writing conditions:
#
# ERROR 1:
# Using = instead of == for comparison.
#
# ERROR 2:
# Forgetting the colon after if, elif or else.
#
# ERROR 3:
# Incorrect indentation.
#
# ERROR 4:
# Putting general conditions before more specific conditions.
#
# ERROR 5:
# Comparing incompatible data types.
#
# Example of debugging a condition:

score = 85

print("Checking score...")
print("Score:", score)
print("Is score at least 50?", score >= 50)
print("Is score at least 90?", score >= 90)

if score >= 90:
    print("Excellent")
elif score >= 50:
    print("Passed")
else:
    print("Failed")

# Printing intermediate results helps us understand
# why a particular condition was selected.


# =============================================================================
# SECTION 28: INDEPENDENT CODING EXERCISES
# =============================================================================

# EXERCISE 01:
# Create a program that checks whether a number is positive,
# negative or zero.


# EXERCISE 02:
# Ask the user for their age.
# Classify the age into the following categories:
# Child, teenager, adult or senior adult.


# EXERCISE 03:
# Create a grading system with grades A, B, C, D and F.
# Include score validation.


# EXERCISE 04:
# Check whether a number is divisible by both 3 and 5.


# EXERCISE 05:
# Create a university admission eligibility system.
# Use academic score, age and document verification.


# EXERCISE 06:
# Create a login decision simulation using a username,
# account status and user role.
# Do not use real passwords.


# EXERCISE 07:
# Create a discount system using membership and purchase amount.


# EXERCISE 08:
# Use membership operators to check whether a requested
# course exists in an available course list.


# EXERCISE 09:
# Use a conditional expression to determine whether
# a number is even or odd.


# EXERCISE 10:
# Create a match-case application menu with at least
# five different menu choices.


# EXERCISE 11:
# Create a rule-based customer support classification system.


# EXERCISE 12:
# Create a simple student support recommendation system
# using attendance and examination scores.


# =============================================================================
# SECTION 29: FINAL LESSON SUMMARY
# =============================================================================

print("\n===== LESSON 02 COMPLETED =====")

print("Topic: Conditional Statements and Decision-Making")

print("Main concepts:")
print("- Boolean logic")
print("- if, elif and else")
print("- Nested conditions")
print("- Comparison operators")
print("- Logical operators")
print("- Membership operators")
print("- Identity operators")
print("- Truthy and falsy values")
print("- Conditional expressions")
print("- Match-case")
print("- Input validation")
print("- Rule-based decision systems")

print("\nNext lesson: LOOPS AND ITERATION")

# =============================================================================
# END OF LESSON 02
# =============================================================================
