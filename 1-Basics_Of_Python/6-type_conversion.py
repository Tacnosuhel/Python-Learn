# 1. Implicit Type Conversion (Automatic)
# Python automatically converts one data type into another.

print(5 + 5.6)            # Implicit: int + float → float
print(type(5), type(5.6)) # Show types: int, float
# print(4 + '4')            # Error: no implicit int + str

# 2. Explicit Type Conversion (Manual)
# Programmer manually converts the data type using functions like int(), float(), str().

a='5'
b=int(a)
print(a,type(a))
print(b,type(b))

# identity oper or membership
age = 22
ages=[20,21,22,23]

# identity
if age is 22:
  print("Thats Age is Equal To 22")
else:
  print("Age Not Match")

# membership
# if age in ages:
#   print("Age exist in Ages")
# else:
#   print("Age not exist in Ages")