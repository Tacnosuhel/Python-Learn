# Dynamic Typing
x = 10
print(type(x))  # int

x = "Hello" # Type hints: y: int suggests the expected type
print(type(x))  # str


# Static Type Hints
y: int = 20
name: str = "Suhel"

print(y, name)

y = "Hello"  # Remember: Python is dynamically typed, even when using type hints.
print(y)