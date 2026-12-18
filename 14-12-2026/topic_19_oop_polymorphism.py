# Topic 19: OOP 6: Polymorphism
# Problem: Demonstrate polymorphism by defining a common method name 'sound' in different classes and calling it through a loop.

class Cat:
    def sound(self):
        print("Cat says: Meow")


class Dog:
    def sound(self):
        print("Dog says: Woof")


class Cow:
    def sound(self):
        print("Cow says: Moo")


animals = [Cat(), Dog(), Cow()]

for animal in animals:
    animal.sound()  # same method name, different behavior (polymorphism)
