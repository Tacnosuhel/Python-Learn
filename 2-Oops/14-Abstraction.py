"""
Abstraction = Internal implementation details ko hide karna aur user ko sirf essential functionality show karna.

Simple meaning: What an object does, not how it does it.

1. Real-Life Example
ATM machine:
- User → Withdraw money button press karta hai.
- ATM → Internally PIN verification, balance check aur transaction perform karta hai.
- User ko internal implementation jaanne ki zarurat nahi.

2. Working of Abstraction
Abstraction ke 2 main parts hain:
1. Interface: Kaunse operations available hain (what to do).
2. Implementation: Operations internally kaise perform hote hain (how to do).

3. Python Support for Abstraction
Python mein abstraction achieve karne ke 3 common approaches hain:

A. Abstract Base Classes (ABC)
- Common interface define karta hai.
- Abstract methods subclasses mein implement karne compulsory hote hain.
- Abstract class ka direct object create nahi kar sakte.
- Python ke abc module ka use hota hai.
"""

from abc import ABC , abstractmethod

class Animal(ABC):
  @abstractmethod
  def info(self):
    print("Thats a Parent Class or Its treat as a Abstract method")

class Dog(Animal):
  def info(self):
    print("Thats a Child Class or not Abstracted method")

obj=Dog()
obj.info()

"""
Bro, iska main purpose hai child class ko force karna ki woh parent ki abstract method implement kare.

Tumhare code mein kya ho raha hai?
1. ABC → Animal ko Abstract Base Class banata hai.
2. @abstractmethod → info() ko abstract method declare karta hai.
3. Dog(Animal) → Dog inherits Animal.
4. Dog ko info() implement karna compulsory hai.

Fayda kya hai?
Agar child class info() implement nahi karegi:
class Dog(Animal):
    pass

obj = Dog()  # TypeError
Python object create hi nahi karne dega.

Important: Abstract class ka object bhi directly create nahi kar sakte.
Real benefit
Maan lo Animal ke multiple child classes hain:
- Dog → info()
- Cat → info()
- Cow → info()
Tum ensure kar sakte ho ki har child class apna info() method implement kare.

Interview line: Abstraction provides a blueprint and enforces implementation of abstract methods in child classes.


------------------------------------------------------------------
B. Duck Typing

Object ka exact class type check karne ke bajaye uske available methods check/use karte hain.

---- start code
class Dog:
    def sound(self):
        print("Barking")

class Cat:
    def sound(self):
        print("Meowing")

def make_sound(animal):
    animal.sound()

make_sound(Dog())
make_sound(Cat())

------ end code 
Dono classes different hain, but dono mein sound() method available hai.


-------------------------------------------------

C. High-Level Functions and APIs

Complex internal operations ko simple functions ke through access karna.

Example:
print(len("Hello"))
print(len([1, 2, 3]))


Output:
5
3


len() internally kaise length calculate karta hai, ye jaanne ki zarurat nahi.

Quick Revision
Abstraction = What, not How.

Encapsulation = Data + Methods + Controlled Access.
"""