<div align="center">

<img src="https://img.shields.io/badge/AI_SYSTEMS_ENGINEERING-DAY_17-2563EB?style=for-the-badge&logo=python&logoColor=white" />

# 🏗️ DAY 17 — OBJECT-ORIENTED PROGRAMMING

### CLASSES · OBJECTS · INHERITANCE · POLYMORPHISM · ABSTRACTION

<img src="https://img.shields.io/badge/PYTHON-OBJECT_ORIENTED-3776AB?style=for-the-badge&logo=python&logoColor=white" />
<img src="https://img.shields.io/badge/SOFTWARE_ENGINEERING-FOUNDATIONS-8B5CF6?style=for-the-badge" />
<img src="https://img.shields.io/badge/MONTH_01-DAY_17-16A34A?style=for-the-badge" />

<br>

**THINK IN OBJECTS · DESIGN IN CLASSES · BUILD IN SYSTEMS**

*Moving from writing individual functions
to designing structured software systems.*

</div>

---

# 📚 TABLE OF CONTENTS

1. Learning Objectives
2. Introduction to OOP
3. Procedural vs Object-Oriented Programming
4. Understanding Classes
5. Understanding Objects
6. Attributes and Methods
7. Constructors and `__init__`
8. The `self` Parameter
9. Instance Variables
10. Class Variables
11. Instance Methods
12. Class Methods
13. Static Methods
14. Encapsulation
15. Public, Protected and Private Conventions
16. Getters and Setters
17. Property Decorators
18. Inheritance
19. Single Inheritance
20. Multiple Inheritance
21. Multilevel Inheritance
22. Hierarchical Inheritance
23. The `super()` Function
24. Method Overriding
25. Polymorphism
26. Duck Typing
27. Abstraction
28. Abstract Classes
29. Composition
30. Aggregation
31. Special Methods
32. Dataclasses
33. Class Relationships
34. Method Resolution Order
35. SOLID Principles
36. Object-Oriented Design Patterns
37. OOP with SQLite
38. Project Architecture
39. Testing OOP Applications
40. Engineering Best Practices
41. Practical Project
42. Exercises
43. Assessment
44. Revision Notes
45. Connection to AI Engineering
46. Completion Checklist

---

# 01. 🎯 LEARNING OBJECTIVES

Welcome to Day 17.

Today we are learning one of the most
important programming paradigms used
in professional software engineering.

**Object-Oriented Programming (OOP).**

By the end of this lesson, we should understand
how to organize Python applications using
classes, objects and reusable components.

## Learning Outcomes

We should be able to:

- Explain object-oriented programming.
- Understand classes and objects.
- Create Python classes.
- Initialize objects using constructors.
- Understand instance attributes.
- Understand class attributes.
- Create instance methods.
- Create class methods.
- Create static methods.
- Implement encapsulation.
- Implement inheritance.
- Override inherited methods.
- Apply polymorphism.
- Implement abstraction.
- Understand composition.
- Use special methods.
- Understand dataclasses.
- Understand SOLID principles.
- Design reusable software components.
- Build structured Python applications.

---

# 02. 🧠 INTRODUCTION TO OBJECT-ORIENTED PROGRAMMING

## What Is OOP?

Object-Oriented Programming is a programming
paradigm that organizes software around
objects containing data and behaviour.

An object combines:

1. Attributes — information about the object.
2. Methods — actions the object can perform.

For example, imagine a student.

A student has information:

- Name.
- Age.
- Student ID.
- Course.
- Email.

A student can perform actions:

- Register.
- Study.
- Submit assignments.
- View results.
- Update information.

OOP allows us to represent these concepts
inside Python programs.

## Real-World Example

Consider a university management system.

It may contain:

- Student objects.
- Lecturer objects.
- Course objects.
- Department objects.
- Examination objects.

Each object represents a particular
part of the application.

## Object-Oriented Thinking

Instead of asking:

"What functions should I write?"

We also ask:

"What objects exist in this system?"

"What information belongs to each object?"

"What responsibilities should each object have?"

This change in thinking is important
for building larger applications.

---

# 03. PROCEDURAL VS OBJECT-ORIENTED PROGRAMMING

Python supports multiple programming paradigms.

Two common approaches are procedural
and object-oriented programming.

## Procedural Programming

Procedural programming organizes code
around functions and procedures.

Example:

```python
student_name = "Ahmed"
student_age = 21

def introduce(name, age):

    print(f"My name is {name}.")

    print(f"I am {age} years old.")


introduce(student_name, student_age)
