# PYTHON DAY 05 — FUNCTIONS AND MODULAR PROGRAMMING

**Programme:** AI Systems Engineering — 14 Months  
**Module:** Month 01 — Python Programming  
**Lesson:** 05

## 1. Introduction

Functions are reusable blocks of code that perform specific
tasks. They help developers divide large problems into
smaller, understandable components.

Functions improve:
- Reusability
- Readability
- Maintainability
- Testing
- Organization

In AI engineering, functions support data cleaning,
feature processing, model prediction and evaluation.

## 2. Defining Functions

Python uses the `def` keyword.

```python
def greet():
    print("Hello Python")
```

Call a function using its name and parentheses:

```python
greet()
```

Defining a function does not automatically execute it.

## 3. Parameters and Arguments

A parameter is a variable in a function definition.

An argument is the actual value passed to the function.

```python
def greet(name):
    print("Hello", name)

greet("Abdulsamad")
```

## 4. Return Statements

`return` sends a result back to the caller.

```python
def add(a, b):
    return a + b

result = add(10, 20)
```

Remember:

- print displays information.
- return provides a result.
- A function without an explicit return returns None.

## 5. Positional Arguments

Arguments are assigned according to their position.

```python
def student(name, age):
    print(name, age)

student("Ali", 21)
```

## 6. Keyword Arguments

Arguments are identified by parameter name.

```python
student(age=21, name="Ali")
```

## 7. Default Parameters

A default value is used when the caller does not provide
an argument.

```python
def welcome(name, message="Welcome"):
    print(message, name)

welcome("Ali")
```

Avoid mutable default values. Use None and create a new
list or dictionary inside the function.

## 8. *args

`*args` collects additional positional arguments into a tuple.

```python
def add_many(*numbers):
    return sum(numbers)

print(add_many(1, 2, 3, 4))
```

## 9. **kwargs

`**kwargs` collects additional keyword arguments into
a dictionary.

```python
def profile(**details):
    print(details)

profile(name="Ali", age=21)
```

## 10. Variable Scope

Local variables belong to a function.

Global variables are defined at module level.

```python
message = "Global"

def example():
    local_message = "Local"
    print(message)
    print(local_message)
```

Avoid unnecessary global state.

## 11. Lambda Functions

Lambda expressions create small anonymous functions.

```python
square = lambda x: x ** 2
print(square(5))
```

## 12. Map

`map()` applies a function to each item.

```python
numbers = [1, 2, 3]
result = list(map(lambda x: x * 2, numbers))
```

## 13. Filter

`filter()` keeps items that pass a condition.

```python
numbers = [1, 2, 3, 4]
result = list(filter(lambda x: x % 2 == 0, numbers))
```

## 14. Recursion

Recursion occurs when a function calls itself.

A recursive function needs a base case.

```python
def factorial(n):
    if n <= 1:
        return 1

    return n * factorial(n - 1)
```

## 15. Higher-Order Functions

A higher-order function accepts another function
or returns one.

```python
def apply_operation(a, b, operation):
    return operation(a, b)

def add(a, b):
    return a + b
```

## 16. Generators

Generators use `yield` to produce values one at a time.

```python
def generate_numbers(limit):
    for number in range(limit):
        yield number
```

They are useful when processing large datasets.

## 17. Closures

A closure remembers values from its enclosing scope.

```python
def multiplier(factor):
    def calculate(number):
        return number * factor

    return calculate
```

## 18. Decorators

Decorators wrap functions to extend their behavior.

They are useful for logging, caching and timing.

```python
from functools import wraps

def logger(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        print("Starting")
        result = function(*args, **kwargs)
        print("Finished")
        return result

    return wrapper
```

## 19. Type Hints

Type hints document expected input and output types.

```python
def area(length: float, width: float) -> float:
    return length * width
```

Python does not automatically enforce these annotations.

## 20. Docstrings

Docstrings explain functions.

```python
def calculate_mean(values):
    """Calculate the arithmetic mean."""
    if not values:
        raise ValueError("Values cannot be empty")

    return sum(values) / len(values)
```

## 21. Error Handling

Use exceptions to communicate invalid operations.

```python
def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")

    return a / b
```

## 22. Modular Programming

Modules are Python files containing reusable code.

Example:

```text
project/
    main.py
    calculator.py
    validation.py
```

Import a function:

```python
from calculator import add
```

Modular programming makes large applications easier
to maintain and test.

## 23. Functions in AI Engineering

### Data normalization

```python
def normalize(value, minimum, maximum):
    if maximum == minimum:
        return 0.0

    return (value - minimum) / (maximum - minimum)
```

### Model prediction

```python
def predict(features, weights, bias):
    return sum(
        x * w for x, w in zip(features, weights)
    ) + bias
```

### Model evaluation

```python
def mean_squared_error(actual, predicted):
    if len(actual) != len(predicted) or not actual:
        raise ValueError("Invalid inputs")

    return sum(
        (a - p) ** 2
        for a, p in zip(actual, predicted)
    ) / len(actual)
```

These are simplified educational examples.

## 24. Mini Project

Build a Student Management System.

Requirements:

1. Add students.
2. Retrieve student records.
3. Calculate average scores.
4. List students.
5. Remove students.
6. Find the top student.
7. Validate scores.
8. Prevent duplicate identifiers.

The complete practical example is in `lesson_5.py`.

## 25. Beginner Exercises

1. Create a greeting function.
2. Add two numbers.
3. Multiply two numbers.
4. Convert Celsius to Fahrenheit.
5. Check whether a number is even.
6. Calculate a square.
7. Find the largest of two numbers.
8. Calculate rectangle area.
9. Convert kilometres to metres.
10. Count characters in a string.

## 26. Intermediate Exercises

11. Accept arbitrary positional arguments.
12. Use keyword arguments.
13. Return multiple values.
14. Calculate student averages.
15. Implement recursive factorial.
16. Count vowels.
17. Use map to square numbers.
18. Use filter to find even numbers.
19. Create a closure.
20. Write a logging decorator.

## 27. Advanced Exercises

21. Create a reusable calculator.
22. Build a data-cleaning pipeline.
23. Create a statistics module.
24. Create a validation module.
25. Build a multi-file application.
26. Write unit tests.
27. Create a generator.
28. Build a numerical prediction function.
29. Document your functions.
30. Refactor a large program into modules.

## 28. Assessment

1. What is a function?
2. What does def do?
3. Differentiate parameters and arguments.
4. Explain return.
5. Explain positional arguments.
6. Explain keyword arguments.
7. What are default parameters?
8. Explain *args.
9. Explain **kwargs.
10. What is variable scope?
11. What is lambda?
12. What does map do?
13. What does filter do?
14. What is recursion?
15. What is a base case?
16. What is a higher-order function?
17. What is a generator?
18. What is a closure?
19. What is a decorator?
20. What is modular programming?
21. What is a docstring?
22. What are type hints?
23. What is exception handling?
24. Why are unit tests useful?
25. How are functions used in AI engineering?

## 29. Completion Checklist

- [ ] Define and call functions.
- [ ] Understand parameters and arguments.
- [ ] Use return values.
- [ ] Understand default arguments.
- [ ] Practise *args and **kwargs.
- [ ] Understand scope.
- [ ] Practise lambda, map and filter.
- [ ] Understand recursion.
- [ ] Practise higher-order functions.
- [ ] Understand generators.
- [ ] Understand closures and decorators.
- [ ] Write type hints and docstrings.
- [ ] Handle exceptions.
- [ ] Understand modular programming.
- [ ] Complete the mini-project.
- [ ] Complete the assessment.

## 30. Next Lesson: Day 06

**Modules, Packages and Imports**

Topics:
- Creating custom modules.
- Importing functions.
- Built-in modules.
- Third-party packages.
- Installing packages with pip.
- Package structures.
- `__name__`.
- `if __name__ == "__main__"`.
- Virtual environments.
- Multi-file applications.

**AI SYSTEMS ENGINEERING — PYTHON DAY 05**

Understand -> Design -> Code -> Test -> Document -> Improve.
