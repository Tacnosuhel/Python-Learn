
"""
OOPS (Object-Oriented Programming)
===================================

WHAT IS OOPS?
-------------
OOPs is a programming approach based on Classes and Objects.
It helps organize code into reusable and maintainable structures.


WHY DO WE USE OOPS?
-------------------
1. Code Reusability
2. Code Organization
3. Easy Maintenance
4. Data Encapsulation
5. Represent Real-world Entities


CUSTOM DATA TYPES
-----------------
- OOPs allows us to create our own data types using Classes.
- Built-in types: int, float, str, list, tuple.
- Custom type: Student, Employee, Car, etc.

Example:
    class Student:
        def __init__(self, name, age):
            self.name = name
            self.age = age

    s1 = Student("Suhel", 21)

Here:
- Student = Class (Custom Data Type)
- s1 = Object (Instance of Student)
- name, age = Attributes


FOUR PILLARS OF OOPS
--------------------
1. Encapsulation:
   Bundling data and methods together.

2. Abstraction:
   Hiding unnecessary implementation details.

3. Inheritance:
   Reusing properties and methods of another class.

4. Polymorphism:
   Same interface, different behaviours.


INTERVIEW DEFINITION
--------------------
OOPs is a programming paradigm that organizes code
around classes and objects. It helps create reusable,
modular and maintainable applications.

---------------------
Class is the data type; Object is a variable or instance of a Class

Functions Vs Methods:

Methods   ---> Defined inside a class.
          ---> Accessed via object of the class.

Functions ---> Not inside a class.
          ---> General, accessible everywhere.
Example:
len(L) ---> Function
            General-purpose, applicable to types like `str`, `int`.
L.append(1) ---> Method
                 Defined in `list` class; usable only with `list` objects.
"""
