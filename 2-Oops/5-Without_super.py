class Person:
    def __init__(self, name, id):
        self.name = name
        self.id = id

class Emp(Person):
    def __init__(self, name, id):
        self.name_ = name  # Parent constructor not called

emp = Emp("Jack", 103)
print(emp.name) #AttributeError

"""
Reason: self.name initialize hi nahi hua, kyunki parent constructor call nahi kiya.

Note -> Important: super() technically sirf parent ko call nahi karta; ye MRO mein next class ko call karta hai. Multiple inheritance mein ye especially important hai.
"""