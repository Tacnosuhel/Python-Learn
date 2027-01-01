"""
Python | Encapsulation
Encapsulation = Data (attributes) aur methods ko ek single unit (Class) mein bind karna, aur data ko controlled access dena.

Simple meaning: Object ke internal data ko direct access/modification se protect karna.

----------------------------------------------------------------------------

Python mein agar variable ko __variable likhte ho, toh Name Mangling apply hoti hai.

- __name → Name mangling (pseudo-private).
- Directly obj.__name access nahi kar sakte.
- Internally name _Student__name ban jaata hai.  {
         Matlab Python automatically variable ka naam change kar deta hai.
         if humne likha , self.__name = "Suhel" , pr 
         Python internally ise aise store karta hai:
         self._Student__name = "Suhel"
   }
Important: Python mein truly private variables nahi hote. __ sirf direct access ko difficult banata hai.

-------------------------------------------------------------------------

How we can access them , Name mangling ke baad class name ke saath access kar sakte ho.
like :
print(s._Student__name)

----------------------------------------------------------------------

Need / Benefits of Encapsulation
1. Data Protection: Accidental modification se bachata hai.
2. Validation: Data update karne se pehle conditions check kar sakte hain.
3. Maintainability: Internal code change karne par external code par kam impact hota hai.
4. Modularity: Data aur related methods ek class mein organized rehte hain.
5. Controlled Access: Data ko methods ke through access/update kar sakte hain.
"""
# class Employee:
#   def info(self,name,salary):
#     self.name=name
#     self.__salary=salary

# obj=Employee()
# obj.info("Suhel",45000)

# print(obj.name)
# print(obj.__salary) # Not Access 
# print(obj._Employee__salary) # uisng this we will use them 

"""
--------------------------------------------------------------

Access Specifiers (Access Modifiers)
Python mein 3 types ke access conventions hain:

A. Public Members
- Class ke andar aur bahar dono jagah accessible.
- By default, Python members public hote hain.
- No underscore prefix.

"""
# class Employee:
#     def __init__(self, name):
#         self.name = name

#     def display_name(self):
#         print(self.name)

# emp = Employee("John")

# print(emp.name)
# emp.display_name()

"""
B. Protected Members (_)
- Class aur child classes mein use karne ke liye intended.
- Single underscore _ prefix.
- Python strictly access restrict nahi karta.

_age → Protected convention; child class access kar sakti hai.
"""

# class Employee:
#     def __init__(self, age):
#         self._age = age

# class SubEmployee(Employee):
#     def show_age(self):
#         print(self._age)

# emp = SubEmployee(30)
# emp.show_age()

"""
C. Private Members (__)
- Direct access discourage/restrict karne ke liye.
- Double underscore __ prefix.
- Python Name Mangling apply karta hai.

emp.__salary → AttributeError.
"""
class Employee:
    def __init__(self, salary):
        self.__salary = salary

    def show_salary(self):
        print(self.__salary)

emp = Employee(60000)

emp.show_salary()