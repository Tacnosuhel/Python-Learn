class Dog:
  def __init__(self,name,age):
    self.name=name
    self.age=age

  def speak(self):
    return "Woof Woof!"

dog1 = Dog("Buddy", 3)
dog2 = Dog("Tommy", 5)
print(dog1.speak())
print(id(dog1))
print(id(dog2))

"""
Object = Class ka instance. Class se jab actual entity create karte hain, use Object kehte hain.

Ab Object ke 3 components samjho:

1. State (Object ka data)
Object ke paas kya information hai?
- dog1 → name = Buddy, age = 3
- dog2 → name = Tommy, age = 5

2. Behavior (Object kya kar sakta hai?)
Object kaunse actions perform kar sakta hai?
- bark() → Woof Woof!
- eat() → Food khana
Ye actions methods se define hote hain.

3. Identity (Object kaun sa hai?)
Har object ki apni unique identity hoti hai.
- dog1 → Ek alag object.
- dog2 → Dusra alag object.


Python mein id() se object ki identity check kar sakte ho:

----->>>   Bas! Data = State, Actions = Behavior, Unique identity = Identity.
"""