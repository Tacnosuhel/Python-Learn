"""
Polymorphism = Many Forms

Same method, function ya operator different objects/data types ke according different behavior perform karta hai.

Real-life example: Payment system mein Credit Card, UPI aur Wallet sabka method processPayment() same ho sakta hai, but payment process different hota hai.

Types of Polymorphism

1. Compile-time Polymorphism (Static)
- Program execute hone se pehle decide hota hai.
- C++ / Java mein method overloading supported hai.
- Python traditional method overloading directly support nahi karta.
- Python mein *args se similar behavior achieve kar sakte hain.
"""
# class Calculator:
#   def add(self,*numbers):
#     return sum(numbers)

# obj=Calculator()

# print(obj.add(5))
# print(obj.add(5,10))
# print(obj.add(5,20))

"""
Explanation:
- *numbers → Multiple arguments accept karta hai.
- sum() → All numbers add karta hai.
- Same method add() different number of arguments handle karta hai.
Note: Ye overloading-like behavior hai, true compile-time polymorphism nahi.


2. Runtime Polymorphism (Dynamic)

Program execution ke time decide hota hai ki kaunsa method execute hoga.
Python mein mainly Method Overriding se achieve hota hai.
"""
class Animal:
    def sound(self):
        print("Animal makes a sound")

class Dog(Animal):
    def sound(self):
        print("Dog barks")

class Cat(Animal):
    def sound(self):
        print("Cat meows")

animals = [Dog(), Cat(), Animal()]

for animal in animals:
    animal.sound()


"""
Explanation:
- Same method → sound()
- Different objects → Dog, Cat, Animal
- Different behavior → Different outputs.
Python runtime par decide karta hai ki kis object ka method execute karna hai.

----------------------------------------------------------------------------

3. Polymorphism in Built-in Functions
Python ke built-in functions different data types ke saath work karte hain.

print(len("Hello")) #5
print(len([1, 2, 3])) #3

print(max(1, 3, 2)) #3
print(max("a", "z", "m")) #z

- len() → String ke characters ya list ke elements count karta hai.
- max() → Numbers mein largest number aur strings mein lexicographically largest value deta hai.


"""