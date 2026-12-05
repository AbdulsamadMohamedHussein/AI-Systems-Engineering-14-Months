
"""
====================================================================
AI SYSTEMS ENGINEERING
MONTH 01 - PYTHON PROGRAMMING
DAY 08 - OBJECT-ORIENTED PROGRAMMING (OOP)
====================================================================

AUTHOR: Abdulsamad Mohamed Hussein

TOPICS:
01. Introduction to OOP
02. Classes and Objects
03. Constructors
04. Understanding self
05. Instance Attributes
06. Class Attributes
07. Instance Methods
08. Class Methods
09. Static Methods
10. Encapsulation
11. Getters and Setters
12. Properties
13. Inheritance
14. Multiple Inheritance
15. Multilevel Inheritance
16. Method Overriding
17. Polymorphism
18. Duck Typing
19. Abstraction
20. Composition
21. Aggregation
22. Special Methods
23. Operator Overloading
24. Dataclasses
25. Object Relationships
26. Exception Handling in Classes
27. Student Management System
28. Bank Account System
29. Inventory Management System
30. AI Model Management System
31. Neural Network Class Design
32. Revision and Exercises

====================================================================
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Optional


# ====================================================================
# SECTION 01: INTRODUCTION TO OBJECT-ORIENTED PROGRAMMING
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 01: INTRODUCTION TO OOP")
print("=" * 70)

print("""
Object-Oriented Programming organizes software around objects.

An object contains:
1. Attributes - information about the object.
2. Methods - actions the object can perform.

OOP makes programs reusable, organized and easier to maintain.
""")


# ====================================================================
# SECTION 02: CREATING CLASSES AND OBJECTS
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 02: CLASSES AND OBJECTS")
print("=" * 70)


class Student:
    """Blueprint for creating student objects."""

    def __init__(self, name, age, course):
        self.name = name
        self.age = age
        self.course = course

    def introduce(self):
        print(f"My name is {self.name}.")
        print(f"My age is {self.age}.")
        print(f"My course is {self.course}.")


student_one = Student(
    "Abdulsamad",
    22,
    "Artificial Intelligence"
)

student_two = Student(
    "Ahmed",
    23,
    "Computer Science"
)

student_one.introduce()
student_two.introduce()


# ====================================================================
# SECTION 03: UNDERSTANDING SELF
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 03: UNDERSTANDING SELF")
print("=" * 70)


class Person:

    def __init__(self, name):
        self.name = name

    def display_name(self):
        print("Name:", self.name)


person = Person("Abdulsamad")

person.display_name()

# Equivalent to calling:
Person.display_name(person)

# self refers to the current instance.


# ====================================================================
# SECTION 04: INSTANCE ATTRIBUTES
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 04: INSTANCE ATTRIBUTES")
print("=" * 70)


class Laptop:

    def __init__(self, brand, ram, storage):
        self.brand = brand
        self.ram = ram
        self.storage = storage

    def display_specs(self):
        print("Brand:", self.brand)
        print("RAM:", self.ram, "GB")
        print("Storage:", self.storage, "GB")


laptop_one = Laptop("Dell", 8, 512)
laptop_two = Laptop("Lenovo", 16, 1024)

laptop_one.display_specs()
laptop_two.display_specs()


# ====================================================================
# SECTION 05: CLASS ATTRIBUTES
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 05: CLASS ATTRIBUTES")
print("=" * 70)


class University:

    university_name = "Guangxi University"
    country = "China"

    def __init__(self, student_name):
        self.student_name = student_name

    def display(self):
        print(self.student_name)
        print(self.university_name)
        print(self.country)


university_student = University("Abdulsamad")
university_student.display()

print("Shared university:", University.university_name)


# ====================================================================
# SECTION 06: INSTANCE METHODS
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 06: INSTANCE METHODS")
print("=" * 70)


class Calculator:

    def __init__(self, number):
        self.number = number

    def square(self):
        return self.number ** 2

    def cube(self):
        return self.number ** 3

    def double(self):
        return self.number * 2


calculator = Calculator(5)

print("Square:", calculator.square())
print("Cube:", calculator.cube())
print("Double:", calculator.double())


# ====================================================================
# SECTION 07: CLASS METHODS
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 07: CLASS METHODS")
print("=" * 70)


class Employee:

    company = "AI Engineering Lab"

    def __init__(self, name):
        self.name = name

    @classmethod
    def change_company(cls, new_company):
        cls.company = new_company

    @classmethod
    def create_employee(cls, name):
        return cls(name)


employee_one = Employee("Ali")

print(Employee.company)

Employee.change_company("Advanced AI Research")

print(Employee.company)

employee_two = Employee.create_employee("Sara")
print(employee_two.name)


# ====================================================================
# SECTION 08: STATIC METHODS
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 08: STATIC METHODS")
print("=" * 70)


class Mathematics:

    @staticmethod
    def add(a, b):
        return a + b

    @staticmethod
    def multiply(a, b):
        return a * b

    @staticmethod
    def is_even(number):
        return number % 2 == 0


print(Mathematics.add(10, 20))
print(Mathematics.multiply(5, 6))
print(Mathematics.is_even(8))


# ====================================================================
# SECTION 09: ENCAPSULATION
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 09: ENCAPSULATION")
print("=" * 70)


class BankAccount:

    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive.")

        self.__balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive.")

        if amount > self.__balance:
            raise ValueError("Insufficient balance.")

        self.__balance -= amount

    def get_balance(self):
        return self.__balance


account = BankAccount("Abdulsamad", 1000)

account.deposit(500)
account.withdraw(200)

print("Account owner:", account.owner)
print("Current balance:", account.get_balance())


# ====================================================================
# SECTION 10: PROPERTIES AND SETTERS
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 10: PROPERTIES")
print("=" * 70)


class Temperature:

    def __init__(self, celsius):
        self.celsius = celsius

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError("Below absolute zero.")

        self._celsius = value

    @property
    def fahrenheit(self):
        return self.celsius * 9 / 5 + 32


temperature = Temperature(25)

print("Celsius:", temperature.celsius)
print("Fahrenheit:", temperature.fahrenheit)

temperature.celsius = 30

print("Updated Celsius:", temperature.celsius)


# ====================================================================
# SECTION 11: SINGLE INHERITANCE
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 11: SINGLE INHERITANCE")
print("=" * 70)


class Animal:

    def __init__(self, name):
        self.name = name

    def eat(self):
        print(self.name, "is eating.")

    def sleep(self):
        print(self.name, "is sleeping.")


class Dog(Animal):

    def bark(self):
        print(self.name, "is barking.")


dog = Dog("Max")

dog.eat()
dog.sleep()
dog.bark()


# ====================================================================
# SECTION 12: MULTILEVEL INHERITANCE
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 12: MULTILEVEL INHERITANCE")
print("=" * 70)


class LivingThing:

    def breathe(self):
        print("Breathing...")


class Mammal(LivingThing):

    def feed_young(self):
        print("Feeding young...")


class Human(Mammal):

    def think(self):
        print("Thinking...")


human = Human()

human.breathe()
human.feed_young()
human.think()


# ====================================================================
# SECTION 13: MULTIPLE INHERITANCE
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 13: MULTIPLE INHERITANCE")
print("=" * 70)


class Programmer:

    def write_code(self):
        print("Writing software.")


class Researcher:

    def conduct_research(self):
        print("Conducting research.")


class AIEngineer(Programmer, Researcher):

    def build_ai(self):
        print("Building AI systems.")


engineer = AIEngineer()

engineer.write_code()
engineer.conduct_research()
engineer.build_ai()


# ====================================================================
# SECTION 14: SUPER FUNCTION
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 14: SUPER FUNCTION")
print("=" * 70)


class Machine:

    def __init__(self, brand):
        self.brand = brand

    def start(self):
        print(self.brand, "has started.")


class Computer(Machine):

    def __init__(self, brand, processor):
        super().__init__(brand)
        self.processor = processor

    def display(self):
        print("Brand:", self.brand)
        print("Processor:", self.processor)


computer = Computer("Dell", "Intel Core i7")

computer.start()
computer.display()


# ====================================================================
# SECTION 15: METHOD OVERRIDING
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 15: METHOD OVERRIDING")
print("=" * 70)


class Vehicle:

    def move(self):
        print("Vehicle is moving.")


class Car(Vehicle):

    def move(self):
        print("Car is driving.")


class Boat(Vehicle):

    def move(self):
        print("Boat is sailing.")


Car().move()
Boat().move()


# ====================================================================
# SECTION 16: POLYMORPHISM
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 16: POLYMORPHISM")
print("=" * 70)


class PythonDeveloper:

    def work(self):
        return "Developing Python applications."


class AIResearcher:

    def work(self):
        return "Researching AI algorithms."


class DataScientist:

    def work(self):
        return "Analyzing datasets."


def perform_work(professional):
    print(professional.work())


professionals = [
    PythonDeveloper(),
    AIResearcher(),
    DataScientist()
]

for professional in professionals:
    perform_work(professional)


# ====================================================================
# SECTION 17: DUCK TYPING
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 17: DUCK TYPING")
print("=" * 70)


class PDFDocument:

    def open(self):
        print("Opening PDF document.")


class WordDocument:

    def open(self):
        print("Opening Word document.")


class ImageDocument:

    def open(self):
        print("Opening image document.")


def open_document(document):
    document.open()


documents = [
    PDFDocument(),
    WordDocument(),
    ImageDocument()
]

for document in documents:
    open_document(document)


# ====================================================================
# SECTION 18: ABSTRACTION
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 18: ABSTRACTION")
print("=" * 70)


class Shape(ABC):

    @abstractmethod
    def calculate_area(self):
        pass


class Rectangle(Shape):

    def __init__(self, width, height):
        self.width = width
        self.height = height

    def calculate_area(self):
        return self.width * self.height


class Circle(Shape):

    def __init__(self, radius):
        self.radius = radius

    def calculate_area(self):
        return 3.14159 * self.radius ** 2


shapes = [
    Rectangle(5, 4),
    Circle(7)
]

for shape in shapes:
    print("Area:", shape.calculate_area())


# ====================================================================
# SECTION 19: COMPOSITION
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 19: COMPOSITION")
print("=" * 70)


class Engine:

    def start(self):
        print("Engine started.")


class CarWithEngine:

    def __init__(self):
        self.engine = Engine()

    def start_car(self):
        self.engine.start()
        print("Car ready.")


car = CarWithEngine()
car.start_car()


# ====================================================================
# SECTION 20: SPECIAL METHODS
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 20: SPECIAL METHODS")
print("=" * 70)


class Book:

    def __init__(self, title, author):
        self.title = title
        self.author = author

    def __str__(self):
        return f"{self.title} by {self.author}"

    def __repr__(self):
        return f"Book({self.title!r}, {self.author!r})"

    def __len__(self):
        return len(self.title)


book = Book("Python Engineering", "Abdulsamad")

print(str(book))
print(repr(book))
print("Title length:", len(book))


# ====================================================================
# SECTION 21: OPERATOR OVERLOADING
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 21: OPERATOR OVERLOADING")
print("=" * 70)


class Vector:

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented

        return Vector(
            self.x + other.x,
            self.y + other.y
        )

    def __repr__(self):
        return f"Vector({self.x}, {self.y})"


vector_one = Vector(2, 3)
vector_two = Vector(4, 5)

print(vector_one + vector_two)


# ====================================================================
# SECTION 22: DATACLASSES
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 22: DATACLASSES")
print("=" * 70)


@dataclass
class Course:

    name: str
    duration: int
    completed: bool = False


course = Course("Python OOP", 30)

print(course)

course.completed = True

print(course)


# ====================================================================
# SECTION 23: DATACLASSES WITH DEFAULT LISTS
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 23: DATACLASSES WITH LISTS")
print("=" * 70)


@dataclass
class LearningPlan:

    student: str
    subjects: list[str] = field(default_factory=list)

    def add_subject(self, subject):
        self.subjects.append(subject)

    def display(self):
        for number, subject in enumerate(self.subjects, 1):
            print(number, subject)


plan = LearningPlan("Abdulsamad")

plan.add_subject("Python")
plan.add_subject("Machine Learning")
plan.add_subject("Deep Learning")
plan.add_subject("Computer Vision")

plan.display()


# ====================================================================
# SECTION 24: OBJECT COMPARISON
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 24: OBJECT COMPARISON")
print("=" * 70)


class Score:

    def __init__(self, value):
        self.value = value

    def __eq__(self, other):
        if not isinstance(other, Score):
            return NotImplemented

        return self.value == other.value

    def __lt__(self, other):
        if not isinstance(other, Score):
            return NotImplemented

        return self.value < other.value


score_one = Score(90)
score_two = Score(80)

print(score_one == score_two)
print(score_one < score_two)


# ====================================================================
# SECTION 25: OBJECTS IN LISTS
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 25: OBJECTS IN LISTS")
print("=" * 70)


class Task:

    def __init__(self, title):
        self.title = title
        self.completed = False

    def finish(self):
        self.completed = True

    def __str__(self):
        status = "Completed" if self.completed else "Pending"
        return f"{self.title}: {status}"


tasks = [
    Task("Study Python"),
    Task("Practice OOP"),
    Task("Build AI project")
]

tasks[0].finish()

for task in tasks:
    print(task)


# ====================================================================
# SECTION 26: EXCEPTION HANDLING IN CLASSES
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 26: EXCEPTION HANDLING")
print("=" * 70)


class SafeCalculator:

    def divide(self, first, second):
        try:
            return first / second

        except ZeroDivisionError:
            print("Cannot divide by zero.")
            return None

        except TypeError:
            print("Both values must be numeric.")
            return None


safe_calculator = SafeCalculator()

print(safe_calculator.divide(20, 5))
print(safe_calculator.divide(20, 0))


# ====================================================================
# SECTION 27: STUDENT MANAGEMENT SYSTEM
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 27: STUDENT MANAGEMENT SYSTEM")
print("=" * 70)


class ManagedStudent:

    def __init__(self, student_id, name, score):
        if not 0 <= score <= 100:
            raise ValueError("Score must be between 0 and 100.")

        self.student_id = student_id
        self.name = name
        self.score = score

    def grade(self):
        if self.score >= 80:
            return "A"
        elif self.score >= 70:
            return "B"
        elif self.score >= 60:
            return "C"
        elif self.score >= 50:
            return "D"
        return "F"

    def __str__(self):
        return (
            f"{self.student_id} | "
            f"{self.name} | "
            f"{self.score} | "
            f"{self.grade()}"
        )


class StudentManagementSystem:

    def __init__(self):
        self.students = {}

    def add_student(self, student):
        if student.student_id in self.students:
            print("Student ID already exists.")
            return

        self.students[student.student_id] = student

    def find_student(self, student_id):
        return self.students.get(student_id)

    def display_students(self):
        for student in self.students.values():
            print(student)

    def calculate_average(self):
        if not self.students:
            return 0

        total = sum(
            student.score
            for student in self.students.values()
        )

        return total / len(self.students)


school = StudentManagementSystem()

school.add_student(
    ManagedStudent("AI001", "Ali", 90)
)

school.add_student(
    ManagedStudent("AI002", "Sara", 85)
)

school.add_student(
    ManagedStudent("AI003", "John", 72)
)

school.display_students()

print("Average:", school.calculate_average())

found_student = school.find_student("AI001")

if found_student:
    print("Found:", found_student)


# ====================================================================
# SECTION 28: BANK ACCOUNT MANAGEMENT
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 28: BANK ACCOUNT MANAGEMENT")
print("=" * 70)


class SavingsAccount:

    def __init__(self, owner, initial_balance=0):
        if initial_balance < 0:
            raise ValueError("Initial balance cannot be negative.")

        self.owner = owner
        self._balance = initial_balance

    @property
    def balance(self):
        return self._balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive.")

        self._balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive.")

        if amount > self._balance:
            raise ValueError("Insufficient funds.")

        self._balance -= amount

    def display(self):
        print("Owner:", self.owner)
        print("Balance:", self.balance)


savings = SavingsAccount("Abdulsamad", 2000)

savings.deposit(500)
savings.withdraw(300)

savings.display()


# ====================================================================
# SECTION 29: INVENTORY MANAGEMENT SYSTEM
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 29: INVENTORY MANAGEMENT")
print("=" * 70)


class Product:

    def __init__(self, name, price, quantity):
        if price < 0 or quantity < 0:
            raise ValueError("Invalid product information.")

        self.name = name
        self.price = price
        self.quantity = quantity

    def add_stock(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive.")

        self.quantity += amount

    def sell(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive.")

        if amount > self.quantity:
            print("Insufficient inventory.")
            return

        self.quantity -= amount

    def inventory_value(self):
        return self.price * self.quantity

    def display(self):
        print(
            self.name,
            self.price,
            self.quantity,
            self.inventory_value()
        )


class Inventory:

    def __init__(self):
        self.products = {}

    def add_product(self, product):
        self.products[product.name] = product

    def display_all(self):
        for product in self.products.values():
            product.display()

    def total_value(self):
        return sum(
            product.inventory_value()
            for product in self.products.values()
        )


inventory = Inventory()

inventory.add_product(Product("Laptop", 900, 10))
inventory.add_product(Product("Keyboard", 50, 20))
inventory.add_product(Product("Mouse", 25, 30))

inventory.display_all()

print("Total inventory value:", inventory.total_value())


# ====================================================================
# SECTION 30: AI MODEL MANAGEMENT SYSTEM
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 30: AI MODEL MANAGEMENT")
print("=" * 70)


class AIModel:

    def __init__(self, name, architecture, accuracy):
        if not 0 <= accuracy <= 1:
            raise ValueError("Accuracy must be between 0 and 1.")

        self.name = name
        self.architecture = architecture
        self.accuracy = accuracy

    def update_accuracy(self, new_accuracy):
        if not 0 <= new_accuracy <= 1:
            raise ValueError("Invalid accuracy.")

        self.accuracy = new_accuracy

    def display(self):
        print("Model:", self.name)
        print("Architecture:", self.architecture)
        print(f"Accuracy: {self.accuracy:.2%}")


class ModelRegistry:

    def __init__(self):
        self.models = {}

    def register(self, model):
        self.models[model.name] = model

    def get_model(self, name):
        return self.models.get(name)

    def display_models(self):
        for model in self.models.values():
            model.display()
            print("-" * 30)


registry = ModelRegistry()

registry.register(
    AIModel("HousePricePredictor", "Linear Regression", 0.87)
)

registry.register(
    AIModel("ImageClassifier", "CNN", 0.94)
)

registry.register(
    AIModel("TextClassifier", "Transformer", 0.96)
)

registry.display_models()


# ====================================================================
# SECTION 31: NEURAL NETWORK CLASS DESIGN
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 31: NEURAL NETWORK CLASS DESIGN")
print("=" * 70)

print("""
This is an introduction to the object-oriented design
used by deep learning frameworks such as PyTorch.

A neural network model can be represented as a class.

Example structure:

class NeuralNetwork:

    def __init__(self):
        self.layers = []

    def forward(self, inputs):
        pass

    def train(self, dataset):
        pass

    def evaluate(self, dataset):
        pass

The actual PyTorch implementation will come in our
deep learning lessons.
""")


# ====================================================================
# SECTION 32: OBJECT-ORIENTED REVISION
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 32: OOP REVISION")
print("=" * 70)


concepts = [
    "Classes",
    "Objects",
    "Constructors",
    "Self",
    "Instance Attributes",
    "Class Attributes",
    "Instance Methods",
    "Class Methods",
    "Static Methods",
    "Encapsulation",
    "Properties",
    "Inheritance",
    "Multiple Inheritance",
    "Method Overriding",
    "Polymorphism",
    "Duck Typing",
    "Abstraction",
    "Composition",
    "Special Methods",
    "Operator Overloading",
    "Dataclasses",
    "Object Management",
    "AI Model Design"
]

for number, concept in enumerate(concepts, start=1):
    print(f"{number:02d}. {concept}")


# ====================================================================
# SECTION 33: FINAL CHALLENGE
# ====================================================================

print("\n" + "=" * 70)
print("SECTION 33: FINAL CHALLENGE")
print("=" * 70)


class AIEngineeringStudent:

    def __init__(self, name, university):
        self.name = name
        self.university = university
        self.skills = []

    def learn_skill(self, skill):
        if skill not in self.skills:
            self.skills.append(skill)
            print(f"Learned: {skill}")
        else:
            print(f"Already learned: {skill}")

    def display_profile(self):
        print("\nAI ENGINEERING STUDENT")
        print("Name:", self.name)
        print("University:", self.university)
        print("Skills:")

        for skill in self.skills:
            print("-", skill)

    def skill_count(self):
        return len(self.skills)


engineering_student = AIEngineeringStudent(
    "Abdulsamad Mohamed Hussein",
    "Guangxi University"
)

engineering_student.learn_skill("Python")
engineering_student.learn_skill("Object-Oriented Programming")
engineering_student.learn_skill("Machine Learning")
engineering_student.learn_skill("Deep Learning")
engineering_student.learn_skill("Computer Vision")

engineering_student.display_profile()

print(
    "Total skills:",
    engineering_student.skill_count()
)


# ====================================================================
# DAY 08 COMPLETION
# ====================================================================

print("\n" + "=" * 70)
print("DAY 08 - OBJECT-ORIENTED PROGRAMMING")
print("=" * 70)

print("""
CONGRATULATIONS!

You have completed the Day 08 practical demonstrations.

IMPORTANT:
Running examples is only the beginning.

You should also:
1. Rewrite important examples yourself.
2. Change the input values.
3. Add new methods.
4. Create new classes.
5. Identify and fix errors.
6. Complete the exercises in lesson_8.md.

LEARN -> UNDERSTAND -> CODE -> EXPERIMENT -> BUILD.

AI SYSTEMS ENGINEERING
MONTH 01 - PYTHON
DAY 08 COMPLETED!
""")

print("=" * 70)
