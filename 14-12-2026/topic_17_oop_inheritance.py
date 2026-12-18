# Topic 17: OOP 4: Inheritance
# Problem: Create a parent class Animal and a child class Dog that inherits from it and adds its own method.

class Animal:
    def speak(self):
        print("Animal makes a sound")


class Dog(Animal):
    def bark(self):
        print("Dog barks: Woof!")


# Create a Dog object
my_dog = Dog()
my_dog.speak()  # inherited method
my_dog.bark()   # child class method
