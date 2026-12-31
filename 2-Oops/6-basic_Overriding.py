class parent:
  def info(self):
    return "That's a parent Class"

class child(parent):
  def info(self):
    return "That's a Child Class"

obj=child()
print(obj.info())

"""
Method Overriding = Jab child class, parent class ke same name ka method define karti hai, toh child class ka method execute hota hai.

Iska use parent method ke behavior ko customize karne ke liye hota hai.

Output: This is a dog

Reason: Child class ka display() method parent ke display() ko override karta hai.
"""