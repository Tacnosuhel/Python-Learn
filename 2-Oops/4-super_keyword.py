"""
* Python super() Function
super() ka use child class ke andar parent class ke methods ko call karne ke liye hota hai.

Mostly parent class ka __init__() constructor call karne ke liye use hota hai.

* Why use super()?
Without super(), parent ke initialization code ko child class mein dobara likhna pad sakta hai.

"""

class Animal:
  def __init__(self,name):
    self.name=name

  def intro(self):
    return f"I am a animal and my name is {self.name}"

class dog(Animal):
  def __init__(self,name,age):
    super().__init__(name)
    self.age=age

  def info(self):
    return f"My name is {self.name} and my Age is {self.age}"


d1=Animal("Candy") 
d2=dog("Rottweiler",5)

print(d1.intro())
print(d2.intro())
print(d2.info())

