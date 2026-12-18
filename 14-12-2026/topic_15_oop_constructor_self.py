# Topic 15: OOP 2: Constructor & self
# Problem: Create a Student class using __init__ constructor and self to initialize name and marks, then print them.

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def show(self):
        print("Student Name:", self.name)
        print("Marks:", self.marks)


# Create objects
s1 = Student("Alice", 85)
s2 = Student("Bob", 90)

s1.show()
s2.show()
