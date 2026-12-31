""""
Class = Blueprint (design) hoti hai, jiske through objects create kiye jaate hain.

Important Points
1. Class create karne ke liye class keyword use hota hai.
2. Attributes = Variables jo class ya objects ki properties store karte hain.
3. Methods = Class ke andar defined functions.
4. Objects (Instances) = Class se create kiye gaye individual objects.
5. Public Attributes = Directly access kar sakte hain using . operator.
6. Private Attributes = Internal data ko protect karne ke liye use hote hain. Python mein _ aur __ naming conventions hain.

"""

class Student:
  spacies="Human" # Class attribute

  def __init__(self,name):
    self.name=name  # Instance(object) attribute


s1=Student("Suhel")
print(s1.name) # Suhel
print(s1.spacies)  # Human
  