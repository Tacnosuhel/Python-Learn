"""
Polymorphism in Functions (Duck Typing)

Duck Typing: Python object ka type check karne ke bajaye dekhta hai ki usmein required method available hai ya nahi.

"""
class Pen:
    def use(self):
        return "Writing"

class Eraser:
    def use(self):
        return "Erasing"

def perform_task(tool):
    print(tool.use())

perform_task(Pen())
perform_task(Eraser())

"""
Explanation:
- Pen aur Eraser → Different classes.
- Dono mein use() method hai.
- Same function perform_task() dono objects ke saath work karta hai.

---------------------------------------------------------------------------

Polymorphism in Operators (Operator Overloading)

Same operator different data types ke saath different operations perform karta hai.

print(5 + 10)              # Addition

print("Hello " + "World!") # Concatenation

print([1, 2] + [3, 4])     # List merging



"""