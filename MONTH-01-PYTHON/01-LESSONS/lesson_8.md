
# DAY 08 — OBJECT-ORIENTED PROGRAMMING (OOP)

## AI SYSTEMS ENGINEERING
**Month 01: Python Programming**

**Student:** Abdulsamad Mohamed Hussein  
**Lesson:** Day 08  
**Subject:** Object-Oriented Programming  
**Level:** Beginner to Intermediate  
**Focus:** Python Software Engineering and AI Development

---

# TABLE OF CONTENTS

1. Introduction to OOP
2. Understanding Classes
3. Understanding Objects
4. Constructors and `__init__`
5. Understanding `self`
6. Instance Attributes
7. Class Attributes
8. Instance Methods
9. Class Methods
10. Static Methods
11. Encapsulation
12. Getters and Setters
13. Properties
14. Inheritance
15. Types of Inheritance
16. The `super()` Function
17. Method Overriding
18. Polymorphism
19. Duck Typing
20. Abstraction
21. Composition
22. Aggregation
23. Special Methods
24. Operator Overloading
25. Dataclasses
26. Object Relationships
27. Exception Handling in Classes
28. Student Management System
29. Bank Account Management
30. Inventory Management
31. AI Model Management
32. OOP in Deep Learning
33. Advantages of OOP
34. Disadvantages of OOP
35. Best Practices
36. Practical Exercises
37. Revision Questions
38. Assessment
39. Summary
40. Learning Philosophy

---

# PART 1: INTRODUCTION TO OBJECT-ORIENTED PROGRAMMING

## 1.1 What Is Object-Oriented Programming?

Object-Oriented Programming (OOP) is a programming paradigm that organizes software around objects.

An object combines data and behavior.

Data describes an object, while behavior describes what that object can do.

For example, consider a student.

Student data:
- Name
- Age
- Student ID
- University
- Course

Student behavior:
- Study
- Attend classes
- Complete assignments
- Take examinations
- Display academic information

OOP allows us to represent these real-world concepts in Python.

## 1.2 Why Do We Need OOP?

Imagine developing a university management system.

Without OOP, we might create hundreds of separate variables and functions.

This can make the program difficult to organize.

OOP helps us group related information and operations into reusable structures.

Important benefits:

1. Code organization.
2. Code reusability.
3. Easier maintenance.
4. Better abstraction.
5. Easier expansion.
6. Improved modularity.
7. Better representation of complex systems.

## 1.3 Procedural Programming vs OOP

| Procedural Programming | Object-Oriented Programming |
|---|---|
| Organizes code around functions | Organizes code around objects |
| Focuses on procedures | Focuses on objects |
| Data may be passed between functions | Objects combine data and behavior |
| Suitable for many smaller tasks | Useful for larger structured systems |

Both approaches are useful. Neither is automatically better for every problem.

---

# PART 2: CLASSES AND OBJECTS

## 2.1 What Is a Class?

A class is a blueprint for creating objects.

It defines the attributes and methods that instances can have.

Example:

```python
class Student:
    pass
```

The keyword `class` defines a new class.

The word `Student` is the class name.

`pass` means that the class currently has no implementation.

## 2.2 What Is an Object?

An object is an instance of a class.

Example:

```python
class Student:
    pass

student_one = Student()
student_two = Student()
```

We have created two different objects from one class.

## 2.3 Real-World Example

Think about a house design.

The architectural design is the class.

Each house built using that design is an object.

One design can produce many houses.

Similarly, one Python class can create many objects.

## 2.4 Creating a Practical Class

```python
class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(self.name)
        print(self.age)


student = Student("Abdulsamad", 22)

student.introduce()
```

Output:

```text
Abdulsamad
22
```

## 2.5 Important Vocabulary

- Class: Blueprint.
- Object: Instance of a class.
- Attribute: Data belonging to an object or class.
- Method: Function defined inside a class.
- Instance: A particular object created from a class.

---

# PART 3: CONSTRUCTORS AND SELF

## 3.1 What Is a Constructor?

In Python, `__init__()` is an initialization method.

It runs automatically when an instance is created.

Example:

```python
class Employee:

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary


employee = Employee("Ali", 5000)
```

The initialization method receives the values provided during object creation.

Technically, Python creates the object before calling `__init__()` to initialize it.

## 3.2 Understanding Self

`self` refers to the current instance.

Example:

```python
class Person:

    def __init__(self, name):
        self.name = name

    def show_name(self):
        print(self.name)


person = Person("Abdulsamad")

person.show_name()
```

When we execute:

```python
person.show_name()
```

Python automatically passes the instance to the method.

The name `self` is a convention, not a reserved keyword.

## 3.3 Why Is Self Important?

Without `self`, instance methods would not have the conventional way to access their object's attributes.

Consider:

```python
class Laptop:

    def __init__(self, brand):
        self.brand = brand

    def display(self):
        print(self.brand)
```

Each laptop object can have its own brand.

## 3.4 Multiple Objects

```python
laptop_one = Laptop("Dell")
laptop_two = Laptop("Lenovo")
laptop_three = Laptop("HP")
```

Each object maintains its own instance data.

---

# PART 4: ATTRIBUTES

## 4.1 What Are Attributes?

Attributes are variables associated with classes or objects.

There are two major categories:

1. Instance attributes.
2. Class attributes.

## 4.2 Instance Attributes

Instance attributes belong to individual instances.

```python
class Student:

    def __init__(self, name):
        self.name = name


student_one = Student("Ali")
student_two = Student("Sara")

print(student_one.name)
print(student_two.name)
```

The objects have different names.

## 4.3 Class Attributes

Class attributes are associated with the class itself.

```python
class Student:

    university = "Guangxi University"

    def __init__(self, name):
        self.name = name


student = Student("Abdulsamad")

print(student.university)
print(Student.university)
```

## 4.4 Difference Between Class and Instance Attributes

| Instance Attribute | Class Attribute |
|---|---|
| Belongs to an instance | Belongs to the class |
| Can differ between objects | Shared unless overridden |
| Commonly initialized using self | Defined in the class body |

Be careful with mutable class attributes such as lists and dictionaries. They can unintentionally be shared between instances.

Use `default_factory` with dataclasses or initialize separate mutable values in `__init__()`.

---

# PART 5: METHODS

## 5.1 What Are Methods?

Methods are functions defined inside classes.

They describe the behavior of objects or classes.

Python provides three common method categories.

## 5.2 Instance Methods

Instance methods receive `self`.

```python
class Calculator:

    def __init__(self, number):
        self.number = number

    def square(self):
        return self.number ** 2


calculator = Calculator(5)

print(calculator.square())
```

Instance methods work with individual object information.

## 5.3 Class Methods

Class methods receive the class as `cls`.

```python
class Employee:

    company = "AI Systems"

    @classmethod
    def change_company(cls, name):
        cls.company = name


Employee.change_company("AI Engineering Lab")

print(Employee.company)
```

Class methods can update class-level information.

## 5.4 Static Methods

Static methods do not automatically receive `self` or `cls`.

```python
class Mathematics:

    @staticmethod
    def multiply(a, b):
        return a * b


print(Mathematics.multiply(5, 10))
```

They are useful for utility operations logically related to a class.

## 5.5 Method Comparison

| Method | Automatic Argument | Use |
|---|---|---|
| Instance | self | Instance data |
| Class | cls | Class data |
| Static | None | Utility operations |

---

# PART 6: ENCAPSULATION

## 6.1 What Is Encapsulation?

Encapsulation combines data and related methods inside a class and provides controlled ways to interact with an object's state.

It helps prevent accidental invalid modifications.

## 6.2 Python Attribute Naming

Python commonly uses three naming conventions.

### Public Attributes

```python
self.name = "Ali"
```

Accessible normally.

### Protected-by-convention Attributes

```python
self._salary = 5000
```

A single underscore indicates that an attribute is intended for internal use.

It does not enforce access restrictions.

### Name-mangled Attributes

```python
self.__balance = 1000
```

Double leading underscores trigger name mangling.

They make accidental name collisions less likely, but do not provide absolute privacy.

## 6.3 Bank Account Example

```python
class BankAccount:

    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def get_balance(self):
        return self.__balance


account = BankAccount(1000)

account.deposit(500)

print(account.get_balance())
```

## 6.4 Why Is Encapsulation Important?

Imagine an inventory system.

If stock can be changed without validation, it may become negative.

Encapsulation allows us to provide controlled operations such as:

- Add stock.
- Sell products.
- Check available stock.
- Calculate inventory value.

---

# PART 7: GETTERS, SETTERS AND PROPERTIES

## 7.1 Getters

A getter retrieves an attribute's value.

## 7.2 Setters

A setter controls how an attribute is updated.

## 7.3 Properties

Python's `@property` decorator provides a convenient interface for controlled attribute access.

Example:

```python
class Student:

    def __init__(self, age):
        self.age = age

    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, value):
        if value < 0:
            raise ValueError("Age cannot be negative")

        self._age = value


student = Student(22)

print(student.age)

student.age = 23
```

## 7.4 Why Use Properties?

Properties help us:

1. Validate data.
2. Maintain valid object state.
3. Calculate values dynamically.
4. Change internal implementation without changing the public interface.

---

# PART 8: INHERITANCE

## 8.1 What Is Inheritance?

Inheritance allows one class to reuse and extend behavior from another class.

The existing class is commonly called the parent or base class.

The new class is called the child or derived class.

## 8.2 Example

```python
class Animal:

    def eat(self):
        print("Eating")


class Dog(Animal):

    def bark(self):
        print("Barking")


dog = Dog()

dog.eat()
dog.bark()
```

The Dog class inherits the `eat()` method.

## 8.3 Benefits of Inheritance

- Reuse existing behavior.
- Reduce duplication.
- Organize related classes.
- Extend existing functionality.
- Support polymorphism.

## 8.4 Types of Inheritance

### Single Inheritance

One child inherits from one parent.

### Multiple Inheritance

One child inherits from multiple parents.

### Multilevel Inheritance

A class inherits from a class that already inherits from another class.

### Hierarchical Inheritance

Multiple child classes inherit from one parent.

### Hybrid Inheritance

A combination of inheritance patterns.

---

# PART 9: THE SUPER FUNCTION

## 9.1 Understanding super()

The `super()` function provides access to methods according to the method resolution order.

It is frequently used to initialize inherited attributes.

Example:

```python
class Animal:

    def __init__(self, name):
        self.name = name


class Dog(Animal):

    def __init__(self, name, breed):
        super().__init__(name)
        self.breed = breed


dog = Dog("Max", "German Shepherd")

print(dog.name)
print(dog.breed)
```

## 9.2 Why Use super()?

It helps avoid unnecessarily repeating parent initialization logic.

It is also important when working with cooperative multiple inheritance.

## 9.3 Method Resolution Order

Python uses the Method Resolution Order (MRO) to determine where inherited methods are found.

You can inspect it using:

```python
print(Dog.mro())
```

---

# PART 10: METHOD OVERRIDING

## 10.1 What Is Method Overriding?

Method overriding occurs when a child class provides its own implementation of an inherited method.

Example:

```python
class Animal:

    def speak(self):
        print("Animal sound")


class Dog(Animal):

    def speak(self):
        print("Woof")


dog = Dog()

dog.speak()
```

The child class implementation is used.

## 10.2 Why Override Methods?

Different classes may need different behavior even when they share a common interface.

Examples:

- A car drives.
- A boat sails.
- An airplane flies.

Each can implement its own movement behavior.

---

# PART 11: POLYMORPHISM

## 11.1 What Is Polymorphism?

Polymorphism means that different objects can respond to the same operation in different ways.

Example:

```python
class Dog:

    def speak(self):
        return "Woof"


class Cat:

    def speak(self):
        return "Meow"


animals = [Dog(), Cat()]

for animal in animals:
    print(animal.speak())
```

The same method call produces different behavior.

## 11.2 Polymorphism in Software Engineering

Consider a payment application.

Different payment systems might implement:

- Credit card payment.
- Mobile payment.
- Bank transfer.
- Digital wallet payment.

The application can use a common payment interface.

## 11.3 Polymorphism in AI Engineering

Different machine learning models can expose similar operations.

For example:

```python
class LinearModel:

    def predict(self, data):
        return "Linear prediction"


class NeuralModel:

    def predict(self, data):
        return "Neural network prediction"


models = [LinearModel(), NeuralModel()]

for model in models:
    print(model.predict(None))
```

Different models respond to the same method call.

---

# PART 12: DUCK TYPING

## 12.1 What Is Duck Typing?

Duck typing is a Python programming concept.

The idea is that an object can be used based on the operations it supports rather than requiring it to belong to a particular class hierarchy.

Example:

```python
class PDF:

    def open(self):
        print("Opening PDF")


class Image:

    def open(self):
        print("Opening image")


def open_file(file):
    file.open()


open_file(PDF())
open_file(Image())
```

Both objects support the required operation.

This makes Python flexible.

---

# PART 13: ABSTRACTION

## 13.1 What Is Abstraction?

Abstraction exposes essential behavior while hiding implementation details.

It helps users work with a clear interface without needing to understand every internal operation.

## 13.2 Abstract Base Classes

Python provides the `abc` module.

Example:

```python
from abc import ABC, abstractmethod


class Shape(ABC):

    @abstractmethod
    def area(self):
        pass


class Rectangle(Shape):

    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height
```

A concrete child class must implement inherited abstract methods before it can be instantiated.

## 13.3 Why Abstraction Matters

Consider a machine learning application.

A user may call:

```python
model.predict(data)
```

The user does not necessarily need to know every internal mathematical operation.

The implementation is separated from the public interface.

---

# PART 14: COMPOSITION

## 14.1 What Is Composition?

Composition is a design technique in which one object contains or uses another object as part of its functionality.

It commonly represents a HAS-A relationship.

Example:

```python
class Engine:

    def start(self):
        print("Engine started")


class Car:

    def __init__(self):
        self.engine = Engine()

    def start(self):
        self.engine.start()


car = Car()
car.start()
```

A car HAS an engine.

## 14.2 Why Composition Matters

Composition allows systems to be assembled from smaller components.

Examples:

- A computer has a processor.
- A neural network has layers.
- A training pipeline has preprocessing and training components.
- An application has services.

Composition often makes systems easier to extend without complicated inheritance hierarchies.

---

# PART 15: AGGREGATION

## 15.1 What Is Aggregation?

Aggregation is a relationship in which one object references another object that can exist independently.

Example:

```python
class Teacher:

    def __init__(self, name):
        self.name = name


class Department:

    def __init__(self, teacher):
        self.teacher = teacher


teacher = Teacher("Mr Ali")

department = Department(teacher)

print(department.teacher.name)
```

The teacher can exist independently of the department object.

## 15.2 Composition vs Aggregation

| Composition | Aggregation |
|---|---|
| Stronger ownership relationship | Weaker ownership relationship |
| Components are often managed by the owner | Referenced objects can exist independently |
| Example: Car and its engine in a simple model | Example: Department and teacher |

These distinctions are design concepts, not strict automatic Python language rules.

---

# PART 16: SPECIAL METHODS

## 16.1 What Are Dunder Methods?

Dunder means double underscore.

Special methods define how objects interact with Python's built-in operations.

Examples:

| Method | Purpose |
|---|---|
| `__init__` | Initialize instances |
| `__str__` | Human-readable representation |
| `__repr__` | Developer-oriented representation |
| `__len__` | Support len() |
| `__eq__` | Equality |
| `__lt__` | Less-than comparison |
| `__add__` | Addition |
| `__iter__` | Iteration |
| `__call__` | Calling an object |

## 16.2 Example

```python
class Book:

    def __init__(self, title):
        self.title = title

    def __str__(self):
        return self.title


book = Book("Python Engineering")

print(book)
```

The `print()` function uses the string representation.

## 16.3 Why Special Methods Matter

They allow custom objects to work naturally with Python operations.

This makes classes more intuitive to use.

---

# PART 17: OPERATOR OVERLOADING

## 17.1 What Is Operator Overloading?

Operator overloading allows a class to define how supported operators behave with its objects.

Example:

```python
class Vector:

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vector(
            self.x + other.x,
            self.y + other.y
        )


first = Vector(2, 3)
second = Vector(4, 5)

result = first + second
```

The `+` operator uses the class's `__add__()` implementation.

## 17.2 Common Operator Methods

- `__add__`: Addition.
- `__sub__`: Subtraction.
- `__mul__`: Multiplication.
- `__truediv__`: Division.
- `__eq__`: Equality.
- `__lt__`: Less than.
- `__gt__`: Greater than.

---

# PART 18: DATACLASSES

## 18.1 What Is a Dataclass?

A dataclass is a Python feature that simplifies classes primarily used to store data.

Example:

```python
from dataclasses import dataclass


@dataclass
class Student:

    name: str
    age: int
    course: str


student = Student(
    "Abdulsamad",
    22,
    "Artificial Intelligence"
)

print(student)
```

Python automatically generates useful methods.

By default, these include:

- `__init__`
- `__repr__`
- `__eq__`

## 18.2 Default Values

```python
@dataclass
class Course:

    name: str
    duration: int
    completed: bool = False
```

## 18.3 Mutable Default Values

For lists and dictionaries, use `default_factory`.

```python
from dataclasses import dataclass, field


@dataclass
class Student:

    name: str
    subjects: list = field(default_factory=list)
```

This gives each instance its own list.

---

# PART 19: EXCEPTION HANDLING IN CLASSES

## 19.1 Why Handle Exceptions?

Object-oriented applications must handle invalid operations safely.

Examples:

- Invalid account deposits.
- Insufficient balance.
- Negative inventory.
- Invalid model accuracy.
- Missing student records.

## 19.2 Example

```python
class Calculator:

    def divide(self, a, b):
        try:
            return a / b

        except ZeroDivisionError:
            print("Cannot divide by zero.")
            return None
```

## 19.3 Custom Exceptions

Python allows us to define application-specific exceptions.

```python
class InsufficientBalanceError(Exception):
    pass


class Account:

    def __init__(self, balance):
        self.balance = balance

    def withdraw(self, amount):
        if amount > self.balance:
            raise InsufficientBalanceError(
                "Not enough money."
            )

        self.balance -= amount
```

Custom exceptions help make larger applications easier to understand and maintain.

---

# PART 20: PRACTICAL PROJECT ONE
# STUDENT MANAGEMENT SYSTEM

## 20.1 Project Description

Build a student management system using OOP.

The system should manage student information and academic performance.

## 20.2 Requirements

1. Register students.
2. Store student IDs.
3. Store student names.
4. Store examination scores.
5. Calculate grades.
6. Search for students.
7. Display all students.
8. Calculate class averages.
9. Validate examination scores.
10. Prevent duplicate student IDs.

## 20.3 Suggested Classes

**Student**

Stores student information.

**StudentManagementSystem**

Manages the student collection.

## 20.4 Learning Outcomes

You will practice:

- Classes.
- Objects.
- Constructors.
- Methods.
- Dictionaries.
- Encapsulation.
- Validation.
- Object relationships.

---

# PART 21: PRACTICAL PROJECT TWO
# BANK ACCOUNT MANAGEMENT

## 21.1 Project Description

Build a basic banking application.

## 21.2 Requirements

- Create accounts.
- Store account owners.
- Maintain account balances.
- Deposit funds.
- Withdraw funds.
- Validate transaction amounts.
- Prevent invalid withdrawals.
- Display account information.

## 21.3 Suggested Class

```python
class BankAccount:

    def __init__(self, owner, balance):
        self.owner = owner
        self._balance = balance

    def deposit(self, amount):
        pass

    def withdraw(self, amount):
        pass

    def get_balance(self):
        pass
```

## 21.4 Engineering Lessons

This project introduces controlled object state and business rules.

---

# PART 22: PRACTICAL PROJECT THREE
# INVENTORY MANAGEMENT

## 22.1 Project Description

Develop a product inventory application.

## 22.2 Requirements

- Register products.
- Store product names.
- Store product prices.
- Track stock quantities.
- Add stock.
- Sell products.
- Calculate inventory value.
- Display available products.

## 22.3 Suggested Classes

1. Product.
2. Inventory.
3. InventoryManager.

## 22.4 Learning Outcomes

You will practice composition, collections of objects, validation and object methods.

---

# PART 23: PRACTICAL PROJECT FOUR
# AI MODEL MANAGEMENT SYSTEM

## 23.1 Project Description

Create a simple AI model registry.

This project connects Python OOP with machine learning engineering.

Each model should have:

- Model name.
- Model architecture.
- Dataset.
- Accuracy.
- Version.
- Training status.

## 23.2 Example Model Types

- Linear Regression.
- Logistic Regression.
- Decision Tree.
- Random Forest.
- CNN.
- RNN.
- Transformer.

## 23.3 Suggested Class Structure

**AIModel**

Stores model information.

**ModelRegistry**

Stores and retrieves models.

**ModelEvaluator**

Tracks evaluation results.

**TrainingPipeline**

Coordinates training operations.

## 23.4 Future Development

Later, we can extend this project to work with actual machine learning models using:

- NumPy.
- Pandas.
- Scikit-learn.
- PyTorch.
- TensorFlow.

---

# PART 24: OOP AND DEEP LEARNING

## 24.1 Why Learn OOP Before PyTorch?

Deep learning frameworks use object-oriented design extensively.

PyTorch neural networks are commonly defined by creating classes that inherit from `nn.Module`.

Example:

```python
import torch.nn as nn


class NeuralNetwork(nn.Module):

    def __init__(self):

        super().__init__()

        self.layers = nn.Sequential(
            nn.Linear(10, 64),
            nn.ReLU(),
            nn.Linear(64, 3)
        )

    def forward(self, x):

        return self.layers(x)
```

## 24.2 Understanding the Example

`nn.Module` is the base class for PyTorch neural network modules.

`super().__init__()` initializes the parent class.

`self.layers` stores the network layers.

`forward()` describes how input data passes through the network.

The network contains:

1. Input layer.
2. Hidden layer.
3. ReLU activation.
4. Output layer.

This example is an introduction to the structure, not a complete training program.

## 24.3 OOP Concepts Used in PyTorch

| OOP Concept | PyTorch Connection |
|---|---|
| Classes | Neural network models |
| Inheritance | nn.Module |
| Constructors | Model initialization |
| Attributes | Layers and parameters |
| Methods | forward() |
| Composition | Networks containing layers |

## 24.4 Future Computer Vision Connection

When we study CNNs, we will build neural network classes containing:

- Convolutional layers.
- Activation functions.
- Pooling layers.
- Fully connected layers.

Understanding OOP now will make that work easier.

---

# PART 25: ADVANTAGES OF OOP

1. Code reusability.
2. Better organization.
3. Modularity.
4. Easier maintenance.
5. Encapsulation.
6. Abstraction.
7. Extensibility.
8. Improved modeling of complex systems.
9. Support for reusable interfaces.
10. Easier testing of isolated components.

---

# PART 26: DISADVANTAGES OF OOP

OOP is powerful, but it is not the correct choice for every problem.

Potential disadvantages:

1. Additional code for simple problems.
2. More concepts to learn.
3. Poorly designed inheritance can become complicated.
4. Excessive abstraction can make code difficult to follow.
5. Unnecessary objects can add complexity.
6. Overengineering can slow development.

The goal is to use OOP when it makes the software clearer and easier to maintain.

---

# PART 27: PYTHON OOP BEST PRACTICES

1. Use descriptive class names.
2. Use PascalCase for class names.
3. Use snake_case for methods and attributes.
4. Keep classes focused on clear responsibilities.
5. Avoid unnecessary inheritance.
6. Prefer composition when it provides a simpler design.
7. Validate important data.
8. Write useful docstrings.
9. Use type hints when helpful.
10. Write unit tests.
11. Handle exceptions appropriately.
12. Avoid unnecessary global state.
13. Keep methods reasonably small.
14. Follow PEP 8 conventions.
15. Prefer clear code over clever code.

---

# PART 28: BEGINNER EXERCISES

Complete these exercises independently.

### Exercise 1: Student Class

Create a Student class with:

- Name.
- Age.
- University.
- Course.

Create three objects.

### Exercise 2: Car Class

Create a Car class with:

- Brand.
- Model.
- Year.
- Color.

Add a method that displays the specifications.

### Exercise 3: Calculator Class

Implement:

- Addition.
- Subtraction.
- Multiplication.
- Division.
- Power.

### Exercise 4: Employee Class

Create employees with different salaries.

Add a method that calculates an annual salary.

### Exercise 5: Laptop Class

Create laptops with different RAM and storage capacities.

---

# PART 29: INTERMEDIATE EXERCISES

### Exercise 6: Inheritance

Create an Animal parent class and Dog and Cat child classes.

### Exercise 7: Encapsulation

Create a bank account with a controlled balance.

### Exercise 8: Properties

Create a Temperature class that converts Celsius to Fahrenheit.

### Exercise 9: Polymorphism

Create multiple classes with a common `calculate()` method.

### Exercise 10: Abstraction

Create an abstract Shape class with Rectangle and Circle implementations.

### Exercise 11: Composition

Create a Computer class containing Processor and Memory objects.

### Exercise 12: Dataclasses

Create a Student dataclass with a list of subjects.

### Exercise 13: Operator Overloading

Create a Vector class that supports addition.

### Exercise 14: Special Methods

Implement `__str__`, `__repr__` and `__len__`.

### Exercise 15: Multiple Inheritance

Create a class that inherits from Programmer and Researcher.

---

# PART 30: ADVANCED ENGINEERING EXERCISES

### Exercise 16: University Management System

Create classes for:

- Student.
- Teacher.
- Course.
- Department.
- University.

Represent the relationships between these objects.

### Exercise 17: Inventory Application

Build a complete inventory application with product registration, stock updates and sales.

### Exercise 18: AI Model Registry

Create a registry that stores different AI models and their evaluation metrics.

### Exercise 19: Training Pipeline

Design classes for:

- Dataset.
- Preprocessor.
- Model.
- Trainer.
- Evaluator.

### Exercise 20: Neural Network Architecture

Design a class representing a neural network with configurable layers.

Do not worry about actual model training yet. Focus on the object-oriented structure.

---

# PART 31: REVISION QUESTIONS

Answer these without looking at the notes.

1. What is OOP?
2. What is a class?
3. What is an object?
4. What is the difference between a class and an object?
5. What is an attribute?
6. What is a method?
7. What does `__init__()` do?
8. What is `self`?
9. What is an instance attribute?
10. What is a class attribute?
11. What is an instance method?
12. What is a class method?
13. What is a static method?
14. What is encapsulation?
15. What is name mangling?
16. What is a property?
17. What is inheritance?
18. What are the five common inheritance patterns?
19. What does `super()` do?
20. What is method overriding?
21. What is polymorphism?
22. What is duck typing?
23. What is abstraction?
24. What is an abstract base class?
25. What is composition?
26. What is aggregation?
27. What are special methods?
28. What is operator overloading?
29. What is a dataclass?
30. Why is OOP important in PyTorch?

---

# PART 32: DAY 08 ASSESSMENT

**Total: 100 marks**

| Assessment | Marks |
|---|---:|
| Classes and objects | 10 |
| Constructors and self | 10 |
| Attributes and methods | 10 |
| Encapsulation | 10 |
| Inheritance | 10 |
| Polymorphism | 10 |
| Abstraction | 10 |
| Composition | 10 |
| Practical student system | 10 |
| AI model management | 10 |
| **Total** | **100** |

### Performance Targets

- 90–100: Excellent understanding.
- 80–89: Strong understanding.
- 70–79: Good progress.
- 60–69: More practical exercises needed.
- Below 60: Review the fundamentals.

These are learning targets, not official certification grades.

---

# PART 33: DAY 08 COMPLETION CHECKLIST

## Theory

- [ ] Understand object-oriented programming.
- [ ] Understand classes.
- [ ] Understand objects.
- [ ] Understand constructors.
- [ ] Understand self.
- [ ] Understand instance attributes.
- [ ] Understand class attributes.
- [ ] Understand methods.
- [ ] Understand encapsulation.
- [ ] Understand inheritance.
- [ ] Understand polymorphism.
- [ ] Understand abstraction.
- [ ] Understand composition.
- [ ] Understand dataclasses.

## Practical Coding

- [ ] Run lesson_8.py.
- [ ] Rewrite the Student class independently.
- [ ] Build a Car class.
- [ ] Build a BankAccount class.
- [ ] Practice inheritance.
- [ ] Practice polymorphism.
- [ ] Build a Student Management System.
- [ ] Build an Inventory Management System.
- [ ] Build an AI Model Registry.
- [ ] Complete the revision questions.

## Documentation

- [ ] Save lesson_8.py.
- [ ] Save lesson_8.md.
- [ ] Review all code examples.
- [ ] Document practical experiments.
- [ ] Commit Day 08 to GitHub.

---

# PART 34: CONNECTION TO OUR 14-MONTH ENGINEERING ROADMAP

Object-oriented programming is an important foundation for the next stages.

| Future Topic | How OOP Helps |
|---|---|
| Machine Learning | Organizing models and pipelines |
| Deep Learning | Building neural network classes |
| Computer Vision | Designing CNN architectures |
| PyTorch | Working with nn.Module |
| Transformers | Organizing model components |
| LLM Engineering | Structuring application components |
| RAG | Designing retrieval components |
| AI Agents | Organizing tools and agent behavior |
| Production AI | Building maintainable applications |

---

# PART 35: PERSONAL LEARNING NOTES

Use this section to document your own understanding.

## What I understood today

Write your explanation of:

- Classes.
- Objects.
- Inheritance.
- Encapsulation.
- Polymorphism.
- Abstraction.

## What I found difficult

Document the concepts that require more practice.

## What I built

Record the projects and experiments you completed.

## What I need to improve

Identify the areas where you need more practical experience.

---

# DAY 08 FINAL SUMMARY

Today we studied Object-Oriented Programming in Python.

We explored how classes and objects organize software, how methods define behavior, and how inheritance and composition help build reusable systems.

We also connected Python OOP to artificial intelligence and deep learning engineering.

The most important lesson is that understanding a concept requires more than reading its definition.

You must write code, modify it, test it, make mistakes and solve problems.

## ENGINEERING PHILOSOPHY

**LEARN → UNDERSTAND → CODE → EXPERIMENT → BUILD → DOCUMENT → IMPROVE**

---

**AI SYSTEMS ENGINEERING**

**MONTH 01 — PYTHON PROGRAMMING**

**DAY 08 — OBJECT-ORIENTED PROGRAMMING**

*Learn deeply. Build consistently. Improve endlessly.*
