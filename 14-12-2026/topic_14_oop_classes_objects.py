# Topic 14: OOP 1: Classes & Objects
# Problem: Create a Car class with attributes brand and model, and a method to display car details.

class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def display_details(self):
        print("Car Brand:", self.brand)
        print("Car Model:", self.model)


# Create an object of the Car class
my_car = Car("Toyota", "Corolla")
my_car.display_details()
