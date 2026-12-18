# Topic 16: OOP 3: Instance vs Class Variables
# Problem: Demonstrate the difference between a class variable (shared) and instance variables (unique per object).

class Employee:
    company = "TechCorp"  # class variable (shared by all instances)

    def __init__(self, name):
        self.name = name  # instance variable (unique to each object)


e1 = Employee("Alice")
e2 = Employee("Bob")

print(e1.name, "works at", e1.company)
print(e2.name, "works at", e2.company)

# Changing the class variable affects all instances
Employee.company = "NewTech"
print("After changing company:")
print(e1.name, "works at", e1.company)
print(e2.name, "works at", e2.company)
