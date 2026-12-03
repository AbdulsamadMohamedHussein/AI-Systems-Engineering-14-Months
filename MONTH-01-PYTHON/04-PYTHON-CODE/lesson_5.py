"""
PYTHON DAY 05: FUNCTIONS AND MODULAR PROGRAMMING
AI SYSTEMS ENGINEERING

Topics:
1. Functions
2. Parameters and arguments
3. Return statements
4. Default parameters
5. *args and **kwargs
6. Variable scope
7. Lambda functions
8. Map and filter
9. Recursion
10. Higher-order functions
11. Generators
12. Closures
13. Decorators
14. Type hints
15. Error handling
16. Modular programming
17. AI engineering applications
"""

# ==========================================
# 01. FIRST FUNCTION
# ==========================================

def greet():
    print("Welcome to Python Day 05!")

greet()


# ==========================================
# 02. PARAMETERS
# ==========================================

def greet_person(name):
    print(f"Hello, {name}!")

greet_person("Abdulsamad")


# ==========================================
# 03. RETURN VALUES
# ==========================================

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return a / b

print(add(10, 20))
print(subtract(20, 5))
print(multiply(5, 4))
print(divide(20, 4))


# ==========================================
# 04. SQUARE AND CUBE
# ==========================================

def square(number):
    return number ** 2

def cube(number):
    return number ** 3

print(square(5))
print(cube(3))


# ==========================================
# 05. MULTIPLE RETURN VALUES
# ==========================================

def statistics(numbers):
    if not numbers:
        raise ValueError("Numbers cannot be empty")

    return (
        sum(numbers),
        min(numbers),
        max(numbers),
        sum(numbers) / len(numbers)
    )

total, lowest, highest, average = statistics(
    [10, 20, 30, 40, 50]
)

print(total, lowest, highest, average)


# ==========================================
# 06. DEFAULT PARAMETERS
# ==========================================

def welcome(name, message="Welcome"):
    return f"{message}, {name}!"

print(welcome("Ali"))
print(welcome("Sarah", "Good morning"))


# ==========================================
# 07. KEYWORD ARGUMENTS
# ==========================================

def student(name, age, country):
    return f"{name}, {age}, {country}"

print(student(
    country="Kenya",
    age=21,
    name="Ali"
))


# ==========================================
# 08. *ARGS
# ==========================================

def add_many(*numbers):
    return sum(numbers)

print(add_many(1, 2, 3))
print(add_many(10, 20, 30, 40))


# ==========================================
# 09. **KWARGS
# ==========================================

def student_profile(**details):
    for key, value in details.items():
        print(key, ":", value)

student_profile(
    name="Abdulsamad",
    course="AI Engineering",
    language="Python"
)


# ==========================================
# 10. VARIABLE SCOPE
# ==========================================

global_message = "I am global"

def demonstrate_scope():
    local_message = "I am local"
    print(global_message)
    print(local_message)

demonstrate_scope()


# ==========================================
# 11. LAMBDA FUNCTIONS
# ==========================================

square_lambda = lambda x: x ** 2
add_lambda = lambda a, b: a + b

print(square_lambda(5))
print(add_lambda(10, 20))


# ==========================================
# 12. MAP
# ==========================================

numbers = [1, 2, 3, 4, 5]

squares = list(map(lambda x: x ** 2, numbers))

print(squares)


# ==========================================
# 13. FILTER
# ==========================================

even_numbers = list(
    filter(lambda x: x % 2 == 0, numbers)
)

print(even_numbers)


# ==========================================
# 14. RECURSION
# ==========================================

def factorial(number):
    if number < 0:
        raise ValueError("Negative numbers not allowed")

    if number <= 1:
        return 1

    return number * factorial(number - 1)

print(factorial(5))


# ==========================================
# 15. FIBONACCI
# ==========================================

def fibonacci(number):
    if number < 0:
        raise ValueError("Number must be non-negative")

    if number <= 1:
        return number

    return fibonacci(number - 1) + fibonacci(number - 2)

print([fibonacci(i) for i in range(8)])


# ==========================================
# 16. HIGHER-ORDER FUNCTIONS
# ==========================================

def apply_operation(a, b, operation):
    return operation(a, b)

print(apply_operation(10, 5, add))
print(apply_operation(10, 5, multiply))


# ==========================================
# 17. GENERATORS
# ==========================================

def generate_numbers(limit):
    for number in range(limit):
        yield number

for value in generate_numbers(5):
    print(value)


# ==========================================
# 18. CLOSURES
# ==========================================

def create_multiplier(factor):
    def multiply_by(number):
        return number * factor
    return multiply_by

double = create_multiplier(2)
triple = create_multiplier(3)

print(double(10))
print(triple(10))


# ==========================================
# 19. DECORATORS
# ==========================================

from functools import wraps

def logger(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        print("Starting:", function.__name__)
        result = function(*args, **kwargs)
        print("Finished:", function.__name__)
        return result
    return wrapper

@logger
def calculate_total(a, b):
    return a + b

print(calculate_total(20, 30))


# ==========================================
# 20. TYPE HINTS
# ==========================================

def rectangle_area(length: float, width: float) -> float:
    return length * width

print(rectangle_area(10.5, 5.0))


# ==========================================
# 21. DOCSTRINGS
# ==========================================

def calculate_mean(values):
    """Calculate the arithmetic mean of a list."""
    if not values:
        raise ValueError("List cannot be empty")

    return sum(values) / len(values)

print(calculate_mean([10, 20, 30]))


# ==========================================
# 22. AI ENGINEERING: NORMALIZATION
# ==========================================

def normalize(value, minimum, maximum):
    if maximum == minimum:
        return 0.0

    return (value - minimum) / (maximum - minimum)

print(normalize(50, 0, 100))


# ==========================================
# 23. AI ENGINEERING: PREDICTION
# ==========================================

def predict(features, weights, bias):
    if len(features) != len(weights):
        raise ValueError("Dimensions must match")

    return sum(
        x * w for x, w in zip(features, weights)
    ) + bias

features = [2.0, 3.0]
weights = [0.5, 0.8]
bias = 0.2

print("Prediction:", predict(features, weights, bias))


# ==========================================
# 24. AI ENGINEERING: MODEL EVALUATION
# ==========================================

def mean_squared_error(actual, predicted):
    if len(actual) != len(predicted) or not actual:
        raise ValueError("Invalid input dimensions")

    return sum(
        (a - p) ** 2
        for a, p in zip(actual, predicted)
    ) / len(actual)

print(mean_squared_error(
    [3, 5, 7],
    [2.8, 5.1, 6.9]
))


# ==========================================
# 25. MINI PROJECT: STUDENT MANAGEMENT
# ==========================================

class StudentManager:

    def __init__(self):
        self.students = {}

    def add_student(self, student_id, name, scores):
        if student_id in self.students:
            raise ValueError("Student already exists")

        if not scores:
            raise ValueError("Scores cannot be empty")

        if not all(0 <= score <= 100 for score in scores):
            raise ValueError("Invalid score")

        self.students[student_id] = {
            "name": name,
            "scores": list(scores)
        }

    def get_student(self, student_id):
        return self.students.get(student_id)

    def calculate_average(self, student_id):
        student = self.get_student(student_id)

        if student is None:
            raise KeyError("Student not found")

        return sum(student["scores"]) / len(student["scores"])

    def list_students(self):
        return self.students.items()

    def remove_student(self, student_id):
        return self.students.pop(student_id, None)

    def top_student(self):
        if not self.students:
            return None

        return max(
            self.students,
            key=self.calculate_average
        )


manager = StudentManager()

manager.add_student("S001", "Ali", [80, 90, 85])
manager.add_student("S002", "Sarah", [95, 92, 98])

for student_id, record in manager.list_students():
    print(
        student_id,
        record["name"],
        manager.calculate_average(student_id)
    )

print("Top student:", manager.top_student())


# ==========================================
# 26. BASIC UNIT TESTS
# ==========================================

def run_tests():
    assert add(2, 3) == 5
    assert multiply(4, 5) == 20
    assert square(6) == 36
    assert factorial(5) == 120
    assert normalize(50, 0, 100) == 0.5

    assert mean_squared_error(
        [1, 2],
        [1, 2]
    ) == 0

    print("ALL BASIC TESTS PASSED!")

run_tests()


# ==========================================
# 27. STUDENT EXERCISES
# ==========================================

def exercise_01():
    """Convert Celsius to Fahrenheit."""
    raise NotImplementedError

def exercise_02():
    """Check whether a number is even."""
    raise NotImplementedError

def exercise_03():
    """Find the largest of three numbers."""
    raise NotImplementedError

def exercise_04():
    """Count vowels in a string."""
    raise NotImplementedError

def exercise_05():
    """Return unique list elements."""
    raise NotImplementedError


# ==========================================
# END OF DAY 05
# ==========================================

if __name__ == "__main__":
    print("PYTHON DAY 05 COMPLETED")
    print("NEXT: MODULES, PACKAGES AND IMPORTS")
