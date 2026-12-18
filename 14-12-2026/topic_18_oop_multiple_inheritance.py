# Topic 18: OOP 5: Multiple & Multilevel Inheritance
# Problem: Demonstrate multiple inheritance where a Child class inherits from two parent classes Mother and Father.

class Mother:
    def mother_trait(self):
        print("Inherited from Mother: Kindness")


class Father:
    def father_trait(self):
        print("Inherited from Father: Strength")


class Child(Mother, Father):
    def child_trait(self):
        print("Child's own trait: Intelligence")


# Create a Child object
c = Child()
c.mother_trait()
c.father_trait()
c.child_trait()
