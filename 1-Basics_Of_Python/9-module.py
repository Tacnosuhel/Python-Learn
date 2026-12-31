help('modules')
""""
Module = A Python file (.py) containing reusable code, such as variables, functions and classes.

Suppose you have two files:

1. calculator.py (Module)
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b


2. main.py
import calculator

print(calculator.add(10, 5))
print(calculator.subtract(10, 5))


-- Package → Collection of modules → Module → Functions / Classes
Remember:
- Library → Collection of reusable code.
- Package → Collection of related modules.
- Module → A .py file.
- Function → Performs a specific task.

"""