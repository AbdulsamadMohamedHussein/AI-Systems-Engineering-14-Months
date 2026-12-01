
# MONTH 01 — LESSON 02
# PYTHON CONDITIONAL STATEMENTS AND DECISION-MAKING

**Programme:** 14-Month AI Systems Engineering  
**Module:** Programming Foundations  
**Lesson:** 02  
**Level:** Intermediate Foundations  
**Estimated Duration:** 3–4 Hours  
**Practical File:** lesson_2.py

---

# 1. LESSON OVERVIEW

In Lesson 01, we studied Python fundamentals, including variables,
data types, strings, lists, tuples, operators and basic calculations.

In this lesson, we introduce conditional statements.

Conditional statements allow programs to make decisions
based on conditions.

They are essential in software engineering because applications
frequently need to evaluate information and select an appropriate
action.

Examples include:

- Checking whether a student passed an examination.
- Determining whether an applicant meets admission requirements.
- Validating financial transactions.
- Controlling access to software applications.
- Classifying customer support requests.
- Determining whether data meets quality requirements.
- Implementing rule-based AI systems.

The objective is to understand how Python evaluates conditions
and executes different instructions depending on the results.

# 2. LEARNING OBJECTIVES

By completing this lesson, I should be able to:

1. Explain Boolean logic.
2. Understand True and False values.
3. Write if statements.
4. Write if-else statements.
5. Write if-elif-else statements.
6. Develop nested conditional statements.
7. Apply comparison operators.
8. Combine conditions using logical operators.
9. Understand membership operators.
10. Understand identity operators.
11. Identify truthy and falsy values.
12. Write conditional expressions.
13. Use chained comparisons.
14. Implement match-case statements.
15. Validate user input.
16. Develop rule-based decision systems.
17. Apply conditional logic to AI engineering examples.
18. Debug conditional statements.

# 3. BOOLEAN LOGIC

## 3.1 What is Boolean logic?

Boolean logic is a system of reasoning involving two possible
logical values:

- True
- False

Python represents these values using the Boolean data type (bool).

Example:

    is_active = True
    is_blocked = False

Boolean logic is fundamental to programming because
computers frequently need to determine whether a condition
is satisfied.

## 3.2 Boolean expressions

A Boolean expression is an expression that evaluates
to True or False.

Example:

    10 > 5

Result:

    True

Another example:

    10 < 5

Result:

    False

Boolean expressions are the foundation of conditional statements.

# 4. THE IF STATEMENT

## 4.1 Definition

The if statement executes a block of code when a specified
condition evaluates to True.

Syntax:

    if condition:
        instruction

Example:

    age = 25

    if age >= 18:
        print("Adult")

Explanation:

1. Python reads the variable age.
2. It evaluates age >= 18.
3. The expression returns True.
4. Python executes the indented instruction.

If the condition is False, the block is skipped.

## 4.2 Applications

The if statement is useful for:

- Checking eligibility.
- Validating information.
- Testing whether data exists.
- Checking account status.
- Applying business rules.

# 5. THE IF-ELSE STATEMENT

## 5.1 Definition

The if-else statement provides two alternative execution paths.

Syntax:

    if condition:
        instruction_if_true
    else:
        instruction_if_false

Example:

    score = 45

    if score >= 50:
        print("Passed")
    else:
        print("Failed")

If the condition is True, Python executes the if block.

If the condition is False, Python executes the else block.

## 5.2 When to use if-else

Use if-else when a program must select between two alternatives.

Examples:

- Pass or fail.
- Approved or rejected.
- Active or inactive.
- Available or unavailable.

# 6. THE IF-ELIF-ELSE STATEMENT

## 6.1 Definition

The elif statement means "else if".

It allows multiple conditions to be evaluated.

Syntax:

    if condition_1:
        instruction_1
    elif condition_2:
        instruction_2
    elif condition_3:
        instruction_3
    else:
        default_instruction

Python evaluates the conditions from top to bottom.

The first condition that evaluates to True determines
which block executes.

## 6.2 Example: grading system

    score = 85

    if score >= 90:
        print("A")
    elif score >= 80:
        print("B")
    elif score >= 70:
        print("C")
    else:
        print("F")

The result is B.

## 6.3 Importance of condition order

Condition order matters.

For example:

    if score >= 50:
        print("Passed")
    elif score >= 90:
        print("Excellent")

This is incorrect for the intended grading logic.

A score of 95 satisfies the first condition.
Therefore, Python never reaches the second condition.

The correct arrangement is:

    if score >= 90:
        print("Excellent")
    elif score >= 50:
        print("Passed")
    else:
        print("Failed")

Always design conditions carefully.

# 7. COMPARISON OPERATORS

Comparison operators compare values.

They return Boolean results.

| Operator | Meaning | Example |
|---|---|---|
| == | Equal to | x == 10 |
| != | Not equal to | x != 10 |
| > | Greater than | x > 10 |
| < | Less than | x < 10 |
| >= | Greater than or equal | x >= 10 |
| <= | Less than or equal | x <= 10 |

Important distinction:

    x = 10

Assigns a value.

    x == 10

Compares a value.

Comparison operators are used extensively in decision-making
and data validation.

# 8. LOGICAL OPERATORS

Logical operators combine Boolean expressions.

Python has three main logical operators.

## 8.1 AND

AND requires both conditions to be True.

Example:

    score = 80
    attendance = 90

    if score >= 50 and attendance >= 75:
        print("Eligible")

The student must satisfy both conditions.

Truth table:

| A | B | A and B |
|---|---|---|
| True | True | True |
| True | False | False |
| False | True | False |
| False | False | False |

## 8.2 OR

OR requires at least one condition to be True.

Example:

    is_member = False
    purchase = 700

    if is_member or purchase > 500:
        print("Discount available")

Truth table:

| A | B | A or B |
|---|---|---|
| True | True | True |
| True | False | True |
| False | True | True |
| False | False | False |

## 8.3 NOT

NOT reverses a Boolean value.

Example:

    is_blocked = False

    if not is_blocked:
        print("Access available")

Truth table:

| A | not A |
|---|---|
| True | False |
| False | True |

## 8.4 Combining logical operators

Multiple logical operators can be combined.

Example:

    if (is_admin or is_owner) and not is_blocked:
        print("Access granted")

Parentheses are useful because they make complex conditions
easier to read and understand.

# 9. NESTED CONDITIONAL STATEMENTS

## 9.1 Definition

A nested conditional is a conditional statement inside another
conditional statement.

Example:

    age = 25
    has_identification = True

    if age >= 18:
        if has_identification:
            print("Registration approved")
        else:
            print("Identification required")
    else:
        print("Age requirement not satisfied")

The program evaluates decisions in stages.

## 9.2 When to use nested conditions

Nested conditions are useful when a decision depends
on several stages of verification.

Examples:

- Admission systems.
- Application approval systems.
- Account management.
- Transaction validation.
- User access management.

Avoid excessive nesting because it makes programs
more difficult to understand and maintain.

For complicated conditions, consider combining logical
operators or restructuring the decision logic.

# 10. MEMBERSHIP OPERATORS

Membership operators check whether a value exists
inside a collection.

Two main operators:

- in
- not in

Example:

    languages = ["Python", "Java", "C++"]

    print("Python" in languages)

Result:

    True

Another example:

    print("Ruby" not in languages)

Result:

    True

Applications include:

- Checking available courses.
- Checking permitted user roles.
- Searching for values.
- Validating categories.
- Checking whether information exists.

# 11. IDENTITY OPERATORS

Python provides:

- is
- is not

These operators check whether two references refer
to the same object.

Important difference:

== compares values.

is compares object identity.

Example:

    first = [10, 20]
    second = [10, 20]

    print(first == second)
    print(first is second)

The first comparison is True because the contents match.

The second is False because the lists are separate objects.

A common recommended application is checking None:

    username = None

    if username is None:
        print("Username not provided")

Do not use is as a replacement for == when comparing
ordinary numbers or strings.

# 12. TRUTHY AND FALSY VALUES

Python allows values to be evaluated in Boolean contexts.

Falsy examples include:

- False
- None
- 0
- 0.0
- Empty strings
- Empty lists
- Empty tuples
- Empty dictionaries
- Empty sets

Non-empty strings and collections are generally truthy.

Examples:

    bool(0)
    bool(1)
    bool("")
    bool("Python")
    bool([])
    bool([10, 20])

Practical example:

    students = []

    if students:
        print("Students found")
    else:
        print("No students found")

This is a useful technique for checking whether collections
contain information.

# 13. CHAINED COMPARISONS

Python supports chained comparisons.

Example:

    age = 25

    if 18 <= age <= 60:
        print("Age is within the range")

This is equivalent to:

    if age >= 18 and age <= 60:
        print("Age is within the range")

Chained comparisons improve readability when checking
numerical ranges.

# 14. CONDITIONAL EXPRESSIONS

A conditional expression is a shorter way to select
between two values.

Syntax:

    value_if_true if condition else value_if_false

Example:

    age = 20

    status = "Adult" if age >= 18 else "Minor"

Conditional expressions are sometimes called ternary expressions.

Use them for simple decisions.

Avoid using complicated nested conditional expressions
because they reduce readability.

# 15. MATCH-CASE STATEMENTS

## 15.1 Definition

Python introduced structural pattern matching in Python 3.10.

The match-case statement allows a program to compare
a value against several possible patterns.

Example:

    choice = "profile"

    match choice:
        case "home":
            print("Home page")
        case "profile":
            print("User profile")
        case "settings":
            print("Settings")
        case _:
            print("Unknown option")

The underscore represents a wildcard/default case.

## 15.2 Applications

Match-case is useful for:

- Application menus.
- Command processing.
- Status handling.
- Structured data patterns.
- Routing different operations.

Use match-case when it makes the program clearer than
a long sequence of conditional statements.

# 16. INPUT VALIDATION

Input validation checks whether data meets the requirements
of a program.

Examples:

- Checking that examination scores are between 0 and 100.
- Checking that a username is not empty.
- Checking that a purchase amount is positive.
- Checking that required information exists.

Example:

    score = 85

    if 0 <= score <= 100:
        print("Valid score")
    else:
        print("Invalid score")

Input validation is important for software reliability.

In professional applications, validation should happen
at appropriate system boundaries, including APIs and databases.

# 17. APPLICATION OF CONDITIONAL STATEMENTS IN AI ENGINEERING

Conditional statements are important in many AI systems.

## 17.1 Rule-based AI systems

A rule-based system applies predefined rules.

Example:

    temperature = 38

    if temperature > 37.5:
        print("Review temperature reading")
    else:
        print("Temperature is below the illustrative threshold")

This is an educational rule-based example, not medical diagnosis.

## 17.2 Machine learning applications

Python conditions can help validate model inputs and outputs.

Example:

    model_confidence = 0.92

    if model_confidence >= 0.90:
        print("High confidence")
    else:
        print("Further review required")

This example demonstrates a configurable confidence threshold.

A confidence score should not automatically be interpreted
as a guarantee that a prediction is correct.

## 17.3 AI content classification

Simple conditional rules can classify text.

Example:

    message = "I need a refund"

    if "refund" in message.lower():
        category = "Refund"
    else:
        category = "General Support"

This is rule-based text classification.

It is different from machine learning classification,
where a model learns patterns from data.

## 17.4 AI application access control

Conditional logic can determine which operations
an application permits.

Example:

    role = "admin"
    active = True

    if active and role == "admin":
        print("Administrator operation available")
    else:
        print("Operation unavailable")

Real authentication and authorization require additional
security mechanisms.

## 17.5 AI decision support

Conditions can be used to generate recommendations
based on structured information.

Such systems should be carefully validated and should include
appropriate human oversight where decisions affect people.

# 18. PRACTICAL PROJECTS

Complete the projects demonstrated in lesson_2.py.

## Project 01: Student Grading System

Requirements:

- Receive or define student marks.
- Validate scores.
- Assign grades.
- Display performance classifications.

## Project 02: University Admission System

Requirements:

- Evaluate age requirements.
- Check academic performance.
- Verify document submission.
- Check application payment status.
- Display an application status.

## Project 03: Banking Transaction Simulation

Requirements:

- Check account status.
- Validate transaction amount.
- Check available balance.
- Calculate remaining balance.
- Display transaction status.

## Project 04: User Access Control Simulation

Requirements:

- Check user role.
- Check account status.
- Check blocked status.
- Determine whether access is permitted.

## Project 05: Customer Discount System

Requirements:

- Check membership status.
- Evaluate purchase amount.
- Calculate discount.
- Calculate final payment.

## Project 06: Rule-Based Support Classification

Requirements:

- Receive a text message.
- Check predefined keywords.
- Assign a support category.
- Display the classification.

## Project 07: Student Learning Support System

Requirements:

- Evaluate attendance.
- Evaluate examination scores.
- Apply predefined conditions.
- Produce a basic recommendation.

# 19. INDEPENDENT ASSIGNMENTS

Complete all twelve exercises inside lesson_2.py.

The exercises should be implemented independently.

Do not simply copy the practical project examples.

Each solution should include:

1. Clear variable names.
2. Appropriate conditions.
3. Correct logical operators.
4. Input validation where necessary.
5. Comments explaining important decisions.
6. Tested output.

# 20. KNOWLEDGE ASSESSMENT

Answer these questions without copying the explanations.

1. What is Boolean logic?
2. What is a conditional statement?
3. What is the difference between if and if-else?
4. What does elif do?
5. Why does condition order matter?
6. What is the difference between AND and OR?
7. What does NOT do?
8. What are nested conditions?
9. What is the difference between == and is?
10. What are membership operators?
11. What are truthy and falsy values?
12. What is a conditional expression?
13. What is match-case?
14. Why is input validation important?
15. How can conditional logic be used in an AI application?
16. What is the difference between rule-based classification
    and machine learning classification?

Assessment target: At least 80%.

# 21. LESSON COMPLETION CHECKLIST

- [ ] Understand Boolean logic.
- [ ] Understand if statements.
- [ ] Understand if-else statements.
- [ ] Understand if-elif-else statements.
- [ ] Write nested conditions.
- [ ] Use comparison operators.
- [ ] Use AND, OR and NOT.
- [ ] Use membership operators.
- [ ] Understand identity operators.
- [ ] Understand truthy and falsy values.
- [ ] Use chained comparisons.
- [ ] Use conditional expressions.
- [ ] Understand match-case.
- [ ] Implement input validation.
- [ ] Complete seven practical projects.
- [ ] Complete twelve independent exercises.
- [ ] Complete the knowledge assessment.
- [ ] Update the daily learning log.

# 22. REQUIRED DELIVERABLES

All Lesson 02 work remains organised in the two main lesson files.

    01-LESSONS/
        lesson_2.md

    04-PYTHON-CODE/
        lesson_2.py

Record the assessment and completion evidence in:

    07-ASSESSMENTS/

Record the learning process in:

    09-DAILY-LEARNING-LOG/

Do not create separate Python files for each code example.
Keep the lesson examples together in lesson_2.py.

# 23. NEXT LESSON

## LESSON 03 — LOOPS AND ITERATION

Topics:

- Introduction to iteration.
- for loops.
- while loops.
- range().
- Looping through lists.
- Looping through dictionaries.
- Nested loops.
- break.
- continue.
- pass.
- Loop control and debugging.
- Practical data-processing examples.

We will learn how Python can repeat instructions
efficiently without manually writing the same code repeatedly.

---

# FINAL LESSON OBJECTIVE

By completing Lesson 02, the student should be able to design
Python programs that evaluate conditions, make decisions,
validate information and execute appropriate instructions.

These skills form an essential foundation for building
software applications, rule-based systems and AI workflows.

**Engineering principle: A good program does not merely
execute instructions. It evaluates information and responds
according to clearly defined logic.**
