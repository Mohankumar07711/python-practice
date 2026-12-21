# Topic 15: OOP 2: Constructor & self
# New Problem: Create an Employee class using __init__ constructor and self to initialize
# name, salary, and department. Add a method to give a raise and print updated details.

class Employee:
    def __init__(self, name, salary, department):
        self.name = name
        self.salary = salary
        self.department = department

    def give_raise(self, amount):
        if amount > 0:
            self.salary += amount
            print(f"{self.name} got a raise of {amount}. New salary: {self.salary}")
        else:
            print("Raise amount must be positive.")

    def show(self):
        print("Employee Name:", self.name)
        print("Salary:", self.salary)
        print("Department:", self.department)


# Create objects
e1 = Employee("Alice", 50000, "Engineering")
e2 = Employee("Bob", 60000, "Marketing")

e1.show()
e1.give_raise(5000)
e1.show()

print("---")
e2.show()
e2.give_raise(3000)
e2.show()
