class Animal:
  def info(self):
    return "I am A Animal"

class Dog(Animal):
  def speak(self):
    return "Bark Bark"

d1=Dog()

print(d1.speak())
print(d1.info())

"""
Python Inheritance

Inheritance = Ek child class, parent class ke attributes aur methods ko reuse kar sakti hai.

- Parent Class (Base Class): Jis class se inherit karte hain.
- Child Class (Derived Class): Jo class inherit karti hai.

* class Dog(Animal) → Dog, Animal ko inherit kar raha hai.

Benefits of Inheritance
1. Code Reusability: Same code baar-baar likhne ki zarurat nahi.
2. Real-world Hierarchy: Example: Animal → Dog → Puppy.
3. Easy Maintenance: Parent class mein change karne se child classes benefit le sakti hain.
4. Method Overriding: Child parent ke method ko apne according redefine kar sakta hai.
5. Polymorphism: Different classes same method ko different ways mein implement kar sakti hain.

"""