"""
Private attributes ko safely read aur update karne ke liye Getter & Setter use hote hain.
- Getter: Attribute ki value read karta hai.
- Setter: Attribute ki value update karta hai, validation ke saath.


"""
class Employee:
    def __init__(self):
        self.__salary = 50000 # salary is a private attribute

    def get_salary(self):  # Getter
        return self.__salary

    def set_salary(self, amount):  # Setter
        if amount > 0:
            self.__salary = amount
        else:
            print("Invalid salary!")

emp = Employee()

print(emp.get_salary())

emp.set_salary(60000)
print(emp.get_salary())