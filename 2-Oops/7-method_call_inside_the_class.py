class Report:
    def generate(self):
        print("Generating report...")
        self.display()

    def display(self):
        print("Basic report")

class SalesReport(Report):
    def display(self):
        print("Sales report")

obj = SalesReport()
obj.generate()

"""
* Method Calls Inside Parent Class

Parent class ke method ke andar self se kisi method ko call karte hain. Agar child ne us method ko override kiya hai, toh child wala method execute hoga.


Important Concept
- self → Actual object ko refer karta hai.
- Method Overriding → Child parent ke method ko redefine karta hai.
- Runtime Polymorphism → Same method call, different behavior.

"""