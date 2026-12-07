"""
============================================================
DAY 17 — OBJECT-ORIENTED PROGRAMMING
14-MONTH AI SYSTEMS ENGINEERING PROGRAMME

Topics:
1. Classes and Objects
2. Attributes and Methods
3. Constructors
4. Instance and Class Variables
5. Instance, Class and Static Methods
6. Encapsulation
7. Properties
8. Inheritance
9. Method Overriding
10. Polymorphism
11. Abstraction
12. Composition
13. Special Methods
14. SOLID Principles
15. Practical Student Management System

Author: Abdulsamad Mohamed Hussein
============================================================
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import List, Optional


# ==========================================================
# SECTION 1: INTRODUCTION TO CLASSES AND OBJECTS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 1: CLASSES AND OBJECTS")
print("=" * 65)


class Student:
    """
    A class is a blueprint for creating objects.
    """

    def __init__(self, name, age, course):
        self.name = name
        self.age = age
        self.course = course

    def introduce(self):
        return (
            f"My name is {self.name}, "
            f"I am {self.age} years old, "
            f"and I study {self.course}."
        )


student1 = Student(
    "Ahmed",
    21,
    "Artificial Intelligence"
)

student2 = Student(
    "Fatima",
    22,
    "Computer Science"
)

print(student1.introduce())
print(student2.introduce())


# ==========================================================
# SECTION 2: ATTRIBUTES AND METHODS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 2: ATTRIBUTES AND METHODS")
print("=" * 65)


class Laptop:

    def __init__(self, brand, processor, ram):
        self.brand = brand
        self.processor = processor
        self.ram = ram

    def specifications(self):
        return (
            f"Brand: {self.brand}\n"
            f"Processor: {self.processor}\n"
            f"RAM: {self.ram} GB"
        )

    def upgrade_ram(self, additional_ram):
        if additional_ram <= 0:
            raise ValueError("RAM upgrade must be positive.")

        self.ram += additional_ram


laptop = Laptop("Dell", "Intel Core i7", 16)

print(laptop.specifications())

laptop.upgrade_ram(16)

print("\nAfter upgrade:")
print(laptop.specifications())


# ==========================================================
# SECTION 3: CONSTRUCTORS AND INITIALIZATION
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 3: CONSTRUCTORS")
print("=" * 65)


class Employee:

    def __init__(
        self,
        employee_id,
        name,
        department,
        salary
    ):

        if salary < 0:
            raise ValueError("Salary cannot be negative.")

        self.employee_id = employee_id
        self.name = name
        self.department = department
        self.salary = salary

    def display(self):

        print(f"ID: {self.employee_id}")
        print(f"Name: {self.name}")
        print(f"Department: {self.department}")
        print(f"Salary: {self.salary}")


employee = Employee(
    101,
    "Abdulsamad",
    "Engineering",
    50000
)

employee.display()


# ==========================================================
# SECTION 4: INSTANCE VARIABLES AND CLASS VARIABLES
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 4: INSTANCE AND CLASS VARIABLES")
print("=" * 65)


class UniversityStudent:

    university_name = "Global University"

    total_students = 0

    def __init__(self, name, course):

        self.name = name
        self.course = course

        UniversityStudent.total_students += 1

    def show(self):

        print(
            f"{self.name} studies "
            f"{self.course} at "
            f"{self.university_name}"
        )


u1 = UniversityStudent("Ahmed", "Python")

u2 = UniversityStudent("Fatima", "AI")

u3 = UniversityStudent("Samad", "Data Science")

u1.show()
u2.show()
u3.show()

print(
    "Total students:",
    UniversityStudent.total_students
)


# ==========================================================
# SECTION 5: INSTANCE METHODS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 5: INSTANCE METHODS")
print("=" * 65)


class Calculator:

    def __init__(self, initial_value=0):

        self.value = initial_value

    def add(self, number):

        self.value += number

        return self.value

    def subtract(self, number):

        self.value -= number

        return self.value

    def multiply(self, number):

        self.value *= number

        return self.value


calculator = Calculator(10)

print("Initial:", calculator.value)

print("After addition:", calculator.add(5))

print("After subtraction:", calculator.subtract(3))

print("After multiplication:", calculator.multiply(2))


# ==========================================================
# SECTION 6: CLASS METHODS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 6: CLASS METHODS")
print("=" * 65)


class Account:

    bank_name = "Engineering Bank"

    def __init__(self, owner, balance):

        self.owner = owner
        self.balance = balance

    @classmethod
    def change_bank_name(cls, new_name):

        cls.bank_name = new_name

    @classmethod
    def from_string(cls, account_string):

        owner, balance = account_string.split(",")

        return cls(owner, float(balance))


account1 = Account.from_string("Ahmed,1500")

print(account1.owner)
print(account1.balance)

Account.change_bank_name("Python Bank")

print(Account.bank_name)


# ==========================================================
# SECTION 7: STATIC METHODS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 7: STATIC METHODS")
print("=" * 65)


class Mathematics:

    @staticmethod
    def is_even(number):

        return number % 2 == 0

    @staticmethod
    def square(number):

        return number ** 2

    @staticmethod
    def factorial(number):

        if number < 0:
            raise ValueError("Number cannot be negative.")

        result = 1

        for value in range(1, number + 1):

            result *= value

        return result


print(Mathematics.is_even(10))

print(Mathematics.square(5))

print(Mathematics.factorial(5))


# ==========================================================
# SECTION 8: ENCAPSULATION
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 8: ENCAPSULATION")
print("=" * 65)


class BankAccount:

    def __init__(self, owner, initial_balance=0):

        if initial_balance < 0:
            raise ValueError("Initial balance cannot be negative.")

        self.owner = owner
        self.__balance = initial_balance

    def deposit(self, amount):

        if amount <= 0:
            raise ValueError("Deposit must be positive.")

        self.__balance += amount

        return self.__balance

    def withdraw(self, amount):

        if amount <= 0:
            raise ValueError("Withdrawal must be positive.")

        if amount > self.__balance:
            raise ValueError("Insufficient balance.")

        self.__balance -= amount

        return self.__balance

    def get_balance(self):

        return self.__balance


bank_account = BankAccount("Samad", 1000)

print("Balance:", bank_account.get_balance())

bank_account.deposit(500)

print("After deposit:", bank_account.get_balance())

bank_account.withdraw(200)

print("After withdrawal:", bank_account.get_balance())


# ==========================================================
# SECTION 9: PROPERTY DECORATORS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 9: PROPERTY DECORATORS")
print("=" * 65)


class Person:

    def __init__(self, name, age):

        self.name = name
        self.age = age

    @property
    def age(self):

        return self._age

    @age.setter
    def age(self, value):

        if value < 0:
            raise ValueError("Age cannot be negative.")

        self._age = value


person = Person("Ahmed", 21)

print(person.age)

person.age = 22

print(person.age)


# ==========================================================
# SECTION 10: INHERITANCE
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 10: INHERITANCE")
print("=" * 65)


class Animal:

    def __init__(self, name):

        self.name = name

    def eat(self):

        print(f"{self.name} is eating.")

    def sleep(self):

        print(f"{self.name} is sleeping.")


class Dog(Animal):

    def bark(self):

        print(f"{self.name} says woof!")


class Cat(Animal):

    def meow(self):

        print(f"{self.name} says meow!")


dog = Dog("Buddy")

cat = Cat("Whiskers")

dog.eat()

dog.bark()

cat.sleep()

cat.meow()


# ==========================================================
# SECTION 11: METHOD OVERRIDING
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 11: METHOD OVERRIDING")
print("=" * 65)


class Vehicle:

    def start(self):

        print("Vehicle is starting.")


class Car(Vehicle):

    def start(self):

        print("Car engine started.")


class ElectricCar(Vehicle):

    def start(self):

        print("Electric motor started silently.")


vehicle = Vehicle()

car = Car()

electric_car = ElectricCar()

vehicle.start()

car.start()

electric_car.start()


# ==========================================================
# SECTION 12: SUPER()
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 12: SUPER()")
print("=" * 65)


class Parent:

    def __init__(self, name):

        self.name = name

    def introduce(self):

        print(f"My name is {self.name}.")


class Child(Parent):

    def __init__(self, name, school):

        super().__init__(name)

        self.school = school

    def introduce(self):

        super().introduce()

        print(f"I study at {self.school}.")


child = Child("Samad", "Engineering University")

child.introduce()


# ==========================================================
# SECTION 13: POLYMORPHISM
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 13: POLYMORPHISM")
print("=" * 65)


class Shape:

    def area(self):

        raise NotImplementedError


class Rectangle(Shape):

    def __init__(self, width, height):

        self.width = width

        self.height = height

    def area(self):

        return self.width * self.height


class Circle(Shape):

    def __init__(self, radius):

        self.radius = radius

    def area(self):

        return 3.141592653589793 * self.radius ** 2


shapes = [

    Rectangle(10, 5),

    Circle(7)

]

for shape in shapes:

    print("Area:", round(shape.area(), 2))


# ==========================================================
# SECTION 14: ABSTRACTION
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 14: ABSTRACTION")
print("=" * 65)


class PaymentMethod(ABC):

    @abstractmethod
    def process_payment(self, amount):

        pass


class CardPayment(PaymentMethod):

    def process_payment(self, amount):

        print(f"Processing card payment: {amount}")


class MobilePayment(PaymentMethod):

    def process_payment(self, amount):

        print(f"Processing mobile payment: {amount}")


payments = [

    CardPayment(),

    MobilePayment()

]

for payment in payments:

    payment.process_payment(100)


# ==========================================================
# SECTION 15: COMPOSITION
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 15: COMPOSITION")
print("=" * 65)


class Engine:

    def start(self):

        print("Engine started.")


class CarWithEngine:

    def __init__(self, engine):

        self.engine = engine

    def start(self):

        self.engine.start()

        print("Car is ready.")


engine = Engine()

car = CarWithEngine(engine)

car.start()


# ==========================================================
# SECTION 16: SPECIAL METHODS
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 16: SPECIAL METHODS")
print("=" * 65)


class Book:

    def __init__(self, title, author):

        self.title = title

        self.author = author

    def __str__(self):

        return f"{self.title} by {self.author}"

    def __repr__(self):

        return (
            f"Book(title={self.title!r}, "
            f"author={self.author!r})"
        )

    def __eq__(self, other):

        if not isinstance(other, Book):

            return NotImplemented

        return (
            self.title == other.title
            and self.author == other.author
        )


book1 = Book("Python Engineering", "Samad")

book2 = Book("Python Engineering", "Samad")

print(book1)

print(repr(book1))

print("Books equal:", book1 == book2)


# ==========================================================
# SECTION 17: DATACLASSES
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 17: DATACLASSES")
print("=" * 65)


@dataclass
class Course:

    course_id: int

    name: str

    duration_months: int

    instructor: str


course = Course(

    101,

    "Artificial Intelligence",

    14,

    "Engineering Instructor"

)

print(course)


# ==========================================================
# SECTION 18: MULTIPLE INHERITANCE
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 18: MULTIPLE INHERITANCE")
print("=" * 65)


class Camera:

    def take_photo(self):

        print("Photo captured.")


class Phone:

    def make_call(self):

        print("Calling...")


class Smartphone(Camera, Phone):

    def browse(self):

        print("Browsing the internet.")


smartphone = Smartphone()

smartphone.take_photo()

smartphone.make_call()

smartphone.browse()


# ==========================================================
# SECTION 19: METHOD RESOLUTION ORDER
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 19: METHOD RESOLUTION ORDER")
print("=" * 65)


class A:

    def show(self):

        print("Class A")


class B(A):

    def show(self):

        print("Class B")


class C(A):

    def show(self):

        print("Class C")


class D(B, C):

    pass


obj = D()

obj.show()

print("MRO:", [cls.__name__ for cls in D.mro()])


# ==========================================================
# SECTION 20: COMPOSITION WITH A DATABASE
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 20: DATABASE COMPOSITION")
print("=" * 65)


import sqlite3


class DatabaseManager:

    def __init__(self, database_name):

        self.database_name = database_name

    def connect(self):

        return sqlite3.connect(self.database_name)

    def initialize(self):

        with self.connect() as connection:

            connection.execute("""

                CREATE TABLE IF NOT EXISTS oop_students (

                    id INTEGER PRIMARY KEY,

                    name TEXT NOT NULL,

                    course TEXT NOT NULL

                )

            """)

    def add_student(self, name, course):

        with self.connect() as connection:

            connection.execute(

                """

                INSERT INTO oop_students (name, course)

                VALUES (?, ?)

                """,

                (name, course)

            )

    def get_students(self):

        with self.connect() as connection:

            connection.row_factory = sqlite3.Row

            return connection.execute(

                "SELECT * FROM oop_students ORDER BY id"

            ).fetchall()


class StudentService:

    def __init__(self, database_manager):

        self.database = database_manager

    def register(self, name, course):

        if not name.strip():

            raise ValueError("Student name is required.")

        if not course.strip():

            raise ValueError("Course is required.")

        self.database.add_student(name, course)

    def list_students(self):

        return self.database.get_students()


database = DatabaseManager("day17_oop.db")

database.initialize()

student_service = StudentService(database)

student_service.register(
    "Abdulsamad",
    "AI Systems Engineering"
)

student_service.register(
    "Ahmed",
    "Python Engineering"
)

for record in student_service.list_students():

    print(dict(record))


# ==========================================================
# SECTION 21: SOLID PRINCIPLES INTRODUCTION
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 21: SOLID PRINCIPLES")
print("=" * 65)


class NotificationSender(ABC):

    @abstractmethod
    def send(self, message):

        pass


class EmailSender(NotificationSender):

    def send(self, message):

        print("EMAIL:", message)


class ConsoleSender(NotificationSender):

    def send(self, message):

        print("CONSOLE:", message)


class NotificationService:

    def __init__(self, sender):

        self.sender = sender

    def notify(self, message):

        self.sender.send(message)


email_service = NotificationService(EmailSender())

console_service = NotificationService(ConsoleSender())

email_service.notify("Welcome to AI Engineering.")

console_service.notify("Day 17 completed.")


# ==========================================================
# SECTION 22: OOP KNOWLEDGE CHECK
# ==========================================================

print("\n" + "=" * 65)
print("SECTION 22: KNOWLEDGE CHECK")
print("=" * 65)


questions = [

    (
        "What is a class?",
        "A blueprint for creating objects."
    ),

    (
        "What is an object?",
        "An instance of a class."
    ),

    (
        "What is inheritance?",
        "A mechanism for deriving classes from other classes."
    ),

    (
        "What is encapsulation?",
        "Bundling data and behaviour while controlling access."
    ),

    (
        "What is polymorphism?",
        "Using a common interface for different implementations."
    ),

    (
        "What is abstraction?",
        "Exposing essential behaviour while hiding implementation details."
    ),

    (
        "What is composition?",
        "Building objects using other objects."
    ),

    (
        "What is self?",
        "A reference to the current instance."
    )

]

for number, (question, answer) in enumerate(questions, 1):

    print(f"\n{number}. {question}")

    print("Answer:", answer)


# ==========================================================
# SECTION 23: FINAL SUMMARY
# ==========================================================

print("\n" + "=" * 65)

print("DAY 17 — OOP LESSON COMPLETED")

print("=" * 65)

print("""
Today we studied:

1. Classes
2. Objects
3. Constructors
4. Attributes
5. Methods
6. Encapsulation
7. Properties
8. Inheritance
9. Polymorphism
10. Abstraction
11. Composition
12. Special Methods
13. Dataclasses
14. Multiple Inheritance
15. MRO
16. Database Integration
17. SOLID Principles

NEXT:
DAY 18 — ADVANCED OBJECT-ORIENTED PROGRAMMING
AND SOFTWARE ENGINEERING.
""")

print("=" * 65)
